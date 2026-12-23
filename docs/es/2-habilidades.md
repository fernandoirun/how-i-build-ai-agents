**[Read in English](../en/2-skills.md)** · [Guía](../../README.es.md) · Anterior: [Anatomía](1-anatomia.md) · Siguiente: [Seguridad](3-seguridad.md)

# 2. Habilidades, o cómo enseñarle un oficio

En una cocina hay fichas plastificadas en la pared: cuándo se usa esta receta, los pasos, lo que no se hace nunca, cómo saber que ha salido bien. Nadie se las lee todas antes de freír un huevo.

Una habilidad (*skill*) es esa ficha, para un agente de IA. En la práctica es [una carpeta con un fichero `SKILL.md`](https://agentskills.io/specification): una cabecera que dice para qué sirve y, debajo, las instrucciones.

```
quote-draft/
├── SKILL.md              cuándo se usa, los pasos, las reglas
└── references/
    └── price-list.md     solo se abre cuando hace falta
```

Hay una completa en este repositorio, en inglés: [`example/quote-draft`](../../example/quote-draft/SKILL.md). La empresa es inventada, la habilidad funciona.

## Por qué no un solo texto largo

Porque todo lo que le pones delante a un modelo compite por su atención, y lo pagas en cada mensaje.

En el asistente del centro de estética, medido en la copia donde probamos los cambios:

| Lo que lee el modelo | Caracteres |
|---|---|
| El núcleo: su papel, sus límites y una línea por habilidad | unos 20.000 |
| Lo mismo con las 32 habilidades abiertas a la vez | unos 122.000 |

Así que el modelo ve siempre los títulos de la estantería, y abre solo lo que pide el encargo.

```mermaid
flowchart LR
  M["Mensaje"] --> P{"¿El programa ve<br/>qué trabajo es?"}
  P -->|sí| L["Carga esa habilidad<br/>y sus compañeras"]
  P -->|no| C["El modelo ve<br/>solo los títulos"]
  C -->|"necesito esta"| L
  C --> R["Respuesta"]
  L --> R
```

Si el modelo pide una habilidad que no tiene, el programa le vuelve a preguntar con ella cargada. Una sola vez por mensaje, para que no dé vueltas en círculo. Y una habilidad de la dueña no se le ofrece a nadie más, aunque el modelo la pida.

## Cómo escribo una

**1. La descripción dice cuándo sí y cuándo no.** Es lo único que se lee siempre, así que decide si la habilidad se usa. La del ejemplo acaba diciendo que no sirve para facturas, quejas ni citas.

**2. Pensar en quién recibe el resultado.** La del ejemplo empieza por la encargada que lee el presupuesto en el móvil, entre dos llamadas. Desde ahí, la mitad de las reglas salen solas: una duda no se esconde nunca.

**3. Cada regla lleva su motivo.** «No des un total parcial» se incumple con facilidad. «No des un total parcial, porque se lee como si fuera el precio» sirve también para los casos que no se me ocurrieron.

**4. Un oficio por habilidad.** Si necesita otra, lo dice y van juntas. La de los plantones se trae la de la agenda.

**5. La seguridad no es una habilidad.** Una habilidad puede no cargarse. Lo que protege los datos tiene que estar siempre, y casi todo vive en el código, no en las instrucciones.

**6. Una habilidad necesita su examen.** Al menos una petición del día a día que tiene que activarla, y alguna parecida que no. En las habilidades más nuevas del centro, una prueba exige lo primero. A dos de las mías todavía les falta el suyo. Más en [Pruebas](4-pruebas.md).

## Del tropiezo a la regla

Las habilidades mejoran porque algo salió mal. Tres casos de verdad:

- Al probar con el modelo real, una frase sobre las vacaciones del equipo no cargaba la habilidad del equipo. Ampliamos lo que la activa, y esa frase se quedó como prueba para siempre.
- En un texto comercial de Legium se coló un servicio que no se había entregado. La regla desde entonces: cada afirmación se contrasta con su fuente antes de salir. Eso también tiene su prueba.
- La del ejemplo de este repositorio ponía un aviso y no lo explicaba. Por eso perdió un examen contra unas instrucciones cortas. La historia entera, con sus números, está en el [capítulo 4](4-pruebas.md).

Después de cada tropiezo, una regla. Después de cada regla, una prueba.

## Yo también trabajo así

Uso habilidades en mi propio trabajo con Claude, no solo dentro de las aplicaciones. Una le hace pensar en quién va a leer el resultado y comprobar los hechos antes de ponerse a escribir. Otra cierra cada encargo con próximos pasos que merezcan la pena, y una de sus pruebas comprueba que se calle tras una pregunta rápida. La tercera documenta lo que montamos. La cuarta mantiene ordenadas las carpetas: empieza por un inventario, me enseña el plan y no mueve nada hasta que digo que sí.

Esta guía la he escrito con Claude, usando la primera.

## Una advertencia

Una habilidad son instrucciones que tu agente va a obedecer. Instalar la de un desconocido es como ejecutar el programa de un desconocido: [Anthropic recomienda](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) usar solo las de fuentes de confianza. Léela antes de instalarla. Entera, con sus ficheros adjuntos.

---

Siguiente: [3. Seguridad, o qué pasa cuando alguien intenta engañarlo](3-seguridad.md)
