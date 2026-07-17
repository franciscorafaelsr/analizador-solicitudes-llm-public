# ADR-0001: Repositorio público documental

- Estado: aceptado
- Fecha: 2026-07-17

## Contexto

El historial anterior contenía una implementación ejecutable, infraestructura,
SMTP, autenticación y el PDF original de la prueba. Borrar archivos en commits
nuevos no eliminaba ese contenido del historial publicable.

## Decisión

Reemplazar la rama principal con un historial orphan de un solo commit que solo
contenga documentación, esquemas, datos sintéticos, prompt sanitizado,
pseudocódigo y capturas actuales.

## Consecuencias

- El repositorio puede explicar el criterio técnico sin publicar la solución
  privada completa.
- No existe ruta de ejecución local desde este repositorio.
- El historial anterior se conserva únicamente en un bundle privado local para
  recuperación, sin referencia pública en GitHub.
