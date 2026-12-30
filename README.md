# privacidad-mx

Herramientas abiertas, 100% locales y un skill para agentes de IA diseñadas para frenar spam comercial, remover perfiles en brokers B2B globales y ejercer derechos ARCO en México conforme a la Ley Federal de Protección de Datos Personales en Posesión de los Particulares publicada el 20 de marzo de 2025.

No tiene backend, no guarda datos personales ni telemetría y nunca sube tu identificación oficial a ningún servidor.

## Qué incluye este repositorio

1. **Catálogo abierto de privacidad en México (`catalog/`).** 71 entradas verificadas contra los Avisos de Privacidad oficiales divididas en cuatro niveles:
   - `catalog/tier0-registros.md`: 9 controles inmediatos sin INE como REPEP, REUS, Google Resultados sobre ti, Truecaller, Getcontact y Buró de Crédito Bloqueo.
   - `catalog/brokers-globales.md`: 20 brokers globales B2B y Ad-Tech con cobertura de profesionistas en México que aceptan opt-out sin INE.
   - `catalog/agregadores-mx.md`: 5 agregadores locales de registros públicos y directorios con ruta práctica de desindexación en Google Search.
   - `catalog/controladores-mx.md`: 37 bancos, fintechs, telefónicas, tiendas departamentales, supermercados, portales de empleo, inmobiliarias, delivery y aerolíneas en México.
2. **Herramientas web offline (`web/`).** Sitio estático publicable en GitHub Pages o usable desde tu computadora sin instalar nada:
   - `web/index.html`: checklist interactivo de Paso 0 y buscador del catálogo con filtros por sector y requisito de INE.
   - `web/marca-de-agua-ine.html`: protector de INE en un solo archivo HTML con política `CSP connect-src 'none'`. Elimina metadatos EXIF y GPS mediante HTML5 Canvas, permite dibujar recuadros negros de censura y exporta un archivo con marca de agua única por cada empresa.
   - `web/generador-arco.html`: redacta solicitudes de Oposición a finalidades secundarias, Cancelación, Revocación o Acceso bajo la LFPDPPP 2025 con mención vigente a la Secretaría Anticorrupción y Buen Gobierno y cálculo automático de días hábiles mexicanos.
3. **Skill multiagente (`skills/privacidad-mx/`).** Compatible con Claude Desktop, Claude Code, Codex, Cursor y Antigravity. Automatiza el descubrimiento desde tu propia bandeja de entrada, búsquedas abiertas con dos apellidos, formularios en brokers B2B con relevo manual de CAPTCHAs, creación de borradores ARCO para que adjuntes tu INE marcada manualmente, relojes legales de 20 más 15 días hábiles y expedientes de escalamiento ante la Secretaría Anticorrupción y Buen Gobierno.

## Tres formas de usarlo

### 1. Sin instalar nada en el navegador

Abre la versión publicada en GitHub Pages o sirve `web/` localmente:

```bash
python3 -m http.server 8000 --directory web
```

Para usar el protector de INE completamente sin conexión, abre directamente `web/marca-de-agua-ine.html` en tu navegador o guárdalo con `Cmd+S` o `Ctrl+S`.

### 2. Scripts locales en Python

Calcular fechas límite legales en días hábiles mexicanos considerando festivos obligatorios del artículo 74 de la Ley Federal del Trabajo:

```bash
python3 scripts/plazos_arco.py --submitted 2026-12-30 --json
```

Generar copias de tu INE sin metadatos EXIF y con marca de agua distinta para varias empresas:

```bash
python3 scripts/watermarker_ine.py ./mi-ine.jpg \
  --companies "BBVA México,Telcel,Liverpool" \
  --output-dir ./ine-marcadas
```

### 3. Como skill en tu agente de IA

Empaqueta el archivo distribuible:

```bash
python3 scripts/build_catalog.py
python3 scripts/package_skill.py
```

Esto genera `dist/privacidad-mx.skill`, listo para cargarse en Claude Desktop desde **Plugins > Add > Upload plugin** o copiando la carpeta `skills/privacidad-mx` en tu directorio local de skills de Codex, Cursor, Claude Code o Antigravity.

## English architecture summary

Most open-source data-broker removal tools assume US people-search directories and CCPA workflows. In Mexico, private citizen directories are restricted under the March 20, 2025 LFPDPPP, while real exposure concentrates in domestic commercial controllers, global B2B enrichment brokers, and public-record mirrors. Valid Mexican ARCO requests also require official ID verification, which breaks fully automated email pipelines.

`privacidad-mx` addresses those mechanics with three decoupled layers built on one compiled JSON dataset:

- **Deterministic Python core (`scripts/`):** `plazos_arco.py` encodes Mexican LFT Art. 74 business-day rules for the 20 plus 15 day statutory ARCO windows, `build_catalog.py` validates `catalog/*.md` against `catalog/schema.json`, `watermarker_ine.py` strips EXIF and stamps per-company watermarks locally, and `package_skill.py` validates and packages the distributable `.skill` archive.
- **Zero-backend static toolkit (`web/`):** `marca-de-agua-ine.html` enforces `connect-src 'none'` at the browser CSP layer while re-encoding ID images on Canvas, paired with a Spanish ARCO letter generator and searchable catalog.
- **Cross-agent skill (`skills/privacidad-mx/`):** Implements progressive disclosure with `SKILL.md` plus seven focused reference modules. It automates global non-INE broker opt-outs via Chrome and inbox confirmation checks, mines the user's mailbox for Mexican controllers that provably hold their data, and enforces a strict draft-only handoff whenever an official ID copy is required.

## Desarrollo y pruebas

```bash
python3 -m pytest -v
python3 scripts/build_catalog.py --check
python3 scripts/package_skill.py --validate-only
```

## Privacidad y aviso legal

Consulta [PRIVACY_SECURITY.md](PRIVACY_SECURITY.md) para revisar el modelo de amenazas y recomendaciones sobre marcas de agua. Este repositorio ofrece herramientas técnicas y plantillas estandarizadas; no constituye asesoría jurídica.

## Licencia

[MIT](LICENSE)
