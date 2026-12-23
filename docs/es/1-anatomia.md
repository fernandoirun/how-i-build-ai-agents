**[Read in English](../en/1-anatomy.md)** · [Guía](../../README.es.md) · Siguiente: [Habilidades](2-habilidades.md)

# 1. Qué pasa cuando le pides algo a un agente

«Pasa a Cristina al jueves a las cinco y déjame escrito el WhatsApp para avisarla.» Una frase. Esta página la sigue desde el móvil hasta la agenda, porque casi todo lo que hace fiable a un agente ocurre alrededor del modelo, no dentro. (Los nombres de esta guía son inventados.)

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

De todas esas cajas, solo una es inteligencia artificial.

## Paso a paso

Así funciona en el asistente de [un centro de estética](https://github.com/fernandoirun/case-studies/blob/main/cases/angela-diaz-estetica.es.md), en su versión 1.7.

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

## El modelo no tiene manos

En este asistente, el modelo no tiene herramientas. No abre ficheros, no navega y no ejecuta nada. Lo único que puede hacer es rellenar un formulario pidiendo que algo ocurra.

Y ese formulario tiene una lista cerrada: 66 tipos de acción, algunos apagados por ahora. Lo que no está en la lista no hay forma de pedirlo. Dar acceso a alguien, borrar a una clienta para siempre o mandar un WhatsApp no están. **La acción más segura es la que no existe.**

Por eso las reglas no son consejos para el modelo. Son código. En este vídeo el asistente avisa de que la nueva hora choca con otra cita, la persona confirma sin leerlo y el programa, aun así, dice que no:

https://github.com/user-attachments/assets/f01917fb-0e3e-4444-af3e-d50a760acdcf

## Cuándo puede ir solo

Preguntar por todo es seguro, y cansa. Quien confirma cuarenta tarjetas al día deja de leerlas.

Por eso 9 de los 66 tipos pueden hacerse sin preguntar, si la persona lo activa. Son cosas pequeñas que se pueden deshacer, como crear una etiqueta o una cita. La app lo propone después de varios síes seguidos, y un solo «no» pone la cuenta a cero. Quien lo enciende es siempre la persona.

Mover o anular citas, cambiar los datos de una clienta y todo lo que toque dinero o salud se confirma siempre. Y si el modelo tiene delante una foto o un apunte escrito por otra persona, hay que confirmarlo todo, hasta lo que ya era automático. El porqué está en [Seguridad](3-seguridad.md).

## Otra clase de agente: el que prepara documentos

Un asistente conversa. Otros agentes reciben un encargo y vuelven con el trabajo hecho. En [Maxwell](https://github.com/fernandoirun/case-studies/blob/main/cases/maxwell.es.md), la oficina técnica de una instaladora eléctrica, entra el boceto de un cuadro eléctrico y sale el esquema en limpio. Ese motor lo diseñó y lo construyó mi socio, Daniel Alarcón, y es un buen ejemplo de cómo repartir el trabajo:

| Tarea | Quién |
|---|---|
| Leer un boceto con tachones y mala letra | Modelo |
| Apuntar lo que ha visto, como datos ordenados | Modelo |
| Comprobar esos datos contra las reglas eléctricas | Programa |
| Dibujar el plano (PDF y DXF) | Programa |
| Comprobar que cada calibre y cada rótulo de los datos está en el dibujo | Programa |
| Decidir en las lecturas dudosas, y aprobar | Persona |

https://github.com/user-attachments/assets/2b013f45-2bd3-4f8e-8273-c377749ee9ec

El modelo nunca dibuja. Lee, que se le da bien. El programa dibuja, porque eso tiene que salir igual todas las veces.

La última fila es la que más importa. La comprobación de la quinta demuestra que el dibujo coincide con los datos. No demuestra que el boceto se haya leído bien: un plano puede pasarla y estar mal. Por eso las dudas se enseñan una a una y por clases: esto hay que decidirlo, esto se lee pero es raro, esto no lo entiendo, esto es solo un aviso.

## Las cuentas, para el programa

Un modelo de lenguaje escribe un total equivocado con la misma seguridad que uno correcto. Así que en los presupuestos de Maxwell las cuentas las hace el código, con decimales exactos, y ante la duda se para en vez de adivinar:

- «12.500» puede ser doce mil quinientos o doce y medio. Se rechaza, no se adivina.
- Una partida con cantidad y sin precio se queda «a valorar», y el total sale marcado como incompleto.
- Si un total escrito no cuadra con cantidad por precio, avisa. No lo corrige por lo bajo.

https://github.com/user-attachments/assets/ecabf5b5-8522-4aec-b173-584c0bf7bd7e

<sub>En los dos vídeos de Maxwell, las pantallas y los documentos son los de la aplicación real, con datos inventados. La parte de la IA estaba preparada de antes: enseñan cómo se trabaja, no cuánto tarda ni cuánto acierta.</sub>

## A veces la respuesta no es la IA

El resumen del día del centro (por ejemplo, «17 citas, un cumpleaños, una clienta que suele llegar tarde») no usa ningún modelo. Sale de contar los datos. Por eso es instantáneo, no cuesta nada y no puede inventarse cosas.

Anthropic, la empresa que hace Claude, da [el mismo consejo](https://www.anthropic.com/engineering/building-effective-agents): empezar por lo más sencillo que funcione y añadir un agente solo cuando mejore el resultado.

## Y cuando falla

Fallará: el modelo tarda demasiado, el servicio se cae o la respuesta no tiene sentido. Tres decisiones, tomadas antes del primer día:

- **Lo dice**, con palabras normales.
- **La app sigue funcionando a mano.** El asistente es un atajo, nunca la única puerta.
- **Se puede parar.** Nuestro equipo puede pausar la IA sin parar nada más. También hay un tope diario de llamadas, para que un bucle no acabe en una factura.

---

Siguiente: [2. Habilidades, o cómo enseñarle un oficio](2-habilidades.md)
