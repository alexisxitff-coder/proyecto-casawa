# Integración de acceso CSW

La pantalla inicial de CASAWA valida las keys contra el panel web:

- URL: https://9gn8b76wff.apps.bot-hosting.cloud/
- Endpoint: `POST /api/keys/validate`
- JSON enviado: `{"key":"CSW-...","hwid":"<identificador del dispositivo>"}`
- La aplicación continúa a la interfaz principal únicamente cuando el servidor responde `{"valid": true}`.

El servidor puede responder con `paused`, `expired`, `hwid_mismatch` o `not_found`; la aplicación muestra un mensaje correspondiente.

El identificador usa `identifierForVendor` de iOS y queda vinculado a la key en el primer uso. Si se reinstala la app o cambia el identificador del proveedor, puede ser necesario restablecer el HWID desde el panel de administración.

## Compilación

Este paquete contiene el código fuente actualizado, no una IPA compilada. Para generar la IPA se requiere macOS con Xcode y las herramientas de línea de comandos de Apple. El script `build.sh` ejecuta primero las pruebas y después empaqueta y firma la aplicación.
