**[Read in English](README.md)**

# Cómo construyo agentes de IA

En esta guía cuento cómo hago asistentes que dan citas o preparan presupuestos, y qué hago para que la gente se pueda fiar de ellos en el día a día: qué le dejo hacer a la IA, qué tiene que aprobar una persona y cómo lo pruebo.

Si llevas una empresa, ve directo a [las diez preguntas](docs/es/5-para-empresas.md). Se leen en tres minutos y no hace falta saber de tecnología.

Soy [Fernando Irún](https://github.com/fernandoirun). Construyo agentes, y antes hice prácticas de seguridad en Kyndryl. Lo que cuento aquí sale de dos aplicaciones de [Legium](https://legium.studio): la de un [centro de estética](https://github.com/fernandoirun/case-studies/blob/main/cases/angela-diaz-estetica.es.md), que hacemos entre mi socio, Daniel Alarcón, y yo, y la de una [instaladora eléctrica](https://github.com/fernandoirun/case-studies/blob/main/cases/maxwell.es.md), que construyó él. Al final está [quién hizo qué](#quién-hizo-qué).

Hay dos palabras que salen todo el rato. Un **agente** es un asistente que, además de contestar, prepara cosas como una cita o un presupuesto. El **modelo** es la inteligencia artificial que lleva dentro, la parte que lee y propone.

Dos intentos de engañar al asistente (29 segundos):

https://github.com/user-attachments/assets/88895d1e-74fd-4db6-b622-ffb5ff6c4c19

## Resumen

1. El modelo solo hace propuestas. El programa las comprueba y decide una persona.
2. Al modelo no le llega nada que no pueda ver la persona que pregunta, así que no se le puede escapar.
3. El texto que viene de fuera va marcado como información, porque puede traer órdenes falsas.
4. Hay cosas que el asistente ni siquiera puede pedir, como borrar a una clienta para siempre o dar acceso a alguien.
5. Si se cae la IA, se puede seguir trabajando a mano.

## Capítulos

| | Qué hay | Se lee en |
|---|---|---|
| [1. Cómo funciona una petición](docs/es/1-anatomia.md) | Una petición, del móvil a la agenda, paso a paso | 5 min |
| [2. Habilidades](docs/es/2-habilidades.md) | Cómo se le enseña un oficio a un agente, y cómo escribo cada una | 4 min |
| [3. Seguridad](docs/es/3-seguridad.md) | Qué lo frena cuando alguien lo engaña, y sus límites | 6 min |
| [4. Pruebas](docs/es/4-pruebas.md) | Un examen con sus respuestas, y lo que tuve que corregir en él | 5 min |
| [5. Para empresas](docs/es/5-para-empresas.md) | Diez preguntas antes de meter un agente. Sin saber de tecnología | 3 min |

Si solo tienes tres minutos, lee [quién hizo qué](#quién-hizo-qué), los [límites de la seguridad](docs/es/3-seguridad.md#límites) y los [errores del examen](docs/es/4-pruebas.md#errores-del-examen).

## Pruébalo

En [`example/`](example) hay una habilidad completa para una empresa eléctrica inventada, su lista de precios, un examen de 12 casos y las respuestas de dos modelos. Funciona con Python, sin IA y sin claves:

```bash
python tools/check_skill.py example/quote-draft   # ¿está bien escrita la habilidad?
python tools/score.py                             # ¿cómo lo ha hecho cada modelo?
```

El ejemplo está en inglés.

## Contenido

En este repositorio están el método, un ejemplo entero, vídeos de las aplicaciones reales funcionando con datos inventados y los límites que conozco. No están el código de los clientes, las instrucciones internas de sus asistentes, datos de nadie ni detalles que ayuden a atacarlos.

El código está abierto en [approval-inbox-agent](https://github.com/fernandoirun/approval-inbox-agent) (prepara respuestas de correo y no puede enviar sin el visto bueno de una persona), [self-hosted-automation-stack](https://github.com/fernandoirun/self-hosted-automation-stack/blob/main/README.es.md) (la misma idea como servicio completo, con n8n, Postgres, copias y avisos), [husk](https://github.com/fernandoirun/husk) (un agente mínimo) y [husksec](https://github.com/fernandoirun/husksec) (su capa de seguridad).

## Quién hizo qué

- **El asistente del centro de estética.** Daniel hizo la primera versión: el chat, la lista cerrada de acciones con su confirmación, la memoria, los permisos y el cifrado. Yo hice las habilidades, las instrucciones actuales, el escudo contra la manipulación (sobre la base de Daniel, que ya trataba los datos de fuera como información), el registro que delata los cambios, las pruebas de ataque y las respuestas habladas.
- **Maxwell.** Lo diseñó y lo construyó Daniel, incluido el motor que convierte bocetos en esquemas. Yo ayudé con los presupuestos de mantenimiento, la documentación y la parte comercial.
- **Esta guía y su ejemplo.** Son míos: qué se cuenta, las decisiones y las pruebas.

## Licencia

El código y el ejemplo tienen licencia [MIT](LICENSE), así que puedes usarlos.
