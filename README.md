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

Funciona: partido arcade 11 contra 11 con posesión inicial, desplazamiento de la pelota con elevación y rebote, pase dirigido a compañero, efecto curvo, tiros sólo con posesión, sprint y resistencia, regate, robo, Flow, arqueros que defienden su arco e intentan atajar, ataques básicos de la IA, cronómetro acelerado de 90 minutos, goles y resultados. La campaña tiene tres rivales de fase de grupos en orden y arranca otra temporada al concluir la tercera fecha. La plantilla, la alineación, suplentes, cambios en vivo, seis formaciones, presupuesto y progreso se guardan localmente. Los fichajes agregan al jugador al banco; el ojeo crea prospectos locales sencillos.

Aún no implementado: reglas completas (saques, fueras, faltas, penales y prórroga), fases eliminatorias, una IA táctica profunda, simulación detallada de contratos o negociaciones, animaciones/sprites ilustrados y compatibilidad offline/PWA. La física de la pelota y los arqueros son aproximaciones arcade, no una simulación física profesional. La tabla del centro todavía es una vista resumida y no un registro estadístico completo de todos los rivales.

## Desarrollo

No requiere build ni dependencias locales. `src/main.js` es el núcleo del prototipo. Resolución lógica 960×540, Canvas Phaser, escalado FIT y objetivo de 30 FPS para equipos modestos. Al cambiar módulos, verificá `node --check src/main.js` y probá el juego en Android en horizontal.

## Publicación

GitHub Pages: Settings → Pages → Deploy from a branch → `main` / `/ (root)`. El sitio usa `index.html` como entrada.
