# Seguimiento de plazos y escalamiento ante la SABG

Con la entrada en vigor de la nueva LFPDPPP publicada el 20 de marzo de 2025, la **Secretaría Anticorrupción y Buen Gobierno** asumió las atribuciones de vigilancia, protección de derechos ARCO y sanción en el sector privado que antes ejercía el extinto INAI.

## Cálculo exacto de plazos

Usa siempre el script determinista para evitar errores de calendario con fines de semana y días inhábiles oficiales del artículo 74 de la Ley Federal del Trabajo:

```bash
python3 scripts/plazos_arco.py --submitted YYYY-MM-DD --json
```

Si la empresa notificó procedencia en fecha `YYYY-MM-DD`, calcula el límite de ejecución de 15 días hábiles:

```bash
python3 scripts/plazos_arco.py --submitted YYYY-MM-DD --approved YYYY-MM-DD --json
```

## Cuándo escalar

Inicia un **Procedimiento de Protección de Derechos** ante la Secretaría Anticorrupción y Buen Gobierno dentro de los 15 días hábiles posteriores a cualquiera de estos supuestos:

1. La empresa no respondió al concluir el plazo de 20 días hábiles sin notificar prórroga justificada.
2. La empresa negó de forma injustificada tu derecho ARCO o entregó una respuesta incompleta.
3. La empresa declaró procedente la solicitud pero incumplió el plazo adicional de 15 días hábiles para ejecutar la cancelación u oposición.

## Paquete de evidencia para el usuario

Prepara un expediente ordenado con cuatro piezas antes de que el usuario ingrese su trámite en los canales oficiales de la Secretaría Anticorrupción y Buen Gobierno en https://www.gob.mx/buengobierno o vía la Plataforma Nacional de Transparencia en https://www.plataformadetransparencia.org.mx:

1. Copia en PDF del correo enviado a la dirección oficial publicada en el *Aviso de Privacidad* de la empresa, mostrando fecha, destinatario y remitente.
2. Aviso de Privacidad vigente o captura donde conste el canal oficial ARCO del responsable.
3. Copia de la respuesta de la empresa, si existió, o constancia de silencio tras vencer la fecha `response_due_20d`.
4. Resumen cronológico redactado en español formal:

> **Hechos para Procedimiento de Protección de Derechos ante la Secretaría Anticorrupción y Buen Gobierno**
>
> El día [FECHA_ENVIO] presenté solicitud formal de ejercicio de derechos ARCO ([DERECHO]) ante [EMPRESA] a través del canal señalado en su Aviso de Privacidad ([CORREO O PORTAL]), acreditando mi identidad con identificación oficial vigente.
>
> El plazo legal de 20 días hábiles previsto en la Ley Federal de Protección de Datos Personales en Posesión de los Particulares vigente venció el [FECHA_DIA_20]. A la fecha [HOY], el responsable [no emitió respuesta alguna / negó injustificadamente la solicitud / no ejecutó la determinación aprobada el FECHA_APROBACION cuyo plazo de 15 días hábiles venció el FECHA_EJECUCION].
>
> Solicito la intervención de la Secretaría Anticorrupción y Buen Gobierno para garantizar el ejercicio efectivo de mis derechos ARCO y, en su caso, iniciar las verificaciones o sanciones que correspondan.

Canal institucional de orientación reportado por la Secretaría Anticorrupción y Buen Gobierno: `unidadtransparencia@buengobierno.gob.mx` y teléfono `55 2000 3000`. Verifica siempre el portal oficial vigente antes de presentar el escrito.
