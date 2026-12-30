# Privacy and security model

This project handles sensitive personal data workflows in Mexico under the Ley Federal de Protección de Datos Personales en Posesión de los Particulares published on March 20, 2025. Every component follows a strict local-first boundary.

## Core guarantees

1. **Zero backend and zero telemetry.** The repository contains static files, local Python utilities, and plain Markdown skill instructions. No server receives your name, email, phone number, CURP, RFC, or official ID image.
2. **Engine-enforced offline watermarking.** `web/marca-de-agua-ine.html` sets a strict Content Security Policy with `connect-src 'none'`. Even if opened from GitHub Pages, the browser blocks all outbound network requests while processing your INE image on HTML5 Canvas. Re-encoding through Canvas also strips camera EXIF, GPS, and device metadata.
3. **Hard agent boundary on government IDs.** The agent skill in `skills/privacidad-mx/SKILL.md` prohibits any LLM or browser automation session from reading raw INE images, entering CURP or RFC numbers without explicit per-site approval, or auto-sending ARCO emails that require official identification. For Mexican controllers that demand proof of identity, the agent saves drafts and hands control back to the user to attach locally watermarked files manually.
4. **No automated CAPTCHA circumvention.** Forms with human verification pause and hand the prepared tab back to the user.
5. **No fabricated residency or identity.** Neither the skill nor the web generator fabricates addresses, states, or identities to bypass geo-checks.

## Operational guidance when sending an INE for ARCO requests

Under the 2025 LFPDPPP, proving identity with an official ID such as an INE or passport is a legal requirement for private controllers to process an ARCO request. To limit identity-theft risk:

- Generate a separate copy per company stamped with `USO EXCLUSIVO SOLICITUD ARCO - EMPRESA - FECHA`.
- Keep your full name, photograph, and signature legible so the controller cannot reject the request for unverifiable identity.
- Export at medium resolution, around 1200px wide, so the text reads clearly on screen without serving as a high-DPI forgery master.
- Send requests only to the official email or portal published inside the company's own current *Aviso de Privacidad*, never to unverified addresses.

## Disclaimer

This repository provides technical tooling and standardized templates based on the March 20, 2025 LFPDPPP. It does not constitute legal advice or legal representation.
