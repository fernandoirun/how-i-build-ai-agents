**[Read in English](../en/2-skills.md)** · [Guía](../../README.es.md) · Anterior: [Cómo funciona una petición](1-anatomia.md) · Siguiente: [Seguridad](3-seguridad.md)

# 2. Habilidades

Una habilidad (*skill*) es como una ficha de cocina para un agente de IA. Dice cuándo se usa, los pasos, lo que no se hace nunca y cómo saber que ha salido bien, y el agente solo abre la que le hace falta. En la práctica es [una carpeta con un fichero `SKILL.md`](https://agentskills.io/specification): una cabecera que dice para qué sirve y, debajo, las instrucciones.

```
quote-draft/
├── SKILL.md              cuándo se usa, los pasos, las reglas
└── references/
    └── price-list.md     solo se abre cuando hace falta
```

Hay una completa en este repositorio, en inglés: [`example/quote-draft`](../../example/quote-draft/SKILL.md). La empresa es inventada, pero la habilidad funciona.

## Tamaño de las instrucciones

No uso un solo texto largo porque todo lo que lee el modelo compite por su atención, y además se paga en cada mensaje.

En el asistente del centro de estética, medido en la copia donde probamos los cambios:

| Lo que lee el modelo | Caracteres |
|---|---|
| El núcleo: su papel, sus límites y una línea por habilidad | unos 20.000 |
| Lo mismo con las 32 habilidades abiertas a la vez | unos 122.000 |

El modelo ve siempre la lista de títulos y solo abre las habilidades que pide el encargo.

```mermaid
flowchart LR
  M["Mensaje"] --> P{"¿El programa ve<br/>qué trabajo es?"}
  P -->|sí| L["Carga esa habilidad<br/>y sus compañeras"]
  P -->|no| C["El modelo ve<br/>solo los títulos"]
  C -->|"necesito esta"| L
  C --> R["Respuesta"]
  L --> R
```

Si el modelo pide una habilidad que no tiene, el programa le vuelve a preguntar con ella cargada, pero solo una vez por mensaje, para que no dé vueltas en círculo. Las habilidades de la dueña no se le ofrecen a nadie más, aunque el modelo las pida.

## Cómo escribo una

- En la descripción pongo cuándo se usa y cuándo no. Es lo único que se lee siempre, y de ella depende que la habilidad se use. La del ejemplo acaba diciendo que no sirve para facturas, quejas ni citas.
- Pienso en la persona que va a recibir el resultado. La del ejemplo empieza por la encargada que lee el presupuesto en el móvil, entre dos llamadas. De ahí salen muchas de las reglas, por ejemplo que una duda siempre se tiene que enseñar.
- Al lado de cada regla pongo el motivo. «No des un total parcial» se incumple con facilidad. «No des un total parcial, porque se lee como si fuera el precio» sirve también para los casos que no se me ocurrieron.
- Cada habilidad hace un solo trabajo. Si necesita otra, lo dice y se cargan juntas. La de los plantones se trae la de la agenda.
- La seguridad la dejo fuera de las habilidades, casi toda en el código. A veces una habilidad no se carga, y lo que protege los datos tiene que estar siempre.
- Cada una necesita su examen, con al menos una petición del día a día que tiene que activarla y alguna parecida que no. En las habilidades más nuevas del centro, una prueba comprueba que esté la primera. A dos de las mías todavía les falta el suyo. Hay más sobre esto en [Pruebas](4-pruebas.md).

## Errores

Tres errores de verdad que acabaron en una regla con su prueba:

- Al probar con el modelo real, una frase sobre las vacaciones del equipo no cargaba la habilidad del equipo. Ampliamos lo que la activa, y esa frase se quedó como prueba para siempre.
- En un texto comercial de Legium se coló un servicio que no se había entregado. Desde entonces, cada afirmación se contrasta con su fuente antes de salir.
- La del ejemplo de este repositorio ponía un aviso y no lo explicaba, y por eso perdió un examen contra unas instrucciones cortas. Los números están en el [capítulo 4](4-pruebas.md).

## Habilidades que uso yo

Para mi propio trabajo también tengo unas cuantas. Una hace que el agente compruebe los hechos y piense en quién va a recibir el resultado antes de empezar. Otra cierra cada encargo con próximos pasos que merezcan la pena, y una de sus pruebas comprueba que se calle tras una pregunta rápida. Hay una que documenta lo que montamos y otra que mantiene ordenadas las carpetas: empieza por un inventario, me enseña el plan y no mueve nada hasta que digo que sí.

## Habilidades de otras personas

Tu agente va a obedecer lo que diga una habilidad, así que instalar la de un desconocido es como ejecutar un programa suyo. [Anthropic recomienda](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) usar solo las de fuentes de confianza. Léela entera antes de instalarla, con sus ficheros adjuntos.

---

Siguiente: [3. Seguridad](3-seguridad.md)
