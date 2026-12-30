# Plantillas ARCO 2025 y opt-out global

Todas las plantillas mexicanas se fundamentan en la Ley Federal de Protección de Datos Personales en Posesión de los Particulares publicada en el Diario Oficial de la Federación el 20 de marzo de 2025 y señalan a la Secretaría Anticorrupción y Buen Gobierno como autoridad competente en sustitución del extinto INAI.

Antes de usar cualquier plantilla mexicana:

1. Calcula las fechas exactas con `python3 scripts/plazos_arco.py --submitted YYYY-MM-DD --json`.
2. Sustituye todos los campos para que el usuario no tenga que rellenar corchetes.
3. Si el controlador requiere INE, guarda el texto como borrador y nunca lo envíes automáticamente.

## Plantilla 1: Oposición a finalidades secundarias y publicidad

Usar cuando el usuario mantiene cuenta bancaria, línea telefónica, tarjeta o suscripción activa con la empresa.

> **Asunto:** Solicitud de Ejercicio de Derechos ARCO (Oposición a finalidades secundarias) - [EMPRESA]
>
> Fecha: [YYYY-MM-DD]
> A quien corresponda / Departamento de Protección de Datos Personales
> [EMPRESA]
>
> Con fundamento en el artículo 16 de la Constitución Política de los Estados Unidos Mexicanos y la Ley Federal de Protección de Datos Personales en Posesión de los Particulares publicada en el Diario Oficial de la Federación el 20 de marzo de 2025, yo, [NOMBRE COMPLETO], ejerzo mi derecho de OPOSICIÓN respecto del tratamiento de mis datos personales para cualquier finalidad secundaria, incluyendo mercadotecnia, publicidad, prospección comercial, elaboración de perfiles y transferencias a terceros con fines comerciales.
>
> Aclaro expresamente que esta solicitud se limita a finalidades secundarias y no implica la cancelación de los servicios principales o contratos vigentes que mantengo con ustedes.
>
> Datos del titular para recibir respuesta y notificaciones:
> Nombre completo: [NOMBRE COMPLETO]
> Correo electrónico: [CORREO]
> Referencia opcional: [TELEFONO O NUMERO DE CLIENTE SI APLICA]
> Acreditación de identidad: Adjunto copia digital de mi identificación oficial vigente con marca de agua de uso exclusivo para este trámite.
>
> Solicito acusar de recibido y notificar la procedencia dentro del plazo legal máximo de 20 días hábiles, fecha límite [FECHA_DIA_20], así como hacerla efectiva dentro de los 15 días hábiles siguientes. De no recibir respuesta o ante una negativa injustificada, me reservo el derecho de iniciar el Procedimiento de Protección de Derechos ante la Secretaría Anticorrupción y Buen Gobierno.
>
> Atentamente,
> [NOMBRE COMPLETO]

## Plantilla 2: Cancelación total de datos personales

Usar solo cuando el usuario cerró su cuenta, nunca autorizó el registro o desea eliminación definitiva.

> **Asunto:** Solicitud de Ejercicio de Derechos ARCO (Cancelación de datos personales) - [EMPRESA]
>
> Fecha: [YYYY-MM-DD]
> A quien corresponda / Departamento de Protección de Datos Personales
> [EMPRESA]
>
> Con fundamento en el artículo 16 de la Constitución Política de los Estados Unidos Mexicanos y la Ley Federal de Protección de Datos Personales en Posesión de los Particulares publicada en el Diario Oficial de la Federación el 20 de marzo de 2025, yo, [NOMBRE COMPLETO], ejerzo mi derecho de CANCELACIÓN respecto de todos los datos personales que obran en sus bases de datos, listas comerciales y archivos físicos o electrónicos, solicitando su bloqueo y supresión definitiva, así como la inclusión en su lista de exclusión para impedir nuevas recopilaciones o contactos comerciales.
>
> En caso de existir una obligación legal de conservación temporal, solicito se me indique el fundamento exacto y el plazo de bloqueo aplicable.
>
> Datos del titular para recibir respuesta y notificaciones:
> Nombre completo: [NOMBRE COMPLETO]
> Correo electrónico: [CORREO]
> Referencia o URL: [REFERENCIA SI APLICA]
> Acreditación de identidad: Adjunto copia digital de mi identificación oficial vigente con marca de agua de uso exclusivo para este trámite.
>
> Solicito acusar de recibido y notificar su determinación dentro del plazo legal de 20 días hábiles, fecha límite [FECHA_DIA_20], y hacer efectiva la cancelación dentro de los 15 días hábiles siguientes. En caso de incumplimiento, me reservo el derecho de acudir ante la Secretaría Anticorrupción y Buen Gobierno mediante el Procedimiento de Protección de Derechos.
>
> Atentamente,
> [NOMBRE COMPLETO]

## Plantilla 3: Opt-out en inglés para brokers globales B2B

Usar para entradas `global_b2b` sin formulario web funcional o cuando el portal pide correo a `privacy@...`.

> **Subject:** Data deletion and opt-out request - [FULL NAME]
>
> Hello Privacy Team,
>
> Please delete my personal and professional records from your databases and commercial products, opt me out of any sale, sharing, or enrichment redistribution, and place my identifiers on your suppression list so my profile is not re-ingested.
>
> Full name: [FULL NAME]
> Email: [WORK OR PERSONAL EMAIL]
> Location: [CITY, STATE], Mexico
> Profile URL: [URL IF FOUND]
>
> Please confirm once suppression is complete or let me know if no record exists.
>
> Thank you,
> [FULL NAME]
