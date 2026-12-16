# BLUE LOCK: U20 WORLD CUP

Prototipo de fútbol arcade para navegador móvil, con identidad visual original. Usa Phaser 3, JavaScript, HTML/CSS y LocalStorage. No incluye imágenes, música ni recursos de Retro Goal o del anime: los jugadores se representan con figuras geométricas.

## Jugar

Abrí `index.html` con conexión a internet (Phaser 3 se carga desde jsDelivr) o publicá la carpeta en GitHub Pages. En móvil, se recomienda usar el teléfono en horizontal. Partida, fichajes, ojeo y resultados quedan en LocalStorage de ese navegador y dispositivo.

## Controles

- Joystick izquierdo: mover el jugador seleccionado.
- Sprint: mantener para acelerar; consume y recupera resistencia.
- Pase / Tiro: mantener y arrastrar para apuntar; soltar para ejecutar. El efecto permite curvar la pelota.
- Regate: acelerón breve; Robo: intentar recuperar cerca de un rival; Flow: habilidad temporal al cargar la barra.
- Cambiar: seleccionar otro jugador de Japón. Equipo: cambiar la formación y realizar sustituciones durante el partido.

## Funciones comprobables

- Partido arcade 11 contra 11 con posesión, movimiento de pelota con elevación y rebote, pases dirigidos, tiros que requieren posesión, sprint, regate, robo, Flow, IA básica, atajadas, reloj acelerado y goles.
- Fase de grupo de tres partidos en orden contra Argentina, Francia y Brasil. Cada resultado de Japón actualiza sus puntos, récord y diferencia de goles, y se conserva el historial de resultados y estadísticas de Japón (tiros, pases y atajadas). Al terminar la tercera fecha se reinicia la temporada.
- Plantel editable: los fichajes se agregan al banco; desde Plantel se puede escoger suplente por puesto y el titular desplazado pasa a suplentes. Durante un partido se puede intercambiar titular y suplente.
- Mercado con los jugadores existentes y prospectos generados mediante ojeo. Cada destino de ojeo genera un prospecto aleatorio con posición, atributos y precio; se puede fichar si alcanza el presupuesto.
- Seis formaciones, presupuesto y progreso guardados localmente.

## Límites conocidos

Esto sigue siendo un prototipo, no un juego completo. No se simulan los cruces entre los otros países: sus puntos/resultados no avanzan, así que la tabla solo refleja los datos reales de Japón y los otros equipos aparecen sin actividad. No hay eliminatorias, reglas completas (saques, fuera de juego, faltas, penales, prórroga), negociación ni contratos, lesiones, calendario entre temporadas, IA táctica profunda ni simulación de fichajes de otros clubes. Las estadísticas de tiros/pases mostradas son de Japón; la IA rival es sencilla. Física y arqueros son aproximaciones arcade. No incluye modo offline/PWA ni sprites ilustrados.

## Desarrollo y publicación

No requiere dependencias locales ni build. `src/main.js` es el núcleo; la resolución lógica es 960×540 y Phaser se obtiene de CDN. GitHub Pages sirve `index.html` desde la raíz de `main`.
