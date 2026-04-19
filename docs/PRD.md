Aquí tienes el Documento de Requisitos de Producto (PRD) actualizado, incorporando todas las decisiones discutidas en la reunión y los comentarios dejados en el archivo HTML. 

He ajustado los niveles de acceso, el flujo de login (vistas y expiración), las fórmulas del dashboard, el manejo de versiones (historial y alertas) y he eliminado/modificado los puntos descartados como la integración de feriados y el diseño responsivo.

---

# Plataforma SaaS - Gestión de Requisitos Normativos y Cumplimiento Legal

## 1. Introducción y Propósito
El sistema es un software como servicio (SaaS) diseñado para que organismos y empresas puedan centralizar, evaluar y monitorear su nivel de cumplimiento frente a distintas normativas, leyes y requisitos propios. Su característica principal es la capacidad de automatizar la carga de leyes extrayendo su articulado directamente desde la **Biblioteca del Congreso Nacional (BCN) de Chile** o permitiendo la creación manual de normativas internas.

---

## 2. Roles y Matriz de Permisos (Sistema Multi-Inquilino)
El sistema opera bajo una arquitectura de "aislamiento por inquilino" (Tenant Isolation), donde cada cuenta está separada por el RUT de la organización. Para mantener la trazabilidad y separar responsabilidades, los permisos se dividen en tres niveles estrictos:

* **Nivel 1 (Lector):** Acceso de solo lectura. Puede visualizar el dashboard de métricas, listar las normativas que aplican a su organismo y ver el detalle de qué artículos se cumplen y cuáles no. Debido a que no ensucia los datos, **se permite que estas credenciales sean compartidas** entre varios miembros del equipo.
* **Nivel 2 (Editor):** Personal encargado de hacer las evaluaciones. Puede editar las justificaciones, adjuntar evidencias y cambiar el estado de cumplimiento. Para mantener la trazabilidad estricta de quién modifica qué, **estas credenciales son individuales y no deben compartirse** (se sugiere restringir concurrencia por IP).
* **Nivel 3 (Administrador / "God Level"):** Control total operativo sobre el tenant. Son los únicos que pueden administrar usuarios, modificar credenciales, crear normativas manuales, importar leyes desde la BCN y eliminar registros obsoletos. 

---

## 3. Requisitos Funcionales y Experiencia de Usuario (UX)

### 3.1. Autenticación y Control de Sesión
* **Inicio de sesión en 2 niveles (2 Vistas):** 1.  **Vista 1:** El usuario ingresa el **RUT de la empresa** (el sistema lo normaliza y valida en segundo plano).
    2.  **Vista 2:** Dependiendo del RUT, se le solicitan sus **credenciales individuales** (Correo electrónico + Contraseña) para determinar su nivel de acceso (Lector, Editor o Administrador).
* **Autenticación de Dos Factores (2FA):** Implementación de 2FA utilizando aplicaciones de autenticación estándar (Google Authenticator, Microsoft Authenticator, etc.) mediante protocolo URL/URI.
* **Expiración de Cookies (12 horas):** Las sesiones tienen un tiempo de vida máximo de 12 horas. Todo usuario deberá iniciar sesión diariamente de forma obligatoria, aportando mayor seguridad.
* **Cierre de sesión absoluto:** Al hacer logout, el sistema invalida la sesión. Queda pendiente investigar la forma técnicamente más óptima para limpiar la memoria caché del navegador y prevenir que se pueda retroceder con el botón "Atrás" a visualizar información sensible.

### 3.2. Dashboard de Cumplimiento (Vista Principal)
* **Métricas e Indicadores Clave:** La tabla principal (o tarjetas) por cada normativa desplegará estrictamente las siguientes columnas:
    * Título
    * Organismo emisor
    * Tipo
    * Rubro
    * Porcentaje de cumplimiento
    * **Última revisión de la evaluación** (obtenida del historial/timestamps de modificaciones).
* **Progreso Visual y Fórmula de Cálculo:** Se presenta una barra o indicador de porcentaje (0% a 100%).
    * **Fórmula:** `(Total de ítems con estado "Cumple" / Total de ítems del Requisito Aplicable) * 100`.
    * *Nota:* Los ítems marcados como "No Aplica" (si se implementan) o "No Cumple" se excluyen del dividendo, ajustando el porcentaje real de la empresa.
* **Historial de Evaluaciones:** Las "Evaluaciones" se manejarán como un modelo de datos independiente para mantener un historial y trazabilidad en el tiempo (Timestamps de cuándo se evaluó y quién lo hizo).

### 3.3. Integración Oficial (BCN) e Importación Automática
* **Buscador Inteligente de Normas:** Conexión a la API de la BCN para previsualizar (Título, Entidad, Tipo) e importar el XML de la norma.
* **Generación Automática de Evaluaciones:** El sistema extrae metadatos y genera automáticamente un ítem de evaluación por cada artículo.
* **Gestión de Derogaciones y Alertas (MVP):**
    * **Etiqueta de Derogación:** El sistema revisará el XML de la norma importada y mostrará un *label* claro ("No Derogada" o "Derogada") basado en la información de la BCN.
    * **Alertas de Actualización (MVP):** El sistema notificará (visualmente o por alerta) si existe una nueva versión de un "Requisito Aplicable" que la empresa ya está evaluando.
    * **Alertas Generales (Post-MVP):** Más adelante se evaluará implementar notificaciones globales sobre nuevas normativas o eliminaciones (basado en el Boletín de la BCN).
* **Actualizaciones Inteligentes (No destructivas):** Si una norma sufre modificaciones, el sistema **nunca sobreescribe ni borra** la versión anterior. Se almacena la nueva versión con un nuevo ID, se notifica al usuario y se oculta la anterior (soft-delete), preservando los datos históricos por si se requieren en el futuro.

### 3.4. Creación Manual de Requisitos (Normas Internas)
* Formulario dinámico (solo Administradores) para definir Título, Entidad, Descripción, Tipo e Ítems aplicables. Todos parten con cumplimiento en 0%.

### 3.5. Módulo de Evaluación de Cumplimiento (Checklist)
* **Estados de Cumplimiento:** Control visual para marcar estados (Cumple, No Cumple, y evaluar la adición de "No Aplica").
* **Justificación y Evidencia:** Áreas para justificar el estado y adjuntar URLs o links directos (Drive, SharePoint) como respaldo para la auditoría, evitando almacenar archivos pesados en nuestra base de datos.
* **Recálculo en Tiempo Real:** Al guardar, el sistema recalcula el porcentaje global de la normativa basándose en la fórmula definida en el punto 3.2.

### 3.6. Gestión y Mantenimiento
* **Eliminación Segura:** Eliminación en cascada de normativas manuales obsoletas.
* **Notificaciones de Sistema (UX):** Alertas efímeras (Toasts) para informar sobre guardados exitosos o errores.
* *(Eliminado)*: Se descarta por completo la integración y cálculo de feriados / días hábiles por ser irrelevante para el cálculo general de horas de auditoría de los usuarios.

---

## 4. Requisitos No Funcionales (Seguridad, Rendimiento y Fiabilidad)
* **Aislamiento Estricto de Datos (Multi-Tenant Privacy):** La información se maneja por Tenant (RUT). Los datos y requisitos aplicables de un inquilino son completamente inaccesibles para otro.
* **Resiliencia frente a Terceros:** Si el BCN cae o devuelve datos corruptos, la plataforma arroja una alerta limpia ("El BCN está caído") sin explotar. La serialización del XML actúa como primer filtro anti-datos corruptos.
* **Seguridad Activa:** Contraseñas cifradas y protección CSRF.
* **Diseño Exclusivo para Escritorio (Desktop-First):** * Por el momento, **NO se desarrollará diseño responsivo ni adaptaciones para dispositivos móviles**. El sistema está pensado para ser utilizado en estaciones de trabajo de escritorio.
    * Solo se evaluará la implementación de vistas móviles en el futuro si se comprueba que la competencia directa lo ofrece como un estándar indispensable. Tampoco se incluirán características de accesibilidad complejas para el MVP.
