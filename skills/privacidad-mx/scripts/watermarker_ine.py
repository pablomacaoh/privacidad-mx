#!/usr/bin/env python3
"""Local-only INE watermarker for Mexican ARCO requests.

Re-encodes the input image onto a fresh RGB canvas to strip camera EXIF and GPS
metadata, downscales to a readable maximum width, and stamps a diagonal
purpose-bound watermark naming the target company and date.
"""

from __future__ import annotations

import argparse
from datetime import date
import math
from pathlib import Path
import re
import sys
import unicodedata

from PIL import Image, ImageDraw, ImageFont


def slugify(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", normalized.lower()).strip("-")
    return slug or "empresa"


def _load_font(size: int) -> ImageFont.ImageFont:
    candidates = [
        "/System/Library/Fonts/Helvetica.ttc",
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            try:
                return ImageFont.truetype(path, size=size)
            except OSError:
                continue
    return ImageFont.load_default()


def _normalize_date_for_filename(date_str: str) -> str:
    if re.match(r"^\d{2}/\d{2}/\d{4}$", date_str):
        dd, mm, yyyy = date_str.split("/")
        return f"{yyyy}-{mm}-{dd}"
    return slugify(date_str)


def watermark_image(
    input_path: Path,
    output_path: Path,
    company: str,
    date_str: str | None = None,
    max_width: int = 1200,
    opacity: int = 92,
) -> Path:
    """Create a watermarked, EXIF-free JPEG copy of input_path for one company."""
    stamp_date = date_str or date.today().strftime("%d/%m/%Y")
    watermark_text = f"USO EXCLUSIVO SOLICITUD ARCO - {company.upper()} - {stamp_date}"

    with Image.open(input_path) as raw:
        # Copy pixel data into a clean RGBA buffer (drops EXIF, ICC, GPS metadata)
        base = raw.convert("RGBA")

    if base.width > max_width:
        ratio = max_width / float(base.width)
        new_height = max(1, int(round(base.height * ratio)))
        base = base.resize((max_width, new_height), Image.Resampling.LANCZOS)

    w, h = base.size
    diag = int(math.hypot(w, h)) + 200
    overlay = Image.new("RGBA", (diag, diag), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    font_size = max(16, int(w * 0.026))
    font = _load_font(font_size)
    bbox = draw.textbbox((0, 0), watermark_text, font=font)
    text_w = max(1, bbox[2] - bbox[0])
    text_h = max(1, bbox[3] - bbox[1])

    step_x = text_w + int(font_size * 2.5)
    step_y = text_h + int(font_size * 3.8)
    fill = (180, 28, 28, max(20, min(220, opacity)))

    row_index = 0
    for y in range(0, diag, step_y):
        x_offset = (step_x // 2) if (row_index % 2 == 1) else 0
        for x in range(-step_x, diag + step_x, step_x):
            draw.text((x + x_offset, y), watermark_text, font=font, fill=fill)
        row_index += 1

    rotated = overlay.rotate(28, resample=Image.Resampling.BICUBIC)
    left = (rotated.width - w) // 2
    top = (rotated.height - h) // 2
    cropped = rotated.crop((left, top, left + w, top + h))

    composited = Image.alpha_composite(base, cropped).convert("RGB")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    composited.save(output_path, format="JPEG", quality=82, optimize=True)
    return output_path


def watermark_batch(
    input_path: Path,
    output_dir: Path,
    companies: list[str],
    date_str: str | None = None,
    max_width: int = 1200,
    opacity: int = 92,
) -> list[Path]:
    """Generate one EXIF-free watermarked JPEG per company in output_dir."""
    stamp_date = date_str or date.today().strftime("%d/%m/%Y")
    file_date = _normalize_date_for_filename(stamp_date)
    outputs: list[Path] = []
    for company in companies:
        cleaned = company.strip()
        if not cleaned:
            continue
        filename = f"ine-arco-{slugify(cleaned)}-{file_date}.jpg"
        out_path = output_dir / filename
        watermark_image(
            input_path=input_path,
            output_path=out_path,
            company=cleaned,
            date_str=stamp_date,
            max_width=max_width,
            opacity=opacity,
        )
        outputs.append(out_path)
    return outputs


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Stamp purpose-bound ARCO watermarks onto an INE image locally without EXIF."
    )
    parser.add_argument("input", type=Path, help="Path to local INE image (JPG/PNG).")
    parser.add_argument(
        "--companies",
        required=True,
        help="Comma-separated list of target companies, e.g. 'BBVA Mexico,Telcel,Liverpool'.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("./ine-watermarked"),
        help="Directory where watermarked JPEGs will be saved.",
    )
    parser.add_argument(
        "--date",
        default=None,
        help="Stamp date in DD/MM/YYYY format (defaults to today).",
    )
    parser.add_argument(
        "--max-width",
        type=int,
        default=1200,
        help="Maximum output image width in pixels (default: 1200).",
    )
    parser.add_argument(
        "--opacity",
        type=int,
        default=92,
        help="Watermark alpha opacity 20..220 (default: 92).",
    )
    args = parser.parse_args(argv)

    companies = [c.strip() for c in args.companies.split(",") if c.strip()]
    if not companies:
        parser.error("Provide at least one company in --companies.")

    outputs = watermark_batch(
        input_path=args.input,
        output_dir=args.output_dir,
        companies=companies,
        date_str=args.date,
        max_width=args.max_width,
        opacity=args.opacity,
    )
    for out in outputs:
        print(f"Generated: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
