**[Read in English](../en/2-skills.md)** · [Guía](../../README.es.md) · Anterior: [Cómo funciona una petición](1-anatomia.md) · Siguiente: [Seguridad](3-seguridad.md)

# 2. Habilidades

Una habilidad (*skill*) es [una carpeta con un fichero `SKILL.md`](https://agentskills.io/specification) donde pone cuándo toca hacer un trabajo, los pasos y lo que no se hace nunca.

```
quote-draft/
├── SKILL.md              cuándo se usa, los pasos, las reglas
└── references/
    └── price-list.md     solo se abre cuando hace falta
```

Esa es la de [`example/quote-draft`](../../example/quote-draft/SKILL.md). Está entera, en inglés y para una empresa inventada.

El asistente del centro de estética tiene 32 en la copia de pruebas. Leerlas todas serían unos 122.000 caracteres en cada mensaje, que se pagan, así que lo que lee siempre son unos 20.000, con su papel, sus límites y una línea por habilidad, y de ahí abre la que le hace falta:

```mermaid
flowchart LR
  M["Mensaje"] --> P{"¿El programa ve<br/>qué trabajo es?"}
  P -->|sí| L["Carga esa habilidad<br/>y sus compañeras"]
  P -->|no| C["El modelo ve<br/>solo los títulos"]
  C -->|"necesito esta"| L
  C --> R["Respuesta"]
  L --> R
```

Si por el mensaje se ve qué trabajo es, la carga el programa y listo. Si no, el modelo tiene los títulos, pide una y el programa le vuelve a preguntar con ella cargada, una vez por mensaje como mucho para que no se quede dando vueltas. Las de la dueña no se le ofrecen a nadie más, aunque el modelo las pida.

El problema es cuando no se carga lo que toca. En una demo le pedí al asistente que me llevara a una pantalla y no salió ni el botón, y resulta que el mapa de la aplicación solo le llegaba si se lo preguntabas con un «dónde está». Con un «llévame» no le llegaba nada. Eso ya está cambiado. Hubo otra frase, sobre las vacaciones del equipo, que no cargaba la habilidad del equipo, y se ha quedado como prueba.

## Cómo escribo una

Lo que más cuenta es la descripción, que es lo único que se lee siempre, y si está mal la habilidad no se abre. Pongo cuándo se usa y también cuándo no. La del ejemplo acaba diciendo que no es para facturas, quejas ni citas.

Después pienso en quién va a leer el resultado. En el ejemplo es la encargada, que abre el presupuesto en el móvil entre dos llamadas, y por eso hay una regla que dice que las dudas se enseñan siempre. También pongo el motivo de cada regla. Si solo dice «no des un total parcial» es fácil que se la salte, y si dice que un total parcial se lee como si fuera el precio, le vale también para casos en los que yo no había pensado.

Los permisos no van en la habilidad, van en el código, porque una habilidad puede no cargarse. Y todas deberían tener su examen, como el de [Pruebas](4-pruebas.md), pero a dos de las mías todavía les falta.

## Las que uso yo

Para mi trabajo tengo unas cuantas, por ejemplo una que ordena carpetas, que primero hace un inventario, me enseña el plan y no mueve nada hasta que le digo que sí. Hay otra que cierra cada encargo con los próximos pasos, y tiene una prueba para ver que se calla después de una pregunta rápida.

Si vas a instalar una de otra persona léela entera antes, con sus adjuntos, porque tu agente va a hacer lo que ponga. [Anthropic recomienda](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview) usar solo las de fuentes de confianza.

Siguiente: [3. Seguridad](3-seguridad.md)
