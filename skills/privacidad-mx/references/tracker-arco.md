# Tracker de solicitudes ARCO y opt-outs

Mantén el tracker en una hoja de cálculo local, archivo CSV o tabla del usuario. No guardes números de teléfono completos, domicilios, CURP, RFC ni imágenes de INE dentro del tracker; registra únicamente el tipo de dato expuesto.

## Columnas estándar

| Columna | Contenido |
| --- | --- |
| Entidad | Nombre oficial desde `catalog.json` o del *Aviso de Privacidad* |
| Tier | `tier0_registry`, `global_b2b`, `mx_aggregator`, `mx_controller` |
| Prioridad | `High`, `Medium`, `Low` |
| Derecho / Acción | `Oposición secundarias`, `Cancelación`, `Opt-out B2B`, `Desindexación Google`, `Registro Tier 0` |
| Requiere INE | `Sí` o `No` |
| Estado | Uno de los estados válidos abajo |
| Canal usado | Correo ARCO, formulario web o portal oficial |
| Fecha envío | `YYYY-MM-DD` real del envío |
| Límite 20 días | Calculado con `scripts/plazos_arco.py` |
| Fecha procedencia | `YYYY-MM-DD` cuando el responsable aprueba |
| Límite ejecución 15 días | Calculado con `scripts/plazos_arco.py --approved` |
| Ventana SABG | Fecha límite para escalar ante la SABG si incumple |
| Folio / Referencia | Número de caso asignado por la empresa |
| Próximo paso | Acción concreta para el usuario o el agente |

## Estados válidos

- `To do`: identificado pero sin borrador ni formulario enviado.
- `Draft ready`: borrador guardado para que el usuario adjunte INE con marca de agua y envíe.
- `Needs user`: esperando CAPTCHA, confirmación presencial o aclaración del usuario.
- `Check email`: formulario enviado, pendiente de abrir enlace de confirmación.
- `Submitted`: enviado y con reloj legal en curso.
- `Approved pending`: la empresa declaró procedente el derecho; corre plazo de 15 días hábiles para ejecutar.
- `Confirmed`: baja, oposición o desindexación confirmada por escrito o verificada en línea.
- `No record found`: la empresa confirmó que no posee datos del titular.
- `Overdue SABG`: venció el plazo de 20 o 15 días hábiles; listo para escalamiento ante la Secretaría Anticorrupción y Buen Gobierno.
- `Declined`: rechazado; documentar motivo legal para decidir si procede escalamiento.
