# [Lista] Resumen de Features

1. Aislamiento de datos por inquilino (Multi-Tenant por RUT).
2. Sistema de roles y permisos basado en 3 niveles (Lector, Editor, Administrador).
3. Inicio de sesión unificado con RUT y contraseña.
4. Normalización y validación matemática automática del RUT ingresado.
5. Funcionalidad "Recordar Sesión" en el navegador.
6. Cierre de sesión absoluto con limpieza de caché del navegador.
7. Dashboard de métricas con listado de normativas aplicables.
8. Cálculo y visualización de progreso de cumplimiento (0% - 100%) por normativa.
9. Buscador inteligente de normas integrado en tiempo real con la BCN.
10. Importación y previsualización de datos oficiales de leyes desde la BCN.
11. Generación automática de evaluaciones (ítems) a partir del articulado de leyes (XML oficial).
12. Actualización inteligente (Upsert) de normativas BCN que preserva el progreso del usuario y añade artículos nuevos.
13. Creación manual de normativas internas o extranjeras mediante formulario dinámico.
14. Módulo de evaluación de cumplimiento tipo formulario/checklist por normativa.
15. Evaluación de artículos mediante control de estado (cumple / no cumple).
16. Soporte para justificaciones en texto libre para cada artículo evaluado.
17. Capacidad de adjuntar evidencia (URL o archivo) por cada ítem evaluado.
18. Recálculo en tiempo real del porcentaje de cumplimiento al guardar cambios.
19. Eliminación en cascada y segura de normativas obsoletas (borrado de ítems y evaluaciones asociadas).
20. Sistema de notificaciones no intrusivas tipo "Toast" para retroalimentación de la interfaz.
21. Seguridad mediante cifrado de contraseñas (BCrypt / Hashing con Salting).
22. Protección contra ataques CSRF (Cross-Site Request Forgery) en formularios.
23. Mitigación contra ataques de fuerza bruta en el inicio de sesión.
24. Operaciones críticas bajo integridad transaccional (Base de datos).
25. Manejo de errores y tolerancia a fallos ante caídas del servicio de la BCN.
