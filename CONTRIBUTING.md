# Contribuir a privacidad-mx

Las empresas en México actualizan con frecuencia sus Avisos de Privacidad, correos ARCO y portales web. Las contribuciones más valiosas son altas verificadas y correcciones de enlaces rotos en `catalog/*.md`.

## Reglas para agregar o corregir una entidad

1. **Verifica siempre en la fuente oficial.** Extrae `privacy_notice_url`, `opt_out_url` y `arco_email` directamente del *Aviso de Privacidad* vigente publicado en el dominio oficial de la empresa. Nunca adivines correos genéricos como `privacidad@empresa.com`.
2. **Respeta el esquema de columnas.** Mantén exactamente las 12 columnas definidas en `catalog/schema.json`:
   `id`, `name`, `tier`, `sector`, `country_scope`, `privacy_notice_url`, `opt_out_method`, `opt_out_url`, `arco_email`, `requires_official_id`, `secondary_opt_out_notes`, `last_verified`.
3. **Si la empresa no acepta correo ARCO, deja `arco_email` vacío.** Indica en `opt_out_method` si usa `web_form` o `portal_account` y explica el flujo exacto en `secondary_opt_out_notes`.
4. **Distingue Oposición de Cancelación.** En bancos, telefónicas y tiendas con cuentas activas, señala claramente si conviene ejercer *Oposición a finalidades secundarias* para no perder el servicio principal.
5. **Usa fecha real en `last_verified`.** Formato `YYYY-MM-DD` del día en que comprobaste el enlace.

## Verificación local antes de abrir un Pull Request

```bash
python3 scripts/build_catalog.py
python3 scripts/build_catalog.py --check
python3 scripts/package_skill.py --validate-only
python3 -m pytest -v
```

Incluye `catalog/catalog.json`, `web/data/catalog.json` y `skills/privacidad-mx/catalog.json` actualizados en tu commit para que el workflow de CI apruebe sin diferencias.
