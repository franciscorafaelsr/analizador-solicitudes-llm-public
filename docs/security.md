# Seguridad

## Modelo de amenazas resumido

Se consideran archivos hostiles, prompt injection, abuso de cuota, repetición
de OTP, robo de sesión, filtración de secretos, respuestas LLM inválidas y
fallos parciales del proveedor.

## Controles demostrados

- Límites de archivo, filas y longitud antes del LLM.
- Separación entre instrucciones y contenido no confiable.
- Detección previa y política posterior frente a inyección.
- Esquema estricto y enumeraciones cerradas.
- HMAC para códigos e identidad; no se almacena el OTP en texto plano.
- Cookies HttpOnly/Secure y protección CSRF.
- Cuotas por identidad e IP y expiración de datos del demo.
- TLS habilitado para proveedores y SMTP.
- Logs sin OTP, tokens, cabeceras de autorización ni correo completo.
- Secret scanning de árbol, historial publicable e imagen privada desplegada.

## Caché segura

No se cachean errores, respuestas inválidas, inyecciones, campos truncados ni
resultados previos a la política. Las versiones evitan reutilizar decisiones
bajo reglas incompatibles.

## Transparencia sobre el prototipo

El frontend actual no integra aún un flujo Turnstile completo; por tanto, el
endurecimiento CAPTCHA sigue siendo un riesgo residual documentado. El live
demo no debe considerarse una frontera productiva de seguridad.

## Exclusiones deliberadas

Este repositorio no contiene `.env`, SMTP, OTP productivo, claves, tokens,
cookies, logs, base de datos, configuración de proxy, Docker de producción ni
implementación productiva del backend/frontend. La API pública usa únicamente
un mock determinista y no posee persistencia ni autenticación.

## Reporte responsable

No publiques detalles explotables ni datos de terceros en issues. Comunica un
hallazgo de seguridad directamente al autor mediante un canal privado.
