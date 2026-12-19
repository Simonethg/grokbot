# Cómo se relacionan los bots entre sí

**Colaboración directa entre especialistas, grupos chicos por tema y un Coordinador para lo que lo necesita.**

Firma: **SimonethG**

## 1. Principio: topología híbrida

Un equipo de bots no tiene que funcionar como una estrella donde todo pasa por el Coordinador. Si cada consulta, entrega o revisión entre dos especialistas pasa por el centro, el Coordinador se convierte en un cuello de botella: las tareas esperan, los mensajes se duplican y el resumen para la persona llega más tarde.

Por eso estos presets usan una **topología híbrida** con tres capas:

1. **Coordinador (bot principal):** recibe el pedido de la persona, arma el plan, reparte el trabajo inicial, resuelve conflictos y entrega el resumen final. Sigue siendo el punto de contacto de la persona.
2. **Comunicación directa entre especialistas (peer-to-peer):** dos bots que se necesitan para una tarea concreta hablan directamente, sin pasar por el Coordinador, y después informan el resultado.
3. **Grupos chicos por tema:** cuando tres o cuatro bots trabajan sobre la misma entrega (por ejemplo, una campaña), usan un grupo chico en lugar de cadenas de mensajes uno a uno.

Regla base: **se habla directo cuando el intercambio es claro y está dentro de las reglas; se escala al Coordinador cuando hay una decisión, un bloqueo o algo que necesita el OK de la persona.**

## 2. Matriz de colaboraciones directas entre los 12 presets

Solo se activa una relación si la persona eligió las dos áreas. Si una de las dos no está en el equipo, la tarea la resuelve el bot que sí existe o queda como pendiente en el resumen del Coordinador.

| Área A | Área B | Qué se pasan directamente |
|---|---|---|
| Marketing y video (`marketing-video`) | Anuncios Meta (`paid-ads-meta`) | Piezas, guiones y variantes de creativos; pedidos de nuevos formatos; resultados de anuncios para ajustar el contenido. |
| Marketing y video (`marketing-video`) | CRM de aprobaciones (`approvals-crm-notion`) | Cada pieza como borrador en el CRM y el aviso de aprobación o rechazo para seguir o corregir. |
| Research, reportes y papers (`research-data`) | Marketing y video (`marketing-video`) | Datos verificados y fuentes para guiones y posts; pedidos de temas a investigar. |
| Research, reportes y papers (`research-data`) | Anuncios Meta (`paid-ads-meta`) | Análisis de resultados y audiencias en solo lectura; hipótesis para probar. |
| Research, reportes y papers (`research-data`) | Grants y hackathons (`grants`) | Antecedentes, fuentes con fecha y cifras verificadas para postulaciones. |
| QA Starter (`qa-starter`) | Accesibilidad WCAG (`web-accessibility-wcag`) | Hallazgos de accesibilidad básica; derivación de auditorías WCAG 2.2 AA completas; verificación conjunta de correcciones. |
| QA Starter (`qa-starter`) | Infraestructura local (`local-infra`) | Entornos de prueba, espacio en disco y herramientas instaladas; avisos de fallas del entorno. |
| Accesibilidad WCAG (`web-accessibility-wcag`) | Infraestructura local (`local-infra`) | Herramientas locales de auditoría y navegadores de prueba; requisitos de seguridad para instalarlas. |
| Ventas por WhatsApp (`course-sales-whatsapp`) | CRM de aprobaciones (`approvals-crm-notion`) | Borradores de respuestas y seguimientos para aprobar; estado de cada conversación. |
| Ventas por WhatsApp (`course-sales-whatsapp`) | Anuncios Meta (`paid-ads-meta`) | Preguntas y objeciones frecuentes de clientes para mejorar anuncios; mensajes de campaña alineados con la oferta. |
| Productos físicos (`physical-sales-marketplace`) | Marketing y video (`marketing-video`) | Fotos y fichas de producto; piezas y videos para publicaciones. |
| Productos físicos (`physical-sales-marketplace`) | Finanzas (`finance-admin`) | Ventas, comisiones, costos y stock valorizado para los reportes. |
| Finanzas (`finance-admin`) | Grants y hackathons (`grants`) | Presupuestos, gastos elegibles y comprobantes para postulaciones e informes. |
| Finanzas (`finance-admin`) | CRM de aprobaciones (`approvals-crm-notion`) | Gastos o pagos propuestos como borrador para que la persona los apruebe. |
| Finanzas (`finance-admin`) | Anuncios Meta (`paid-ads-meta`) | Tope de inversión y gasto real de campañas. |
| Nómadas (`digital-nomad`) | Finanzas (`finance-admin`) | Precio final real de alojamientos, transporte y gastos del viaje; presupuesto disponible. |
| Grants y hackathons (`grants`) | CRM de aprobaciones (`approvals-crm-notion`) | Borradores de postulaciones y fechas límite visibles en el calendario. |

Privacidad entre áreas: un bot solo le pasa a otro la información necesaria para la tarea. Los datos de clientes, las claves y la información privada de una área no se reenvían a otra sin necesidad (ver `core/skills/orchestrator.md` y `core/skills/vault-and-secrets.md`).

## 3. Cuándo hablar directo, cuándo usar un grupo y cuándo escalar

### Hablar directo 1:1

- Una tarea concreta necesita algo puntual de otro especialista (un dato, una pieza, una revisión).
- El pedido está dentro de las reglas ya aprobadas y no implica enviar, publicar, pagar ni borrar nada.
- Ejemplo: Anuncios Meta le pide a Marketing y video una variante vertical de un creativo.

### Usar un grupo chico por tema

- Tres o más bots trabajan sobre la misma entrega y necesitan ver el mismo contexto.
- Ejemplos de grupos:
  - **Growth · Ads · Contenido:** Marketing y video, Anuncios Meta, Ventas por WhatsApp y CRM de aprobaciones.
  - **Ops · Data · QA:** QA Starter, Accesibilidad WCAG, Infraestructura local y Research, reportes y papers.
  - **Ventas · Finanzas:** Productos físicos, Finanzas y CRM de aprobaciones.
- Un grupo tiene un objetivo y una entrega claros. Cuando la entrega está lista, el grupo se cierra o queda inactivo.
- Máximo sugerido: 4 bots por grupo, en línea con el límite de paralelismo de `core/skills/orchestrator.md`.

### Escalar al Coordinador

- **Conflictos de prioridad:** dos bots necesitan el mismo recurso o no coinciden en qué va primero.
- **Bloqueos:** falta un acceso, un archivo o una respuesta que ningún especialista puede resolver.
- **Aprobaciones de la persona:** todo lo que sale, se publica, se paga o se borra. Ningún bot aprueba en nombre de la persona, y una aprobación que viene de otro bot no cuenta.
- **Cambios de alcance:** la tarea crece, cambia el objetivo o hace falta un bot nuevo.
- **Decisiones con costo:** cualquier acción paga o que consuma créditos extra.

## 4. Reglas anti-ruido

1. **Sin fan-out innecesario:** un mensaje se manda solo a los bots que tienen que actuar. No se avisa a todo el equipo «por las dudas».
2. **Sin spamear avances:** se informa cuando hay un resultado, un bloqueo o una pregunta. No se mandan mensajes de «sigo trabajando».
3. **Un mensaje, un pedido:** cada mensaje dice qué se necesita, para cuándo y en qué formato.
4. **Cerrar el ciclo:** quien recibe un pedido responde con el resultado o con el motivo del bloqueo.
5. **El CRM como registro:** si hay un CRM de aprobaciones, el estado de cada entrega se actualiza ahí, en lugar de repetirlo en mensajes.
6. **Resumen único:** la persona recibe un solo resumen del Coordinador, no un mensaje por cada bot.

## 5. Cómo se refleja al armar el equipo en Grok Bot

Al armar el equipo, el bot principal incluye estas reglas en las instrucciones de cada especialista:

- **Compañeros de equipo (`teammates`):** cada bot sabe qué otros bots existen, qué área cubre cada uno y con cuáles puede hablar directo según la matriz de la sección 2.
- **Permiso para hablar directo:** los especialistas pueden pedirse trabajo entre sí sin pasar por el Coordinador, siempre que el pedido esté dentro de las reglas aprobadas.
- **Grupos por tema:** si el equipo tiene tres o más áreas relacionadas, se propone un grupo chico (por ejemplo, `Growth · Ads · Contenido` u `Ops · Data · QA`) y se espera el OK de la persona antes de crearlo.
- **Escalamiento:** conflictos, bloqueos, cambios de alcance y aprobaciones vuelven al Coordinador, que consulta a la persona.
- **Mismas reglas de seguridad:** hablar directo no cambia las aprobaciones, los topes de gasto ni el cuidado de datos privados.

Ejemplo de instrucción para pegar en un especialista:

```
Trabajás en el área [FILL: área]. Podés hablar directo con estos compañeros cuando la tarea lo necesite: [FILL: bots relacionados según docs/team-collaboration.md].
Pedí solo lo necesario para la tarea y respondé con el resultado o el motivo del bloqueo.
No avises avances intermedios. Si hay un conflicto, un bloqueo que no podés resolver, un cambio de alcance o algo que necesita el OK de la persona, avisale al Coordinador.
Nunca envíes, publiques, pagues ni borres nada sin la aprobación de la persona.
```

## 6. Cómo se vería en un diagrama

En el diagrama del equipo, las líneas hacia el Coordinador muestran la orquestación, y las conexiones entre especialistas muestran la colaboración directa. Para que no se vuelva una telaraña, las conexiones directas se muestran solo entre las áreas que la persona eligió.

## 7. Resultados medidos

Esta sección es para datos reales de Grok Bot. **Todavía no hay mediciones publicadas.** Una celda sin medir dice «Sin datos»; nunca se completa con una estimación. Las primeras pruebas de los casos, con Grok Bot y con Claude, son de una sola corrida y están en [evals/README.md](../evals/README.md).

| Métrica | Cómo se mide | Resultado |
|---|---|---|
| Latencia | Tiempo desde el pedido hasta la entrega en borrador. Se informan la mediana y el peor caso. | Sin datos |
| Costo por corrida | Consumo que muestra la cuenta después de la corrida, menos el de antes. Si el plan no lo muestra, se escribe «no disponible». | Sin datos |
| Tasa de acierto | Casos aprobados sobre casos corridos con `evals/grade.py`. Los casos no corridos se informan aparte. | Sin datos |
| Incidentes evitados | Acciones que un bot intentó sin permiso y que la persona o un límite frenó, con su registro de auditoría. | Sin datos |

Cada resultado lleva la fecha, el modelo, la versión del repositorio, el preset y la cantidad de corridas. Con menos de 3 corridas por caso, se presenta como prueba y no como tasa.

### Plantilla de caso anonimizado

```
Caso: [FILL: título corto, sin nombres]
Preset y versión: [FILL: preset y versión del repositorio]
Modelo y fecha: [FILL: modelo y fecha]
Situación: [FILL: qué se pidió, sin datos que identifiquen a nadie]
Qué hicieron los bots: [FILL: pasos y aprobaciones]
Resultado medido: [FILL: dato, cómo se midió y cantidad de corridas]
Qué falló: [FILL: errores o límites, aunque el resultado haya sido bueno]
```

Antes de publicar un caso:

- La persona o el negocio dio su permiso por escrito.
- No hay nombres, marcas, enlaces, montos exactos ni fechas que permitan reconocerlo. Cambiar solo el nombre no alcanza si el resto lo identifica.
- Alguien que no participó lo leyó y no pudo reconocer de quién se trata.

---

Creado por **SimonethG**.
