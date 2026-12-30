# CASAWA EXTERNAL — actualización visual eléctrica

## Cambios aplicados

### Aplicación iOS (source `ipa/main.m`)
- Se añadió un fondo decorativo reutilizable con gradiente negro/azul, rayos laterales blancos y azules y pulsos de iluminación. La vista no intercepta toques.
- Se aplicó el fondo a login, navegación de juegos/categorías y catálogo de archivos.
- Se reforzó el acabado de los títulos, tarjetas, bordes, sombras y botones del catálogo.
- Los botones Aplicar y Original ocupan el mismo ancho y conservan sus acciones existentes.
- Las tarjetas muestran tamaño de archivo y, cuando el servidor lo proporciona, el modo de antena.
- Se conserva la lógica de descarga, copia de respaldo, restauración y marcador persistente por juego/categoría/subcategoría/ruta.

### Panel web (`web/templates/index.html`)
- Se reforzó el tema oscuro azul eléctrico, con paneles, tablas, campos, botones y estados de foco más visibles.
- Se añadieron destellos/animación de marca y efectos de interacción, respetando `prefers-reduced-motion`.
- No se cambiaron rutas Flask, nombres de campos ni llamadas JavaScript al servidor.

## Validación realizada
- `python3 -m unittest tests.test_localization tests.test_update_source tests.test_release_policy`: 32 pruebas aprobadas.
- Sintaxis Python de `web/main.py`: correcta.
- Sintaxis JavaScript del script inline del panel (Node `--check`): correcta.
- La suite completa y la compilación iOS no se pudieron ejecutar en este entorno Linux: requieren `xcrun`, el SDK de Apple y `/usr/libexec/PlistBuddy` de macOS/Xcode.

## Pendiente de validar en macOS/Xcode
- Compilación de la app y revisión visual en simulador/iPhone.
- Verificación de interacción táctil y animaciones en dispositivos reales.
- Prueba real de descarga/aplicación/restauración contra el servidor y los juegos instalados.

No se modificaron credenciales, endpoints ni el protocolo de validación de KEY.
