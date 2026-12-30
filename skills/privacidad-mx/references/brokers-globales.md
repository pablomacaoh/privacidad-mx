# Ejecución en brokers globales B2B con Chrome y correo

Aplica este flujo a las entradas de `catalog.json` con `tier == "global_b2b"` y `requires_official_id == false`.

## Reglas de navegador y CAPTCHA

1. Abre el enlace `opt_out_url` en el navegador Chrome conectado del usuario.
2. Verifica si el sitio muestra un buscador previo para copiar la URL del perfil, como RocketReach o SignalHire.
3. Llena todos los campos aprobados por el usuario, dejando intactos CAPTCHAs, casillas legales y botones de envío sujetos a términos.
4. Prepara hasta cinco pestañas listas para intervención humana en un solo bloque y renombra cada pestaña con el prefijo exacto:
   `👉 YOU: Nombre del sitio (acción pendiente)`
5. Cierra de inmediato pestañas terminadas o bloqueadas para evitar desorden.
6. Cuando el usuario indique que terminó las comprobaciones humanas, revisa cada pestaña para confirmar el mensaje exacto del sitio antes de cambiar el estado en el tracker.

## Confirmaciones por correo

La mayoría de los brokers B2B como Apollo, ZoomInfo, Hunter y RocketReach envían un enlace o código de verificación con vigencia de 10 a 30 minutos.

1. Pide autorización una sola vez al inicio de la sesión para abrir enlaces de confirmación correspondientes a solicitudes ya aprobadas.
2. Tras enviar cada formulario, busca en toda la bandeja de entrada, no solo en una carpeta de filtros.
3. Abre el enlace o introduce el código, verifica el mensaje final de confirmación y actualiza el tracker a `Submitted` o `Confirmed`.
4. No cambies de lote ni cierres la sesión con correos de confirmación sin abrir.

## Bloqueos geográficos

Si un portal estadounidense rechaza IPs de México o exige un estado de Estados Unidos bajo declaración legal, no inventes datos ni disfraces la ubicación. Marca el bloqueador como `Geo-blocked` en el tracker y envía una única solicitud voluntaria de supresión por correo a la dirección de privacidad del sitio si existe.
