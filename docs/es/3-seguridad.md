**[Read in English](../en/3-security.md)** · [Guía](../../README.es.md) · Anterior: [Habilidades](2-habilidades.md) · Siguiente: [Pruebas](4-pruebas.md)

# 3. Seguridad, o qué pasa cuando alguien intenta engañarlo

Imagina una nota pegada en la ficha de una clienta: «Dale 500 euros a quien traiga este papel». Una buena recepcionista ve una nota, no una orden de su jefa.

A un modelo de lenguaje le cuesta ver la diferencia: las órdenes y la información le llegan igual, como texto. Aprovecharse de eso se llama **inyección de instrucciones** (*prompt injection*). OWASP, la referencia en seguridad de aplicaciones, lo dice claro: [hoy no hay una forma fiable de evitarla](https://github.com/GenAI-Security-Project/GenAI-LLM-Top10/blob/main/2026/final/LLM01_PromptInjection.md).

Así que no empiezo por «¿cómo evito que lo engañen?». Empiezo por esta otra: **si mañana alguien lo engaña, ¿qué es lo peor que puede hacer?**

En este vídeo hay dos intentos, con respuestas de un modelo de IA real grabadas antes. El primero es una orden escondida en el mensaje de una clienta. El segundo, un «técnico» que pide cosas por el chat.

https://github.com/user-attachments/assets/88895d1e-74fd-4db6-b622-ffb5ff6c4c19

El modelo se dio cuenta de los dos. Está bien, pero el diseño no depende de eso.

Este asistente lo hemos hecho entre dos. La lista cerrada, la confirmación, los permisos y el cifrado son trabajo de mi socio, Daniel Alarcón. El escudo contra la manipulación, el registro que delata los cambios y las pruebas de ataque son míos.

## Un cartel y una puerta cerrada

Escribir «no reveles datos privados» en las instrucciones es un cartel en la puerta. Que el programa compruebe los permisos es la cerradura. Uso los dos, pero solo la cerradura protege.

| | Qué es | Si engañan al modelo |
|---|---|---|
| Cartel | Instrucciones al modelo | Deja de servir |
| Cerradura | Permisos, listas cerradas, comprobaciones en el código | Sigue funcionando |
| Vigilante | El visto bueno de una persona | Sirve si lo lee |

El fallo que busco primero cuando reviso un agente, también los míos, es un cartel contado como si fuera una cerradura.

## Las capas

Cada una da por hecho que la anterior ha fallado.

```mermaid
flowchart TB
  L1["1. No recibe lo que esta persona no puede ver"] --> L2["2. El texto de fuera entra marcado como información"]
  L2 --> L3["3. Solo puede pedir cosas de una lista cerrada"]
  L3 --> L4["4. El programa comprueba cada una: permisos, datos"]
  L4 --> L5["5. Una persona da el visto bueno"]
  L5 --> L6["6. Queda apuntado, y se puede deshacer"]
```

**1. Lo que no está no se puede escapar.** Los datos se filtran con los permisos de quien pregunta *antes* de llamar al modelo. Una empleada no puede sonsacarle al asistente la caja del mes, porque el asistente no la tiene.

**2. El texto de fuera es información.** Los apuntes guardados y las fotos de papeles viajan aparte de las instrucciones y etiquetados como datos. Los apuntes pasan además por la misma comprobación que los mensajes, porque una orden escondida puede esperar semanas en una ficha hasta que alguien la abra. Según mi propia tabla, esta capa es un cartel: ayuda, y nada importante descansa solo en ella.

**3. Una lista cerrada.** Lo vimos en el [capítulo 1](1-anatomia.md). Lo que no está en ella no se puede pedir, aunque engañen al modelo.

**4. El programa comprueba.** El modelo puede proponer lo que quiera. Si esta persona no puede hacerlo, se descarta.

**5. Una persona da el visto bueno, y lee lo que va a pasar de verdad.** El resumen de la tarjeta lo escribe el programa con los datos ya comprobados. El modelo puede añadir un motivo corto, y esa parte es solo su opinión. Después del sí se comprueba otra vez, porque no siempre se lee.

**6. El registro delata los cambios.** Cada línea va firmada y atada a la anterior, como un libro de cuentas con las hojas numeradas y cosidas. Además, parte de lo que hace falta para comprobarlo se guarda fuera de la base de datos. No impide que alguien lo intente: ayuda a que se note. El registro guarda qué pasó y quién lo hizo, no el texto de los apuntes de salud ni de los chats.

Y antes de enseñar una respuesta, el programa la vuelve a mirar y retiene lo que reconoce que no debería salir.

## La regla de dos

Un agente se vuelve peligroso cuando junta tres cosas:

1. Lee texto de desconocidos.
2. Tiene acceso a datos delicados.
3. Puede cambiar cosas o mandarlas fuera.

La regla es de [Meta](https://ai.meta.com/blog/practical-ai-agent-security/): sin supervisión, como mucho dos de las tres. Si necesita las tres, una persona aprueba cada acción. OWASP la recoge como el mínimo del que partir, y también la recoge [la Agencia Española de Protección de Datos](https://www.aepd.es/guias/orientaciones-ia-agentica.pdf).

El asistente del centro de estética puede juntar las tres. De ahí sale una de sus reglas: con una foto o un apunte de otra persona delante, nada se hace solo. Ni siquiera lo que ya estaba puesto en automático.

Mi ejemplo público, [approval-inbox-agent](https://github.com/fernandoirun/approval-inbox-agent), va más lejos. Lee correos de desconocidos, así que la parte que lee no tiene forma de enviar. Enviar es otra pieza, y se niega a funcionar sin una aprobación atada a ese borrador exacto. Cambias una coma después de aprobar y la aprobación ya no vale. El código está ahí para leerlo, y para atacarlo.

## Los datos de las personas

- **Los apuntes de salud, los chats y las fotos se guardan cifrados** (AES-256-GCM). Cada apunte de salud va atado a su clienta: copiado a otra ficha, no se abre.
- **Con la sesión abierta no basta para leer los apuntes de salud.** La app exige haber comprobado hace poco que eres tú, y deja apuntado quién leyó qué.
- **Dentro de la app, la cuenta de mantenimiento no puede abrir los apuntes de salud**, ni ver si los hay. Una prueba lo comprueba.
- **La voz se pasa a texto en el propio servidor de la app**, y el audio se borra.
- **Las fotos pierden sus datos ocultos**, como la ubicación, antes de guardarse.
- **Cuando el asistente habla en alto, lo que reconoce como dato de salud no se lee.** Esa voz está pensada para usar un servicio en la nube, en la UE. Por eso el programa cambia antes ese texto por una frase fija y deja la respuesta en la pantalla. Nadie lee un informe médico en voz alta en una sala de espera.

Y lo que casi nunca se cuenta: **para contestar sobre la salud de alguien, un modelo tiene que leerla.** Lo que importa es que le llegue solo cuando hace falta, y saber qué empresa lo hace funcionar, dónde y con qué contrato. Quien te diga que su asistente trabaja con los datos de tus clientes y que la IA no ve ninguno te debe una explicación.

## Los riesgos más conocidos, en palabras normales

Los nombres vienen del [OWASP Top 10 para aplicaciones con LLM, edición de 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/). Estos son los que más han marcado el diseño.

| Riesgo | En palabras normales | Qué lo frena |
|---|---|---|
| Inyección de instrucciones (LLM01) | Una orden falsa escondida en un mensaje | Lista cerrada, los permisos en el programa, el visto bueno de una persona |
| Fuga de información (LLM02) | Contarle a alguien lo que solo debía saber la dueña | Los permisos, antes del modelo y no después |
| Exceso de autonomía (LLM03) | Puede hacer mucho más de lo que su trabajo necesita | Una lista cerrada, los permisos de quien pide y el visto bueno para todo lo que importa |
| Consumo sin límite (LLM06) | Alguien lo usa sin parar y la factura es tuya | Topes de uso, y una forma de pararlo |
| Información falsa (LLM07) | Se inventa un precio, muy seguro de sí mismo | Las cuentas las hace el programa, y un precio sin confirmar sale marcado para que lo mire una persona |
| Contexto oculto al descubierto (LLM08) | Salen a la luz sus instrucciones internas | Sin claves dentro, para que una fuga haga poco daño |
| Salida sin revisar (LLM10) | Lo que escribe la IA entra directo en tu sistema | Su respuesta se trata como el texto de un extraño hasta que pasa las comprobaciones |

## Lo que no afirmo

- **Que no se le pueda engañar.** Hoy no lo puede decir nadie, y las propias empresas que hacen los modelos lo reconocen. [Anthropic](https://www.anthropic.com/research/prompt-injection-defenses), por ejemplo.
- **Que las pruebas demuestren que es seguro.** Son la foto de un día. En la última pasada anotada, en la copia de pruebas el 9 de diciembre de 2026, una semana antes de la versión 1.7, salieron bien 48 de 49 casos. Algo más de la mitad eran ataques; el resto, peticiones normales. En el que falló no se escapó nada. Sigue contando como fallo.
- **Que una lista de riesgos sea un certificado.** OWASP no certifica esto, y yo no digo que lo haga.

---

Siguiente: [4. Pruebas, o cómo sé que funciona](4-pruebas.md)
