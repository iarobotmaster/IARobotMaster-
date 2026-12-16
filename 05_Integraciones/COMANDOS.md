# Protocolo de comandos v1.1
Fecha: 2026-12-16. Implementación inicial solicitada por el usuario; revisable.
Son convenciones de lenguaje para agentes, no comandos nativos ni ejecutables. Usar al inicio del mensaje; admitir lenguaje natural equivalente y argumentos entre comillas. Funcionan si el agente conoce este protocolo y tiene acceso al repositorio.

## Comandos
| Comando | Entrada | Acción y destino |
|---|---|---|
| /ayuda | opcional: comando | Mostrar sintaxis, ejemplos y permisos necesarios. Solo lectura. |
| /fijar | contenido, tema o «última respuesta» | Registrar conocimiento seleccionado en 00_Gestion/CONOCIMIENTO.md o documento temático; asignar KNOW-NNN. |
| /consultar | ID, tema o pregunta | Buscar en el índice README y documentos pertinentes; devolver información, rutas, IDs y versión consultada. Solo lectura. |
| /decision | decisión y motivo | Registrar decisión explícitamente aprobada en 00_Gestion/DECISIONES.md (DEC-NNN); indicar efectos y alternativas si constan. |
| /regla | norma explícita | Registrar RULE-NNN en 00_Gestion/REGLAS.md; actualizar AGENTS.md si procede, sin contradecir reglas superiores. |
| /idea | propuesta | Registrar IDEA-NNN en 00_Gestion/IDEAS.md como pendiente, nunca como requisito aprobado. |
| /tarea | descripción, opcional: prioridad y fecha | Registrar TASK-NNN en 00_Gestion/PENDIENTES.md; con ID y estado explícito, actualizar tarea existente. |
| /aprendizaje | hallazgo, error o solución | Registrar LEARN-NNN en 00_Gestion/LECCIONES_APRENDIDAS.md, con evidencia y aplicabilidad. |
| /estado | opcional: área | Leer estado, pendientes y decisiones; indicar último avance, bloqueos y próximos pasos. Solo lectura. |
| /progreso | ID de práctica, estado, evidencia | Actualizar PROGRESO.json, COMPETENCIAS.json e HISTORIAL.jsonl según corresponda en 01_Formacion/Seguimiento/, aplicando METODOLOGIA.md y sus condiciones de privacidad; sin inventar horas ni marcar completada sin evidencia. No sincroniza el Excel automáticamente. |
| /sincronizar | opcional: área o alcance | Consolidar novedades relevantes del chat visible, contrastar con GitHub, actualizar registros no conflictivos y mostrar cambios; decisiones nuevas sin aprobación quedan como propuestas. |
| /traspaso | opcional: objetivo y destino | Preparar resumen reutilizable con objetivo, avances, IDs, archivos, bloqueos y siguiente paso; solo guardar si se solicita. |
| /auditar | opcional: área | Detectar duplicados, contradicciones, enlaces rotos, estados obsoletos y lagunas. Solo lectura; proponer correcciones. |
| /exportar | ID, tema o documento | Entregar Markdown listo para descargar o copiar; no publicar salvo petición explícita. |
| /corregir | ID y cambio | Corregir registro conservando ID y anotando revisión; cambios sustanciales de decisiones/reglas requieren aprobación explícita. |

| /continuar | opcional: área o práctica | Recuperar último hito, bloqueos y siguiente paso; retomar la sesión conforme al roadmap. |
| /evaluar | opcional: competencia o práctica | Proponer y realizar evaluación, comprobar respuestas o evidencias y registrar resultado solo cuando exista y sea seguro guardarlo. |
| /dashboard | opcional: área | Calcular y mostrar indicadores derivados de los registros reales, con cobertura y fecha; solo lectura. |
| /sesion | opcional: tiempo disponible y objetivo | Preparar sesión con objetivo, teoría necesaria, práctica, criterios de aceptación y cierre; no inventar tiempo disponible. |
| /repasar | opcional: tema | Identificar lagunas y preparar ejercicios de refuerzo según evidencias; no asumir dominio. |
| /historial | opcional: ID, área o periodo | Consultar eventos cronológicos y cambios del registro; solo lectura. |

## Seguimiento automático
Los seis comandos formativos adicionales y /progreso son opcionales. Aplicar siempre 01_Formacion/METODOLOGIA.md durante las sesiones, aunque no se use ningún comando. El registro individual requiere repositorio privado. Los archivos de seguimiento son la fuente consolidada; no mantener estados contradictorios en el índice de prácticas.

## Procedimiento común
1. Identificar comando, alcance y contenido señalado. No asumir acceso a chats no visibles; pedir solo información imprescindible que no pueda recuperarse.
2. Leer AGENTS.md, contexto, reglas, decisiones y archivo destino en la versión más reciente de main. Verificar visibilidad y permisos. Si el repositorio es público, no publicar información personal, secreta o material estratégico no autorizado para exposición pública; ofrecer borrador local.
3. Buscar coincidencias antes de crear registros. Reutilizar ID si ya existe; para uno nuevo usar siguiente número libre del prefijo, comprobando registros relevantes. No cambiar IDs ni reutilizar los retirados.
4. Formato mínimo: ID, título, fecha ISO, estado, contenido, origen verificable (chat/archivo/enlace, si disponible), relaciones. Añadir justificación o evidencia cuando corresponda. Estados: borrador, propuesta, aprobado, vigente, sustituido; tareas: pendiente, en curso, bloqueada, completada. Conocimiento sin verificar debe etiquetarse como tal.
5. Los comandos de escritura autorizan cambios coherentes con su alcance; no autorizan borrados, publicación de secretos, cambios de visibilidad ni sustitución silenciosa de decisiones. Si hay contradicción material, explicar y solicitar resolución antes de esa modificación. Mantener historial.
6. Escribir mediante herramienta autorizada, usando SHA actual o actualización no forzada; si hay conflicto, releer y reconciliar. Verificar lectura posterior o commit y ruta. No afirmar éxito sin evidencia.
7. Responder con resultado, IDs, archivos/enlaces, commit si existe y pendientes. Si no hay acceso, entregar propuesta sin afirmar que se guardó.

## Ejemplos
- /fijar última explicación sobre matrices de rotación
- /consultar KNOW-001
- /decision Usar música sin voz en los shorts; motivo: consistencia audiovisual
- /idea Crear simulador interactivo de una pierna
- /tarea Preparar práctica P02 prioridad alta
- /progreso P01.01 en curso; evidencia: ejercicio de vectores realizado
- /sincronizar formación
- /traspaso continuar P01.01 en Codex
- /auditar redes sociales
- /continuar
- /evaluar cinemática directa
- /dashboard
- /sesion 45 minutos
- /repasar vectores
- /historial P16.01
- /corregir KNOW-001: rectificar la convención de ejes

## Uso desde ChatGPT y Codex
En Codex, AGENTS.md remite a este protocolo. En ChatGPT, añadir a las instrucciones del proyecto el texto de 05_Integraciones/INSTRUCCIONES_CHATGPT.md para indicar dónde consultar el protocolo. La conexión y disponibilidad de herramientas pueden variar por sesión. No existe garantía de consulta automática ni sincronización en segundo plano.
