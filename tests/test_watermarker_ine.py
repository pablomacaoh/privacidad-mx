from pathlib import Path
import sys
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import watermarker_ine  # noqa: E402


def _create_test_jpeg_with_exif(path: Path, size=(2000, 1200)) -> None:
    img = Image.new("RGB", size, color=(235, 240, 245))
    exif = img.getexif()
    exif[271] = "TestCameraMake"
    exif[272] = "TestCameraModel"
    img.save(path, format="JPEG", exif=exif, quality=92)


def test_watermark_strips_exif_caps_width_and_modifies_pixels(tmp_path):
    src = tmp_path / "ine_test.jpg"
    _create_test_jpeg_with_exif(src)

    with Image.open(src) as orig:
        assert len(orig.getexif()) > 0

    out_path = tmp_path / "out_bbva.jpg"
    watermarker_ine.watermark_image(
        input_path=src,
        output_path=out_path,
        company="BBVA México",
        date_str="30/12/2026",
        max_width=1200,
    )

    assert out_path.exists()
    with Image.open(out_path) as out_img:
        assert out_img.width == 1200
        assert out_img.height == 720
        assert len(out_img.getexif()) == 0
        # Watermark must alter pixel values compared to flat background
        colors = out_img.getcolors(maxcolors=256 * 256)
        assert colors is not None
        assert len(colors) > 5


def test_batch_watermark_creates_one_file_per_company(tmp_path):
    src = tmp_path / "ine_test.jpg"
    _create_test_jpeg_with_exif(src, size=(1000, 600))
    out_dir = tmp_path / "batch_out"

    outputs = watermarker_ine.watermark_batch(
        input_path=src,
        output_dir=out_dir,
        companies=["BBVA México", "Telcel", "El Palacio de Hierro"],
        date_str="30/12/2026",
    )

    assert len(outputs) == 3
    names = sorted(p.name for p in outputs)
    assert names == [
        "ine-arco-bbva-mexico-2026-12-30.jpg",
        "ine-arco-el-palacio-de-hierro-2026-12-30.jpg",
        "ine-arco-telcel-2026-12-30.jpg",
    ]
    for path in outputs:
        assert path.exists()
