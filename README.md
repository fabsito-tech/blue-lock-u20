# BLUE LOCK: U20 WORLD CUP

Prototipo de videojuego 2D para navegador móvil, inspirado en el fútbol arcade y con identidad visual propia. Usa Phaser 3, JavaScript, HTML/CSS y LocalStorage. No incluye imágenes, música ni recursos de Retro Goal o del anime: los jugadores se representan con figuras pixeladas originales.

## Jugar

Abrí `index.html` con conexión a internet (Phaser 3 se carga desde jsDelivr) o publicá la carpeta en GitHub Pages. Para móvil, usá el teléfono en horizontal. La partida y sus resultados se guardan automáticamente en el almacenamiento local del navegador.

## Controles de partido

- Joystick izquierdo: mover al jugador seleccionado.
- Sprint: mantener para acelerar (consume resistencia; se recupera al soltar).
- Pase / Tiro: mantener y arrastrar para apuntar; soltar para ejecutar. El desplazamiento lateral cambia el efecto de la pelota.
- Regate: acelerón breve.
- Robo: intentar recuperar la pelota cerca de un rival.
- Flow: habilidad temporal una vez que la barra de Flow se carga con acciones.
- Cambiar: pasar al próximo jugador de Japón.
- Menú: salir del partido actual.

## Estado real de desarrollo

Funciona: partido arcade 11 contra 11 con movimiento, posesión, pase apuntado, efecto de balón, tiro, sprint con resistencia, regate, robo, Flow/cámara lenta, rivales con movimiento y ataques básicos, reloj, marcador, final de partido, resultados, tabla, plantilla, registro básico de ofertas y de países para ojeo, y guardado local. Los fichajes todavía no se aplican a la plantilla y el ojeo no genera futbolistas.

En desarrollo / aún no implementado: sustituciones durante el partido; selección manual exacta de receptor; reglas completas de fútbol (saques, fueras, faltas, prórroga); torneos completos y eliminatorias; negociación/contratos; IA táctica profunda; animaciones y sprites ilustrados; compatibilidad offline/PWA. El mercado y el ojeo actuales son sistemas básicos, no simulaciones completas.

## Desarrollo

No requiere build ni dependencias locales. `src/main.js` es el núcleo del prototipo. Resolución lógica 960×540, Canvas Phaser, escalado FIT y objetivo de 30 FPS para equipos modestos. Al cambiar módulos, verificá `node --check src/main.js` y probá el juego en Android en horizontal.

## Publicación

GitHub Pages: Settings → Pages → Deploy from a branch → `main` / `/ (root)`. El sitio usa `index.html` como entrada.
