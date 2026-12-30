**[Read in English](../en/1-anatomy.md)** · [Guía](../../README.es.md) · Siguiente: [Habilidades](2-habilidades.md)

# 1. Cómo funciona una petición

«Pasa a Cristina al jueves a las cinco y déjame escrito el WhatsApp para avisarla». Eso se lo puedes mandar desde el móvil al asistente que hacemos Daniel Alarcón y yo para [un centro de estética](https://github.com/fernandoirun/case-studies/blob/main/cases/angela-diaz-estetica.es.md), y aquí cuento qué pasa hasta que la cita cambia en la agenda, en la versión 1.7. Los nombres de las clientas son inventados.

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

El programa saca de la sesión abierta quién lo está pidiendo, así que da igual que escribas «soy la dueña». Con eso prepara lo que va a leer el modelo, que son sus instrucciones, los últimos mensajes, los datos que esa persona puede ver y las [habilidades](2-habilidades.md) que vienen al caso. También le puedes mandar una foto o hablarle, y la voz se pasa a texto en el propio servidor de la app.

El modelo contesta rellenando un formulario con una respuesta y las acciones que quiere hacer, que aquí es solo mover la cita. El programa mira que esté en la lista, que los datos sean correctos y que esa persona tenga permiso, y con lo que ha comprobado escribe una tarjeta con el cambio (el modelo como mucho añade un motivo corto). Le das a sí, comprueba que el jueves a las cinco está libre, mueve la cita, apunta quién lo hizo y guarda lo que hace falta para deshacerlo.

En este otro vídeo el hueco ya está ocupado. El asistente lo avisa, la persona confirma sin leerlo y el programa no la mueve:

https://github.com/user-attachments/assets/f01917fb-0e3e-4444-af3e-d50a760acdcf

## La lista de acciones

El modelo no tiene herramientas, solo ese formulario, y dentro hay una lista cerrada con 66 tipos de acción, algunos apagados por ahora. Mandar un WhatsApp no está, por eso el de Cristina se queda escrito. Tampoco puede borrar a una clienta para siempre ni dar acceso a alguien, por mucho que lo engañen, porque no tiene dónde pedirlo.

Una acción nueva lleva campos que hay que añadir en dos sitios, y uno es la lista de lo que la IA puede mandar. Ese se nos olvidó dos veces en la misma semana y las pruebas no lo veían, porque usan una IA de mentira. Metimos una que repasa todos los campos, y a los pocos días hizo falta otro commit por lo mismo.

## Lo que hace sin preguntar

Crear una cita o una etiqueta se deshace fácil, y si lo tienes que confirmar todo acabas con cuarenta tarjetas al día y ya no lees ninguna. Por eso hay 9 tipos de los 66 que la persona puede dejar en automático. La app se lo propone cuando lleva varios síes seguidos, y con un solo «no» empieza a contar otra vez.

Lo que se confirma siempre es mover o anular citas, cambiar los datos de una clienta y lo que toque dinero o salud. Con una foto o un apunte de otra persona delante se confirma todo, por lo que cuento en [Seguridad](3-seguridad.md).

## Maxwell

En [Maxwell](https://github.com/fernandoirun/case-studies/blob/main/cases/maxwell.es.md), la oficina técnica de una instaladora eléctrica, entra el boceto de un cuadro eléctrico hecho a mano y sale el esquema en limpio, en PDF y DXF. Ese motor lo diseñó y lo construyó Daniel.

El modelo solo lee el boceto, con sus tachones y su mala letra, y apunta lo que ha visto como datos. Lo demás es cosa del programa, que comprueba los datos contra las reglas eléctricas, dibuja el plano (tiene que salir igual todas las veces) y repasa que estén todos los calibres y todos los rótulos.

https://github.com/user-attachments/assets/2b013f45-2bd3-4f8e-8273-c377749ee9ec

El problema es que ese repaso compara el dibujo con los datos, y si el boceto se leyó mal no se entera. Las lecturas dudosas las tiene que mirar una persona, una a una.

Las cuentas de los presupuestos las hace el código, con decimales exactos, y un «12.500» lo rechaza porque puede ser doce mil quinientos o doce y medio.

https://github.com/user-attachments/assets/ecabf5b5-8522-4aec-b173-584c0bf7bd7e

La aplicación de estos dos vídeos es la real, con datos inventados, pero la parte de la IA estaba preparada de antes y no sirven para saber cuánto tarda ni cuánto acierta.

## Sin IA

El resumen del día del centro («17 citas, un cumpleaños, una clienta que suele llegar tarde») lo saca el programa contando. Y si el modelo se cae, el asistente lo dice y se sigue trabajando a mano en la app.

Siguiente: [2. Habilidades](2-habilidades.md)
