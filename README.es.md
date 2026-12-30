**[Read in English](README.md)**

# Cómo construyo agentes de IA

Soy [Fernando Irún](https://github.com/fernandoirun). Hice prácticas de seguridad en Kyndryl y ahora tengo [Legium](https://legium.studio) con Daniel Alarcón, donde hacemos asistentes para empresas pequeñas. Aquí cuento cómo van por dentro y cómo los pruebo.

Casi todo sale del asistente de un [centro de estética](https://github.com/fernandoirun/case-studies/blob/main/cases/angela-diaz-estetica.es.md), que lo hacemos entre los dos. Le pides que pase a una clienta al jueves, te deja el cambio preparado y hasta que no le das a sí no se mueve nada. También hay cosas de la aplicación de una [instaladora eléctrica](https://github.com/fernandoirun/case-studies/blob/main/cases/maxwell.es.md), que la construyó Daniel.

Si no programas y te quieren vender un agente, sáltate todo esto y ve a [las diez preguntas](docs/es/5-para-empresas.md).

## Capítulos

1. [Cómo funciona una petición](docs/es/1-anatomia.md), desde el móvil hasta la agenda
2. [Habilidades](docs/es/2-habilidades.md)
3. [Seguridad](docs/es/3-seguridad.md)
4. [Pruebas](docs/es/4-pruebas.md), con el examen que mi habilidad perdió contra unas instrucciones cortas y [los fallos que tenía el examen](docs/es/4-pruebas.md#errores-del-examen)
5. [Para empresas](docs/es/5-para-empresas.md)

El vídeo es del tercero. Intentan engañar al asistente dos veces (29 segundos, con datos inventados):

https://github.com/user-attachments/assets/88895d1e-74fd-4db6-b622-ffb5ff6c4c19

## El ejemplo

En [`example/`](example) está la habilidad del examen, que prepara presupuestos para una empresa eléctrica inventada, con su lista de precios, los 12 casos y lo que contestaron dos modelos. Está en inglés y solo hace falta Python:

```bash
python tools/check_skill.py example/quote-draft   # ¿está bien escrita la habilidad?
python tools/score.py                             # ¿cómo lo ha hecho cada modelo?
```

El código de los clientes no lo puedo enseñar. Si quieres ver un agente entero mira [approval-inbox-agent](https://github.com/fernandoirun/approval-inbox-agent), que prepara respuestas de correo, o [self-hosted-automation-stack](https://github.com/fernandoirun/self-hosted-automation-stack/blob/main/README.es.md), que es la misma idea con n8n, Postgres, copias y avisos. [husk](https://github.com/fernandoirun/husk) es un agente mínimo y [husksec](https://github.com/fernandoirun/husksec) es husk con herramientas de seguridad.

## Quién hizo qué

La primera versión del asistente del centro es de Daniel: el chat, la lista cerrada de acciones con su confirmación, la memoria, los permisos y el cifrado. Yo he hecho las habilidades, las instrucciones que tiene ahora, las respuestas habladas, el registro que delata los cambios y las pruebas de ataque. El escudo contra la manipulación también es mío, pero va encima de lo que ya tenía Daniel, que ya trataba los datos de fuera como información.

La instaladora se llama Maxwell, y su aplicación la diseñó y la construyó él, con el motor que convierte bocetos en esquemas. Yo ayudé con los presupuestos de mantenimiento, la documentación y la parte comercial.

De esta guía son cosa mía lo que se cuenta, las decisiones y las pruebas del ejemplo.

## Licencia

[MIT](LICENSE).
