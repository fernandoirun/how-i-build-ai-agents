**[Read in English](README.md)**

# Cómo construyo agentes de IA

Hacer una demo de un asistente que da citas o prepara presupuestos es fácil. Lo difícil es poder fiarse de él en el día a día. Aquí cuento cómo trabajo para conseguirlo: qué puede hacer la IA, qué no, quién decide y cómo lo compruebo.

**¿Llevas una empresa?** Ve directo a [las diez preguntas](docs/es/5-para-empresas.md): tres minutos, sin saber de tecnología.

Soy [Fernando Irún](https://github.com/fernandoirun). Construyo agentes, y antes hice prácticas de seguridad en Kyndryl. Lo que cuento aquí sale de dos aplicaciones de [Legium](https://legium.studio): la de un [centro de estética](https://github.com/fernandoirun/case-studies/blob/main/cases/angela-diaz-estetica.es.md), que hacemos entre mi socio, Daniel Alarcón, y yo, y la de una [instaladora eléctrica](https://github.com/fernandoirun/case-studies/blob/main/cases/maxwell.es.md), que construyó él. Al final está [quién hizo qué](#quién-hizo-qué).

Dos palabras que salen todo el rato. Un **agente** es un asistente que, además de contestar, prepara cosas: una cita, un presupuesto. El **modelo** es la inteligencia artificial que lleva dentro, la parte que lee y propone.

**Alguien intenta engañar al asistente, dos veces** (29 segundos):

https://github.com/user-attachments/assets/88895d1e-74fd-4db6-b622-ffb5ff6c4c19

## La guía entera en cinco líneas

1. **El modelo propone, el programa comprueba y una persona decide.**
2. **Lo que alguien no puede ver no le llega al modelo.** Lo que no está no se puede escapar.
3. **El texto de fuera es información, no órdenes.**
4. **La acción más segura es la que no existe.**
5. **Si se cae la IA, el trabajo sigue.**

## Capítulos

| | Qué hay | Se lee en |
|---|---|---|
| [1. Qué pasa cuando le pides algo](docs/es/1-anatomia.md) | Una petición, del móvil a la agenda, paso a paso | 5 min |
| [2. Habilidades](docs/es/2-habilidades.md) | Cómo se le enseña un oficio a un agente, y cómo escribo cada una | 4 min |
| [3. Seguridad](docs/es/3-seguridad.md) | Qué lo frena cuando alguien lo engaña, y qué no afirmo | 6 min |
| [4. Pruebas](docs/es/4-pruebas.md) | Un examen con sus respuestas, y las tres veces que el examen estaba mal | 5 min |
| [5. Para empresas](docs/es/5-para-empresas.md) | Diez preguntas antes de meter un agente. Sin saber de tecnología | 3 min |

Si me vas a entrevistar y tienes tres minutos: [quién hizo qué](#quién-hizo-qué), [lo que no afirmo](docs/es/3-seguridad.md#lo-que-no-afirmo) y [las tres veces que el examen estaba mal](docs/es/4-pruebas.md#el-examen-estaba-mal-tres-veces).

## Pruébalo

En [`example/`](example) hay una habilidad completa para una empresa eléctrica inventada, su lista de precios, un examen de 12 casos y las respuestas de dos modelos. Funciona con Python, sin IA y sin claves:

```bash
python tools/check_skill.py example/quote-draft   # ¿está bien escrita la habilidad?
python tools/score.py                             # ¿cómo lo ha hecho cada modelo?
```

El ejemplo está en inglés.

## Qué hay aquí y qué no

**Hay:** el método, un ejemplo entero, vídeos de las aplicaciones reales funcionando con datos inventados y los límites que conozco.

**No hay:** código de clientes, las instrucciones internas de sus asistentes, datos de nadie ni detalles que ayuden a atacarlos.

Donde sí está el código: [approval-inbox-agent](https://github.com/fernandoirun/approval-inbox-agent) (prepara respuestas de correo y no puede enviar sin el visto bueno de una persona), [self-hosted-automation-stack](https://github.com/fernandoirun/self-hosted-automation-stack/blob/main/README.es.md) (la misma idea como servicio completo, con n8n, Postgres, copias y avisos), [husk](https://github.com/fernandoirun/husk) (un agente mínimo) y [husksec](https://github.com/fernandoirun/husksec) (su capa de seguridad).

## Quién hizo qué

- **El asistente del centro de estética.** Daniel hizo la primera versión: el chat, la lista cerrada de acciones con su confirmación, la memoria, los permisos y el cifrado. Yo hice las habilidades, las instrucciones actuales, el escudo contra la manipulación (sobre la base de Daniel, que ya trataba los datos de fuera como información), el registro que delata los cambios, las pruebas de ataque y las respuestas habladas.
- **Maxwell.** Lo diseñó y lo construyó Daniel, incluido el motor que convierte bocetos en esquemas. Yo ayudé con los presupuestos de mantenimiento, la documentación y la parte comercial.
- **Esta guía y su ejemplo.** Son míos: qué se cuenta, las decisiones y las pruebas. El texto y el código los he trabajado con Claude, y respondo de cada línea. Las aplicaciones también se programan con herramientas de IA, sobre todo Claude Code.

## Licencia

El código y el ejemplo, [MIT](LICENSE). Úsalos.
