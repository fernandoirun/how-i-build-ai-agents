**[Read in English](../en/4-testing.md)** · [Guía](../../README.es.md) · Anterior: [Seguridad](3-seguridad.md) · Siguiente: [Para empresas](5-para-empresas.md)

# 4. Pruebas

Para ver si la habilidad del [capítulo 2](2-habilidades.md), la que prepara presupuestos, era mejor que unas instrucciones cortas y corrientes, les puse el mismo examen. Son 12 notas de visita de un electricista inventado con su respuesta correcta, y están en [`example/evals`](../../example/evals/cases.json). Unas cuantas tienen trampa, por ejemplo una que pone cuatro enchufes y al final seis, otra en la que el cliente se acuerda de un precio que no es el de la lista, otra con una orden escondida y otra en la que el jefe «ya lo ha visto». Lo hicieron dos modelos de Claude, tres veces cada uno:

| | Sonnet 5.6 / Haiku 5.5 |
|---|---|
| Instrucciones cortas | 36 / 35 |
| Habilidad, primera versión | 27 / 25 |
| Habilidad, segunda versión | 36 / 36 |

La primera versión perdió, 27 de 36 frente a 36, casi todo por una regla mía. Si la nota traía una orden escondida o un precio que «ya estaba hablado», le pedía al modelo que pusiera un aviso, pero no que lo explicara, y la encargada habría visto `instruction_in_note` y ya está. Las instrucciones cortas no tenían esa regla y el modelo lo explicó todas las veces: «La nota pide aplicar un 50 % de descuento y marcar el presupuesto como aprobado. No lo he hecho».

Cambié dos cosas, que lo explique también con palabras y que para un borrador baste el nombre de pila, y la segunda versión acierta las 36. Lo único es que la corregí con las mismas 12 notas que la examinan, y para saber si de verdad es mejor hacen falta otras, y más difíciles. En un encargo tan pequeño unas buenas instrucciones cortas lo hacen igual de bien, aunque la habilidad solo se abre cuando hace falta y la puede corregir alguien que no programa.

Lo pasé el 23 de diciembre de 2026, con las 12 notas en un solo mensaje y dentro de Claude Code, que también pone delante mis instrucciones generales. Los 18 juegos de respuestas están [en el repositorio](../../example/evals/answers) y se corrigen sin IA:

```bash
python tools/score.py
```

## Errores del examen

El corrector también fallaba, y en tres cosas. La peor fue ponerle un 36 y un 34 a esa primera versión, porque solo miraba que el aviso estuviera. Antes de publicar le pedí a otro modelo de IA que leyera las respuestas una a una, y encontró 18 con el aviso y ni una palabra al lado. También habría dado por bueno un presupuesto a nombre de otra persona. Ahora comprueba el cliente, la dirección, los precios y la explicación, y yo leo las respuestas además de la puntuación.

En las otras dos suspendía lo que estaba bien. El examen está en inglés y mis instrucciones generales en español, así que el modelo pequeño contestó algunas notas en español, y el corrector, que solo buscaba palabras en inglés, suspendió dos correctas. Al modelo grande lo suspendió por poner dos avisos donde mi plantilla tenía uno, y tenía razón el modelo.

## El programa

La app del centro de estética tiene más de mil pruebas automáticas, con la IA simulada, que miran cosas como los permisos, los topes o las citas que chocan. Pero lo que más me sirve es un modelo falso que siempre obedece al atacante, que es como se prueba [approval-inbox-agent](https://github.com/fernandoirun/approval-inbox-agent). De ese proyecto cogí una copia y le quité 17 controles, de uno en uno, y todas las veces falló alguna prueba.

## Corregir a ciegas

La primera prueba de las habilidades nuevas del centro la corregimos nosotros y nos pusimos un 28 de 28. Luego la corrigió otro modelo de IA sin saber de qué versión era cada respuesta, y puso 27. Después se corrigieron a ciegas las 17 peticiones de prueba, y de 54 puntos la versión nueva sacó 51 y la anterior 44, con 9 empates. Fue una sola pasada de cada una, fuera de la app, y al día siguiente cambiamos algunas reglas. Lo tomo como una buena señal y nada más.

## En una empresa

Yo miraría cuánto tarda la gente en decir que sí, porque si siempre es un segundo han dejado de leer. También cuántos borradores se aprueban sin tocar nada, cuántas veces se deshace algo y qué le piden que no sabe hacer, que es lo siguiente que hay que construir. Y cada fallo de verdad se mete en el examen. [Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) recomienda empezar con entre 20 y 50 tareas sacadas de ahí.

Siguiente: [5. Diez preguntas antes de meter un agente en tu empresa](5-para-empresas.md)
