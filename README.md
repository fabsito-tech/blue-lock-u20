# BLUE LOCK: U20 WORLD CUP

Prototipo de fútbol arcade 2D para móvil, creado con Phaser 3, JavaScript, HTML/CSS y guardado LocalStorage. Las figuras humanas son arte original pixelado, no imágenes de Retro Goal ni recursos oficiales del anime.

## Jugar
Abrí `index.html` con internet (Phaser se sirve desde jsDelivr) o desplegá en GitHub Pages. Recomendado en horizontal. Para probar el arte abrí un partido: los jugadores del campo usan atlas pixelados en vez de círculos geométricos.

## Controles
- Joystick: mover jugador seleccionado.
- Sprint: mantener para correr más rápido; gasta resistencia.
- Pase y Tiro: mantener y arrastrar para apuntar; soltar para ejecutar. Efecto se cambia con el botón EFECTO.
- Regate, Robo y FLOW: acciones dentro del partido.
- Cambiar: seleccionar al siguiente jugador.
- Equipo: cambiar suplentes o formación; el partido se pausa mientras está abierto.

## Arte / animación
`src/assets/players/` trae atlas compactos de personajes y selecciones, más un atlas de balón. Cada jugador es un sprite humano completo de pixel art (cabeza, pelo, cara, brazos, torso, uniforme numerado, piernas y botines). Hay 15 poses/acciones con cuatro fotogramas por personaje: idle, caminar, correr, sprint, salto, aterrizaje, tiro, pase, regate, quite, defensa, giro, festejo, caída y habilidad. El juego cambia fotogramas según el movimiento y enlaza las animaciones de pase, tiro, quite, regate, habilidad y festejo. Los jugadores tienen siluetas/peinados y kits diferenciados; la IA usa diseños nacionales originales. Se ordenan visualmente por profundidad vertical y la pelota tiene cuatro marcos de rotación.

Las hojas de sprites proceden de un generador incluido en `tools/generate_sprites.py`; ese script usa Pillow para regenerar assets, pero Pillow no hace falta para jugar. Las texturas se empacan por selecciones/personajes para evitar imágenes enormes; total aproximado 226 KiB de PNG de atlas y tamaño máximo 384×2880 por atlas.

**Alcance de animación:** estilo retro pixel-art y animación por fotogramas, no un rig 3D ni animación dibujada a mano cuadro por cuadro para cada personaje. La lógica de salto/caída/aterrizaje es básica; el sistema sigue en expansión.

## Estado
Incluye partido arcade 11v11, desplazamiento táctil, posesión, pase apuntado, tiro con posesión, trayectoria con efecto y elevación/rebote, sprint/resistencia, cambio de jugador, IA básica, arqueros con intento de atajada, FLOW, sustituciones, formaciones, plantilla, fichajes/ojeo básicos, rivales secuenciales de grupo, resultado y guardado local.

Todavía faltan reglas completas de fútbol (saques, faltas, fuera de juego, penales), torneo eliminatorio, simulación de otros cruces, IA táctica avanzada, contrato/salarios/negociación, físicas profesionales, arte licenciado, pruebas en varios Android de gama baja y PWA/offline. Esto no es todavía un juego completo ni una réplica de todos los sistemas solicitados.

## Desarrollo y publicación
No hay build local. `src/main.js` contiene la lógica; `tools/generate_sprites.py` regenera sprites y atlas. Para Pages: Settings → Pages → Deploy from branch → `main` / raíz. Recomendado revisar en navegador móvil en horizontal.

## Gestión de temporada
El centro muestra tabla para ocho selecciones, calendario a siete jornadas y equipo. Japón disputa sus encuentros; los demás partidos se simulan y se guardan por jornada. Los valores del rival reflejan la IA genérica actual (70), no plantillas individuales completas. Los resultados del antiguo grupo se archivan en el guardado cuando se migra a la liga para evitar mezclar calendarios. Al concluir las siete jornadas se conserva la tabla hasta iniciar otra temporada. La tienda permite comprar y equipar tres objetos cosméticos con monedas del juego: uniforme, balón y cancha. No tiene pagos reales.

Pruebas locales de lógica: calendario de 28 cruces únicos, mercado y registro de una jornada; falta probar un partido entero en dispositivo físico.

Los goles se confirman al terminar el partido; abandonar un partido no registra esos goles. El apuntado usa la dirección del arrastre sobre los botones y acepta un toque corto en la dirección del jugador. La tienda y el sistema de partidos siguen siendo arcade y no cubren todas las reglas de fútbol.
