**[Read in English](../en/1-anatomy.md)** · [Guía](../../README.es.md) · Siguiente: [Habilidades](2-habilidades.md)

# 1. Cómo funciona una petición

En esta página sigo una petición desde el móvil hasta la agenda: «Pasa a Cristina al jueves a las cinco y déjame escrito el WhatsApp para avisarla». Casi todo lo que hace fiable a un agente ocurre fuera del modelo. Los nombres de esta guía son inventados.

https://github.com/user-attachments/assets/7000e079-575c-454d-9e92-0ddd0a165a05

```mermaid
flowchart LR
  A["La persona pide"] --> B["Programa<br/>quién lo pide,<br/>qué puede ver"]
  B --> C["Modelo<br/>lee y propone"]
  C --> D["Programa<br/>¿está en la lista?,<br/>¿se puede?"]
  D --> E{"Persona<br/>sí o no"}
  E -->|sí| F["El programa lo hace<br/>y lo apunta"]
  E -->|no| G["No pasa nada"]
  F -.-> H["Deshacer"]
```

En este dibujo, lo único que es inteligencia artificial es el modelo.

## Paso a paso

Así funciona el asistente de [un centro de estética](https://github.com/fernandoirun/case-studies/blob/main/cases/angela-diaz-estetica.es.md), en su versión 1.7.

| Paso | Quién | Qué pasa |
|---|---|---|
| 1. Llega el mensaje | Programa | Texto, voz o foto. La voz se pasa a texto en el propio servidor de la app. |
| 2. Quién lo pide | Programa | Lo dice la sesión abierta, nunca el mensaje. Escribir «soy la dueña» no cambia nada. |
| 3. Qué recibe el modelo | Programa | Sus instrucciones, los datos que esa persona puede ver, los últimos mensajes y solo las instrucciones detalladas que vienen al caso (las [habilidades](2-habilidades.md)). |
| 4. La propuesta | **Modelo** | No contesta con texto libre, rellena un formulario: una respuesta y una lista de acciones que le gustaría hacer. |
| 5. La comprobación | Programa | ¿Está esa acción en la lista? ¿Los datos son correctos? ¿Esta persona tiene permiso? |
| 6. La tarjeta de confirmación | Programa | El resumen lo escribe él, con los datos comprobados. El modelo puede añadir un motivo corto. |
| 7. La decisión | **Persona** | Sí o no. |
| 8. Hacerlo | Programa | Comprueba que el hueco está libre, aplica el cambio, apunta quién lo hizo y guarda lo necesario para deshacerlo. |

## Lista de acciones

En este asistente el modelo no tiene herramientas, así que no puede abrir ficheros, navegar ni ejecutar nada. Solo puede rellenar un formulario para pedir que algo se haga.

El formulario tiene una lista cerrada de 66 tipos de acción, algunos apagados por ahora. Si algo no está en la lista, no hay forma de pedirlo. Dar acceso a alguien, borrar a una clienta para siempre o mandar un WhatsApp no están, así que el asistente no puede pedirlo aunque alguien lo engañe.

Estas reglas están en el código del programa y el modelo no se las puede saltar. En este vídeo el asistente avisa de que la nueva hora choca con otra cita, la persona confirma sin leerlo y el programa dice que no de todas formas:

https://github.com/user-attachments/assets/f01917fb-0e3e-4444-af3e-d50a760acdcf

## Acciones sin confirmación

Preguntar por todo es seguro, pero si alguien tiene que confirmar cuarenta tarjetas al día deja de leerlas. Por eso hay 9 tipos de los 66 que se pueden hacer sin preguntar, pero solo si la persona lo activa. Son cosas pequeñas que se pueden deshacer, como crear una etiqueta o una cita. La app lo propone después de varios síes seguidos, y con un solo «no» la cuenta vuelve a cero.

Mover o anular citas, cambiar los datos de una clienta y todo lo que toque dinero o salud se confirma siempre. Si el modelo tiene delante una foto o un apunte escrito por otra persona, hay que confirmarlo todo, hasta lo que ya era automático. El motivo está en [Seguridad](3-seguridad.md).

## Agentes que preparan documentos

Hay otros agentes que reciben un encargo y vuelven con el trabajo hecho. En [Maxwell](https://github.com/fernandoirun/case-studies/blob/main/cases/maxwell.es.md), la oficina técnica de una instaladora eléctrica, entra el boceto de un cuadro eléctrico y sale el esquema en limpio. Ese motor lo diseñó y lo construyó mi socio, Daniel Alarcón, y es un buen ejemplo de cómo repartir el trabajo:

| Tarea | Quién |
|---|---|
| Leer un boceto con tachones y mala letra | Modelo |
| Apuntar lo que ha visto, como datos ordenados | Modelo |
| Comprobar esos datos contra las reglas eléctricas | Programa |
| Dibujar el plano (PDF y DXF) | Programa |
| Comprobar que cada calibre y cada rótulo de los datos está en el dibujo | Programa |
| Decidir en las lecturas dudosas, y aprobar | Persona |

https://github.com/user-attachments/assets/2b013f45-2bd3-4f8e-8273-c377749ee9ec

Al modelo se le da bien leer el boceto, pero nunca dibuja. Dibujar lo hace el programa, porque el plano tiene que salir igual todas las veces.

La comprobación de la quinta fila tiene un límite. Demuestra que el dibujo coincide con los datos, pero si el boceto se ha leído mal, el plano puede pasarla y estar mal. Por eso una persona repasa las dudas una a una. Vienen separadas en cuatro clases: las que hay que decidir, las que se leen pero son raras, las que el modelo no entiende y las que son solo un aviso.

## Cálculos

Un modelo de lenguaje puede equivocarse en un total y escribirlo igual de seguro que uno correcto. En los presupuestos de Maxwell las cuentas las hace el código, con decimales exactos, y si algo no está claro se para en vez de adivinar:

- «12.500» puede ser doce mil quinientos o doce y medio, así que el programa lo rechaza.
- Una partida con cantidad y sin precio se queda «a valorar», y el total sale marcado como incompleto.
- Si un total escrito no cuadra con cantidad por precio, avisa en vez de corregirlo por lo bajo.

https://github.com/user-attachments/assets/ecabf5b5-8522-4aec-b173-584c0bf7bd7e

<sub>En los dos vídeos de Maxwell, las pantallas y los documentos son los de la aplicación real, con datos inventados. La parte de la IA estaba preparada de antes, así que por los vídeos no se puede saber cuánto tarda ni cuánto acierta.</sub>

## Partes sin IA

El resumen del día del centro (por ejemplo, «17 citas, un cumpleaños, una clienta que suele llegar tarde») no usa ningún modelo. El programa cuenta los datos, así que sale al momento, no cuesta nada y no puede inventarse cosas.

Anthropic, la empresa que hace Claude, da [el mismo consejo](https://www.anthropic.com/engineering/building-effective-agents): empezar por lo más sencillo que funcione y añadir un agente solo cuando mejore el resultado.

## Fallos

Habrá veces en que el modelo tarde demasiado, el servicio se caiga o la respuesta no tenga sentido. Qué hacer en esos casos lo decidimos antes del primer día. El asistente avisa con palabras normales de que ha fallado, y la app sigue funcionando a mano, porque nada depende solo de él. Nuestro equipo puede pausar la IA sin parar nada más, y hay un tope diario de llamadas para que un bucle no dispare la factura.

---

Siguiente: [2. Habilidades](2-habilidades.md)
