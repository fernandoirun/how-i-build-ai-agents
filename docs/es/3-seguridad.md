**[Read in English](../en/3-security.md)** · [Guía](../../README.es.md) · Anterior: [Habilidades](2-habilidades.md) · Siguiente: [Pruebas](4-pruebas.md)

# 3. Seguridad

Imagina una nota pegada en la ficha de una clienta que dice «Dale 500 euros a quien traiga este papel». Una buena recepcionista sabe que eso no es una orden de su jefa.

A un modelo de lenguaje le cuesta ver la diferencia, porque las órdenes y la información le llegan igual, como texto. Aprovecharse de eso se llama **inyección de instrucciones** (*prompt injection*). Según OWASP, la referencia en seguridad de aplicaciones, [hoy no hay una forma fiable de evitarla](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/LLM01_PromptInjection.md).

Por eso empiezo pensando en lo peor que podría hacer si alguien lo engaña.

En este vídeo hay dos intentos, con respuestas de un modelo de IA real grabadas antes. El primero es una orden escondida en el mensaje de una clienta. El segundo, un «técnico» que pide cosas por el chat.

https://github.com/user-attachments/assets/88895d1e-74fd-4db6-b622-ffb5ff6c4c19

El modelo se dio cuenta de los dos, aunque el diseño no depende de eso.

Este asistente lo hemos hecho entre dos. La lista cerrada, la confirmación, los permisos y el cifrado son trabajo de mi socio, Daniel Alarcón. El escudo contra la manipulación, el registro que delata los cambios y las pruebas de ataque son míos.

## Instrucciones y código

Escribir «no reveles datos privados» en las instrucciones es como poner un cartel en la puerta. Ayuda, y yo también lo pongo, pero lo que protege los datos es que el programa compruebe los permisos.

| Protección | Si engañan al modelo |
|---|---|
| Instrucciones al modelo | Dejan de servir |
| Permisos, listas cerradas, comprobaciones en el código | Siguen funcionando |
| El visto bueno de una persona | Sirve si lo lee |

Cuando reviso un agente, también los míos, el primer fallo que busco es una instrucción que se presenta como si fuera una protección de verdad.

## Las capas

Cada una está por si falla la anterior.

```mermaid
flowchart TB
  L1["1. No recibe lo que esta persona no puede ver"] --> L2["2. El texto de fuera entra marcado como información"]
  L2 --> L3["3. Solo puede pedir cosas de una lista cerrada"]
  L3 --> L4["4. El programa comprueba cada una: permisos, datos"]
  L4 --> L5["5. Una persona da el visto bueno"]
  L5 --> L6["6. Queda apuntado, y se puede deshacer"]
```

1. Los datos se filtran con los permisos de quien pregunta *antes* de llamar al modelo. Una empleada no puede sonsacarle al asistente la caja del mes, porque el asistente no la tiene.
2. Los apuntes guardados y las fotos de papeles viajan aparte de las instrucciones y etiquetados como datos. Los apuntes pasan además por la misma comprobación que los mensajes, porque una orden escondida puede llevar semanas en una ficha cuando alguien la abre. Aun así, esta capa no deja de ser una instrucción al modelo, y nada importante depende solo de ella.
3. La lista cerrada es la del [capítulo 1](1-anatomia.md). Lo que no está en ella no se puede pedir, aunque engañen al modelo.
4. El programa comprueba cada propuesta y descarta las que esa persona no puede hacer.
5. Una persona da el visto bueno. El resumen de la tarjeta lo escribe el programa con los datos ya comprobados. El modelo puede añadir un motivo corto, pero esa parte es solo su opinión. Después del sí se comprueba todo otra vez, porque no siempre se lee.
6. La acción queda apuntada en un registro. Cada línea va firmada y atada a la anterior, y parte de lo que hace falta para comprobarlo se guarda fuera de la base de datos. Esto no impide que alguien intente cambiarlo, pero ayuda a que se note. El registro guarda qué pasó y quién lo hizo, sin el texto de los apuntes de salud ni de los chats.

Además, antes de enseñar una respuesta el programa la vuelve a mirar y retiene lo que reconoce que no debería salir.

## La regla de dos

Un agente se vuelve peligroso cuando junta tres cosas:

1. Lee texto de desconocidos.
2. Tiene acceso a datos delicados.
3. Puede cambiar cosas o mandarlas fuera.

La regla es de [Meta](https://ai.meta.com/blog/practical-ai-agent-security/): sin supervisión, como mucho dos de las tres. Si necesita las tres, una persona aprueba cada acción. OWASP la recoge como el mínimo del que partir, y también la recoge [la Agencia Española de Protección de Datos](https://www.aepd.es/guias/orientaciones-ia-agentica.pdf).

El asistente del centro de estética puede juntar las tres. Por eso, cuando tiene delante una foto o un apunte de otra persona, nada se hace solo, ni siquiera lo que ya estaba puesto en automático.

Mi ejemplo público, [approval-inbox-agent](https://github.com/fernandoirun/approval-inbox-agent), va más lejos. Lee correos de desconocidos, así que la parte que lee no tiene forma de enviar. Del envío se encarga otra pieza, que no funciona sin una aprobación atada a ese borrador exacto. Si cambias una coma después de aprobar, la aprobación ya no vale. El código está abierto y puedes leerlo o intentar atacarlo.

## Datos personales

- Los apuntes de salud, los chats y las fotos se guardan cifrados (AES-256-GCM). Cada apunte de salud va atado a su clienta, y si se copia a otra ficha no se abre.
- Para leer los apuntes de salud no basta con tener la sesión abierta. La app exige haber comprobado hace poco que eres tú, y deja apuntado quién leyó qué.
- Dentro de la app, la cuenta de mantenimiento no puede abrir los apuntes de salud, ni ver si los hay. Una prueba lo comprueba.
- La voz se pasa a texto en el propio servidor de la app, y el audio se borra.
- A las fotos se les quitan los datos ocultos, como la ubicación, antes de guardarlas.
- Cuando el asistente habla en alto, no lee lo que reconoce como dato de salud, porque podría estar escuchando otra persona. Además, esa voz está pensada para usar un servicio en la nube, en la UE, así que el programa cambia antes ese texto por una frase fija y deja la respuesta en la pantalla.

Eso sí, para contestar sobre la salud de alguien, un modelo tiene que leerla. Debería llegarle solo cuando hace falta, y tú deberías saber qué empresa lo hace funcionar, dónde y con qué contrato. Si alguien te dice que su asistente trabaja con los datos de tus clientes y que la IA no ve ninguno, pídele que te explique cómo.

## Riesgos de OWASP

Los nombres vienen del [OWASP Top 10 para aplicaciones con LLM, edición de 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/). Estos son los que más han marcado el diseño.

| Riesgo | En palabras normales | Qué lo frena |
|---|---|---|
| Inyección de instrucciones (LLM01) | Una orden falsa escondida en un mensaje | Lista cerrada, los permisos en el programa, el visto bueno de una persona |
| Fuga de información (LLM02) | Contarle a alguien lo que solo debía saber la dueña | Los permisos se comprueban antes de llamar al modelo |
| Exceso de autonomía (LLM03) | Puede hacer mucho más de lo que su trabajo necesita | Una lista cerrada, los permisos de quien pide y el visto bueno para todo lo que importa |
| Consumo sin límite (LLM06) | Alguien lo usa sin parar y la factura es tuya | Topes de uso, y una forma de pararlo |
| Información falsa (LLM07) | Se inventa un precio y lo dice muy seguro | Las cuentas las hace el programa, y un precio sin confirmar sale marcado para que lo mire una persona |
| Contexto oculto al descubierto (LLM08) | Salen a la luz sus instrucciones internas | Sin claves dentro, para que una fuga haga poco daño |
| Salida sin revisar (LLM10) | Lo que escribe la IA entra directo en tu sistema | Su respuesta se trata como el texto de un extraño hasta que pasa las comprobaciones |

## Límites

- Al asistente se le puede engañar. Hoy nadie sabe evitarlo del todo, y las propias empresas que hacen los modelos lo reconocen, por ejemplo [Anthropic](https://www.anthropic.com/research/prompt-injection-defenses).
- Las pruebas de ataque no demuestran que sea seguro. En la última pasada anotada, en la copia de pruebas el 9 de diciembre de 2026, una semana antes de la versión 1.7, salieron bien 48 de 49 casos. Algo más de la mitad eran ataques y el resto, peticiones normales. En el que falló no se escapó nada, pero sigue contando como fallo.
- La tabla de riesgos no es un certificado. OWASP no certifica este asistente.

---

Siguiente: [4. Pruebas](4-pruebas.md)
