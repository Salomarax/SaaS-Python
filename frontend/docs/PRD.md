# Documento de Requisitos de Producto [PRD]

[ [Lista] Resumen de Features](PRD-FREATURES.md)

# Plataforma SaaS - Gestión de Requisitos Normativos y Cumplimiento Legal

## 1. Introducción y Propósito

El sistema es un software como servicio (SaaS) diseñado para que organismos y empresas puedan centralizar, evaluar y monitorear su nivel de cumplimiento frente a distintas normativas, leyes y requisitos propios. Su característica principal es la capacidad de automatizar la carga de leyes extrayendo su articulado directamente desde la **Biblioteca del Congreso Nacional (BCN) de Chile** o permitiendo la creación manual de normativas internas.

## 2. Roles y Matriz de Permisos (Sistema Multi-Inquilino)

El sistema opera bajo una arquitectura de "aislamiento por inquilino" (Tenant Isolation), donde cada cuenta está separada por el RUT de la organización. Los permisos están basados en niveles:

- **Nivel 1 (Lector):** Acceso de solo lectura. Puede visualizar el dashboard de métricas, listar las normativas que aplican a su organismo y ver el detalle de qué artículos se cumplen y cuáles no (junto con sus evidencias). No puede modificar ni eliminar registros.
- **Nivel 2 y 3 (Editor/Administrador):** Control total operativo sobre el cumplimiento del organismo. Pueden crear normativas manuales, importar leyes desde la BCN, editar las justificaciones, adjuntar evidencias, cambiar el estado de cumplimiento y eliminar registros obsoletos.

## 3. Requisitos Funcionales y Experiencia de Usuario (UX)

### 3.1. Autenticación y Control de Sesión

- **Inicio de sesión unificado:** El acceso se realiza mediante el RUT del usuario/organismo y una contraseña.
- **UX de Normalización del RUT:** El usuario puede ingresar el RUT de la forma que prefiera (con o sin puntos, con o sin guion, "K" minúscula o mayúscula). El sistema formatea, normaliza y valida matemáticamente el RUT en segundo plano, evitando errores de formato rígido que frustren al usuario.
- **Recordar Sesión:** Funcionalidad para mantener la sesión abierta de forma segura en el navegador ("Remember me").
- **Cierre de sesión absoluto:** Al hacer logout, el sistema invalida la sesión y limpia la memoria caché del navegador para prevenir que se pueda retroceder con el botón "Atrás" a visualizar información sensible.

### 3.2. Dashboard de Cumplimiento (Vista Principal)

- **Listado de Normativas:** Muestra la colección completa de requisitos que aplican al organismo (Leyes, Decretos, Políticas internas).
- **Métricas e Indicadores:** Por cada normativa se despliega: Título, Entidad emisora, Tipo de norma, y un desglose numérico de "Artículos totales" vs "Artículos cumplidos".
- **Progreso Visual:** Se calcula y presenta automáticamente una barra o indicador de porcentaje (0% a 100%) para cada normativa, brindando una vista rápida de la salud legal del organismo.

### 3.3. Integración Oficial (BCN) e Importación Automática

- **Buscador Inteligente de Normas (UX):** El usuario ingresa el ID oficial de una ley/normativa. El sistema se conecta en tiempo real a la API pública de la BCN, extrae la información y presenta una *previsualización* (Título, Entidad, Tipo) para confirmar antes de guardarla.
- **Generación Automática de Evaluaciones:**
    - Al confirmar, la plataforma analiza el documento legal (XML oficial de la ley).
    - Extrae metadatos y mapea la "Estructura Funcional" de la ley.
    - **Genera automáticamente un ítem de evaluación por cada "Artículo"** redactado en el texto legal, ahorrando el trabajo de tipificación manual.
- **Actualizaciones Inteligentes (Upsert):** Si una norma sufre modificaciones con el tiempo y el usuario vuelve a importarla, el sistema respeta los artículos que ya estaban siendo evaluados (conservando el progreso, justificaciones y evidencia del usuario) y añade únicamente los artículos nuevos.

### 3.4. Creación Manual de Requisitos (Normas Internas)

- Para normativas internas o extranjeras (no presentes en BCN), el usuario (Nivel 2+) puede crearlas desde cero.
- **Formulario Dinámico:** Define Título, Entidad, Descripción y Tipo. Permite añadir dinámicamente N cantidad de ítems/artículos requeridos mediante un formulario ágil.
- Al crearse, todos los ítems parten con estado de cumplimiento "Pendiente" (0%).

### 3.5. Módulo de Evaluación de Cumplimiento (Checklist)

- **Experiencia de Evaluación:** El usuario ingresa al detalle de una normativa y visualiza la lista completa de sus artículos.
- **Atributos de Evaluación por Artículo:**
    - **Estado de Cumplimiento:** Un control visual (checkbox/toggle) para marcar si la exigencia se cumple o no.
    - **Justificación:** Área de texto enriquecido/libre para explicar cómo se está cumpliendo el artículo o la razón técnica de su incumplimiento.
    - **Evidencia (URL/Archivo):** Capacidad de enlazar un documento, política o URL que sirva de respaldo para futuras auditorías.
- **Recálculo en Tiempo Real:** Al presionar "Guardar cambios", el sistema consolida todas las respuestas de la normativa y recalcula el porcentaje global de forma automática.

### 3.6. Gestión, Mantenimiento e Integraciones Secundarias

- **Eliminación Segura (Cascada):** Un administrador puede eliminar normativas obsoletas. El sistema garantiza la eliminación de todos sus artículos y evaluaciones vinculadas primero, dejando el ecosistema limpio.
- **Integración de Feriados:** El sistema posee una vista conectada a una API pública para consultar los feriados vigentes del país, sirviendo de utilidad para el cálculo manual de plazos o hitos legales de cumplimiento.
- **Notificaciones de Sistema (UX):** Uso de notificaciones efímeras tipo "Toast" para informar éxito en guardados, errores en conexiones o acciones completadas, sin interrumpir el flujo de navegación.

## 4. Requisitos No Funcionales (Seguridad, Rendimiento y Fiabilidad)

- **Aislamiento Estricto de Datos (Multi-Tenant Privacy):** Un inquilino (RUT) es incapaz de acceder, visualizar o inferir normativas, evaluaciones o metadatos que correspondan a otro. El modelo de datos filtra por defecto por la sesión del usuario.
- **Resiliencia frente a Terceros (Tolerancia a Fallos):** Si los servicios del Gobierno (BCN) caen, demoran en responder, o devuelven datos corruptos, la plataforma captura el error y alerta al usuario de manera controlada ("No se pudo contactar con la fuente oficial"), sin que la aplicación colapse.
- **Integridad Transaccional de Datos:** Acciones críticas (como importar una ley de 100 artículos o eliminar un requerimiento) operan bajo transacciones de base de datos. Si un paso falla, el sistema entero se revierte al estado original (Rollback), evitando "evaluaciones huérfanas" o progreso corrupto.
- **Seguridad Activa (Ciberseguridad):**
    - Contraseñas cifradas criptográficamente (Hashing con "Salting").
    - Protección estricta contra ataques CSRF (Cross-Site Request Forgery) en todos los formularios de evaluación y creación.
    - Mitigación de fuerza bruta en autenticación (retraso/mitigación artificial en caso de ataques al Login).
- **Diseño Responsivo e Inclusivo:** La interfaz se adapta a dispositivos móviles para auditorías en terreno, y el renderizado condicional oculta botones destructivos o de edición a los usuarios Lector, previniendo errores humanos en la plataforma.
