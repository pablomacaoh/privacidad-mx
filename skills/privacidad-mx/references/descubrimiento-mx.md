# Descubrimiento en México: bandeja de entrada y búsqueda abierta

En México la exposición principal rara vez está en buscadores estadounidenses de personas. Proviene de empresas mexicanas con las que ya interactuaste, brokers B2B globales que indexan tu correo laboral y agregadores de registros públicos.

## Paso A: minería de bandeja de entrada

Pide permiso explícito al usuario antes de consultar su correo conectado. Ejecuta búsquedas de solo lectura para detectar empresas mexicanas que ya tienen sus datos:

- `"Aviso de Privacidad"`
- `"derechos ARCO"`
- `"finalidades secundarias"`
- `"revocación del consentimiento"`
- `("promociones" OR "ofertas" OR "estado de cuenta") (".com.mx" OR "México")`

Extrae los dominios emisores únicos y cruza contra `catalog.json`:

1. **Coincide con el catálogo:** marca la empresa como prioridad **High**, pregunta al usuario si mantiene cuenta o servicio activo, y verifica si procede *Oposición a finalidades secundarias* o *Cancelación*.
2. **No está en el catálogo:** busca la página oficial de *Aviso de Privacidad* del dominio en la web, localiza el correo o formulario de derechos ARCO y confirma si exige identificación oficial. Nunca inventes correos como `privacidad@dominio.com` sin leerlos en el aviso vigente.

## Paso B: búsqueda abierta con dos apellidos

En México los registros oficiales, cédulas y boletines judiciales aparecen con los dos apellidos completos. Ejecuta búsquedas con comillas combinando variantes:

- `"Nombre ApellidoPaterno ApellidoMaterno"`
- `"Nombre ApellidoPaterno ApellidoMaterno" "Ciudad"`
- `"Nombre ApellidoPaterno ApellidoMaterno" ("BúhoLegal" OR "Dateas" OR "boletín judicial")`
- `"Nombre ApellidoPaterno ApellidoMaterno" ("cédula profesional" OR "RFC" OR "CURP")`
- `"correo@empresa.com"` y `"teléfono"` entre comillas para detectar filtraciones directas en foros, PDFs o directorios B2B.

Clasifica cada resultado en **Listed** cuando abriste la página y confirmaste coincidencia, **Possible match** cuando requiere confirmación del usuario por homonimia, **No record found** cuando la búsqueda regresó vacía y **Couldn't check** cuando hubo bloqueo o muro de pago.

## Paso C: revisión en brokers B2B globales

Si el usuario tiene perfil profesional o correo corporativo en México, revisa las entradas de `catalog.json` con `tier == "global_b2b"`, priorizando Apollo.io, ZoomInfo, Lusha, RocketReach, SignalHire, Hunter.io, ContactOut, People Data Labs y LiveRamp.
