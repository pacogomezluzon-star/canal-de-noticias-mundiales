# Minuto Mundo — canal diario de noticias (IG, TikTok, YouTube)

## Criterio editorial (orden del propietario)
- Solo noticias con PESO: importantes, polémicas o muy llamativas/curiosas. Nada de relleno
  ni noticias que "no cuentan nada". Que informen y a la vez enganchen.
- Mezcla: mundo + España (elecciones, Gobierno, sociedad) + algo de Latinoamérica.
- Cada dato confirmado en al menos 2 medios fiables; si no, se descarta.
- Tono neutral, sin opinar. Fuentes en pantalla.
- Nada de imágenes de IA que simulen fotos de personas reales.

## Producción
- Voz: Mateo – News & Digital Stories (ElevenLabs, eleven_v4, voice Rie0luvrYhyKLba1lK3c).
- Subtítulos: transcribir con eleven_scribe_v1 (tiempos por palabra).
- Render: python3 render.py guion.json voz.mp3 salida.mp4 palabras.json
- Formato: "Las 5 noticias de hoy", ~70 s, 1080x1920.

## Publicación (gratis, sin Metricool)
- Instagram y YouTube: Composio (cuentas nuevas de Minuto Mundo, pendientes de conectar).
- TikTok: Composio sube a borradores; el propietario pulsa «Publicar».

## Imágenes (v2, render2.py)
- Fotos reales de Wikimedia Commons con licencia libre (CC BY, CC BY-SA, CC0, dominio público).
  Crédito en pantalla («Foto: autor · licencia · Wikimedia Commons») y en el pie del post.
- REVISAR SIEMPRE A OJO que la persona de la foto es quien dice ser: el 12/11
  «Pedro Sánchez in 2025 (cropped).jpg» resultó ser otra persona con el mismo nombre.
- Commons limita mucho las peticiones: una sola llamada de metadatos (descargar2.py) y los
  archivos directos de upload.wikimedia.org a 1920px.
- Nada de fotos de agencias o de otros medios (tienen derechos).

## Lo que funciona en el nicho (TikTok ES, último mes, noticias más vistas)
- Lo más viral es UNA noticia por vídeo, de 20–30 s, con imagen real, el gancho en el primer
  segundo y el formato «🔴 ÚLTIMA HORA |» (okdiario, a3noticias, rtvenoticias, radar24_).
- Los recopilatorios también funcionan («8 noticias random de hoy», @mrdinomx: 347K vistas y
  131K likes; mucho «me gusta» por visita).
- También funcionan los sucesos, la polémica y desmentir bulos que se han hecho virales
  (redunotv sobre el «apagón mundial»: 41M vistas).
- Propuesta: cada día, 1 recopilatorio «Las 5 de hoy» + 1–2 vídeos sueltos de la noticia más fuerte.

## v3 (render3.py) — globo + chincheta
- Al empezar cada noticia: el globo gira hasta el país, cae la chincheta con la etiqueta
  (ciudad o zona), el país se pone en rojo y la cámara entra (2,7 s) con un destello hacia las fotos.
- En el guion: "mapa": {"centro":[lon,lat], "zoom":R, "paises":[nombres de world-atlas], "pins":[[lon,lat,"ETIQUETA"]]}.
  Si la noticia es en el mismo país que la anterior, sin mapa (p. ej. dos de España seguidas).
- Portada: el globo girando con las chinchetas de las noticias del día apareciendo una a una.
- Fotos: del TEMA (Bolsa, Kremlin, urna, muro, Congreso…). Personas solo si son protagonistas
  de la noticia (el que dimite, quien amenaza, etc.).
- Mapa: Natural Earth (world-atlas 2.0.2 de npm, en mapa/), dominio público.

## Lecciones 13/11
- Las búsquedas en Commons van a 1 cada 2-3 min por el límite de peticiones. Lanzarlas en segundo
  plano NADA MÁS elegir las noticias, antes de generar la voz. Con 4-5 búsquedas bien elegidas basta.
- Trampa de nombres: «Rosalía» devuelve a Rosalía de Castro (poeta). Buscar con el nombre completo
  («Rosalía Vila Tobella»). Lo mismo con Pedro Sánchez. Revisar siempre a ojo.
- Descartar fotos con personas sin identificar que no son de la noticia (p. ej. reuniones del OIEA).
- Una noticia de hace 48 h (el derrumbe de Brooklyn, del 11/11) no entra: solo las últimas 24 h.
- Un día entero lleva unos 35-40 min (render: 5 min).

## NOMBRE DEL CANAL: «Minuto Mundi» (desde el 13/11; «Minuto Mundo» estaba cogido)
- En la voz: «Esto ha sido Minuto Mundi. Mañana, más.» En los vídeos: MINUTO MUNDI (render.py ya cambiado).
- Hashtag #minutomundi. Foto de perfil: marca/perfil_minutomundi.png (globo + chincheta roja con la M).

## Publicación: cómo hacer llegar el vídeo (decidido el 13/11: opción A)
- El conector de Google Drive solo acepta ~3 MB de archivo por llamada desde aquí.
- Plan: comprimir a ~10 MB (ffmpeg a 2 pasadas, -b:v 1050k, audio 96k), partir en trozos de 2,8 MB
  (split -b 2800k), subir cada trozo a la carpeta de Drive con create_file (referencia sha256),
  y en COMPOSIO_REMOTE_WORKBENCH descargarlos (GOOGLEDRIVE_DOWNLOAD_FILE), unirlos, upload_local_file
  -> s3key -> INSTAGRAM_POST_IG_USER_MEDIA (video_file, REELS) + _PUBLISH y YOUTUBE_MULTIPART_UPLOAD_VIDEO.
  Usar las cuentas con alias «minutomundi», NUNCA las de mundo.clasificado (son las predeterminadas).
- A 13/11 las cuentas de Minuto Mundi aún NO están conectadas: pásale enlaces nuevos al propietario
  (caducan a los 10 min) y comprueba con action=list que están activas antes de publicar.

## Portada diaria (desde el 13/11)
- python3 portada.py <día>/guion.json <día>/portada.jpg "Gancho 1" "Gancho 2" "Gancho 3"
  (los 3 titulares más fuertes, cortos, de 3 a 6 palabras). Globo con las chinchetas del día abajo.
  El texto queda dentro de la zona 3:4 que enseña la cuadrícula de Instagram.
- Úsala de portada en las tres redes (Instagram: cover_url / portada; YouTube: miniatura si el canal
  está verificado; TikTok: el propietario la elige a mano). Envíasela junto al vídeo.

## 14/11: YouTube = Minuto Mundi (canal UCDgPxFNfeTDyJdrYV37S6Xg, @minuto.mundii, título «minuto.mundi_»)
- El propietario renombró el antiguo canal de mundo.clasificado. En Composio es la cuenta youtube_nacket-cooker
  (la predeterminada; su user_info en caché aún dice «mundo.clasificado», pero es Minuto Mundi:
  comprobado con YOUTUBE_LIST_CHANNELS mine=true). Canal verificado (longUploadsStatus eligible).
- Mundo Clasificado ya NO publica en YouTube (decisión del propietario, 14/11). Si ves Shorts de misterios
  en la cola de Metricool (marca 8016919) para YouTube, avísale.
- OBJETIVO: monetizar YouTube Shorts (1.000 suscriptores + 10 M de visualizaciones de Shorts en 90 días;
  según webs de terceros, desde el 1/2/2027 serán 20 M). Para evitar la política de «contenido repetitivo»:
  3 SHORTS AL DÍA en YouTube con formatos distintos:
  (1) el resumen «Las 5 de hoy» (~65-75 s);
  (2) y (3) dos vídeos de UNA sola noticia (25-40 s, estilo «🔴 ÚLTIMA HORA»): la más fuerte o polémica,
      con globo + chincheta + 3-4 fotos, guion propio (no recortar el resumen), gancho en el primer segundo
      y título distinto. Varía gancho y estructura cada día.
- Instagram: el 1.er Reel (13/11, subido a mano) llevó 87.000 visitas y +1.100 seguidores en 1 día.
- Instagram de Minuto Mundi AÚN NO conectado en Composio (varios intentos a medias). TikTok: lo sube el propietario a mano.
- 14/11 16:51: Mundo Clasificado BORRÓ la conexión youtube_nacket-cooker. La nueva conexión de YouTube de
  Minuto Mundi lleva el alias «minutomundi» (id nuevo al conectarla). Usa siempre la de alias minutomundi
  y comprueba con YOUTUBE_LIST_CHANNELS mine=true que el canal es UCDgPxFNfeTDyJdrYV37S6Xg (@minuto.mundii).
- 14/11 ~17:00: YouTube reconectado: cuenta youtube_mesial-osela (alias minutomundi), canal UCDgPxFNfeTDyJdrYV37S6Xg «minuto.mundi_». Comprobado.
- ORDEN DEL PROPIETARIO (14/11): los 3 Shorts son SOLO para YouTube. Instagram y TikTok reciben ÚNICAMENTE
  el resumen «Las 5 noticias de hoy» (mismo formato que el del 13/11, el que hizo 87.000 visitas).
  Al propietario envíale solo ese vídeo + su portada + su texto para Instagram/TikTok.
- CAMBIO DEL PROPIETARIO (14/11, más tarde): de momento NO hay Shorts sueltos. UN solo vídeo al día, el resumen
  «Las 5 noticias de hoy», en las tres redes (YouTube lo publico yo; Instagram y TikTok los sube él mientras
  Instagram no esté conectado). Cuando el canal llegue a 1.000 suscriptores y vaya bien, el propietario decidirá
  cambiar o ampliar el formato. Cuando YouTube se acerque a los requisitos de monetización, recuérdale que
  conviene variar el formato antes de pedir la monetización (política de «contenido repetitivo»).

## Historias de Instagram (desde el 14/11, petición del propietario)
- Cada día, además del vídeo, la portada y el texto: 5 imágenes para historias, UNA POR NOTICIA:
  python3 historias.py <día>/guion.json <día>/historias/  -> historia_1.jpg … historia_5.jpg
  (foto del tema a pantalla completa, mini-globo con la chincheta, N/5 + etiqueta, titular, dato, fuentes y crédito).
  Revísalas a ojo y mándaselas con el vídeo.
- globo.py arreglado el 14/11: el anillo y la sombra de la chincheta dejaban un hueco negro en capas RGBA.
- historias.py: cada historia usa el "mapa" de su noticia; si la noticia va SIN vuelo en el vídeo (mismo país que
  la anterior), añade "mapa_historia" con su propio sitio (si no, la historia sale sin mini-globo).

## Subida a YouTube: MÉTODO PROBADO (14/11, funciona)
1. ffmpeg a 2 pasadas (-b:v 1300k, aac 128k) -> yt.mp4 (~12 MB); `split -b 2800k -d -a 2 yt.mp4 trozos/yt.part`.
2. Cada trozo a la carpeta de Drive con mcp__Google_Drive__create_file (base64Content = "sha256:<hash>:<ruta>").
3. COMPOSIO_REMOTE_WORKBENCH: GOOGLEDRIVE_DOWNLOAD_FILE de cada id -> requests.get(s3url) -> unir -> comprobar sha256
   -> upload_local_file -> s3key -> YOUTUBE_MULTIPART_UPLOAD_VIDEO (account="minutomundi", privacyStatus "private",
   categoryId "25" = Noticias y política).
4. proxy_execute PUT https://www.googleapis.com/youtube/v3/videos?part=status con
   {"privacyStatus":"private","publishAt":"<hora UTC>","selfDeclaredMadeForKids":false,"containsSyntheticMedia":true, ...}
   -> YouTube lo publica solo a esa hora (20:30 Madrid = 19:30Z en invierno).
5. Miniatura: YOUTUBE_UPDATE_THUMBNAIL da 403 porque el canal NO está verificado (youtube.com/verify). Recuérdaselo.
- 14/11: vídeo -37rvNoBuSY subido y programado para las 20:30. Si la rutina de las 19:12 salta ese día, NO repitas.

## Reglas nuevas del propietario (14/11, noche)
- SELECCIÓN: prioriza las noticias más importantes o interesantes DEL MUNDO. De España, normalmente UNA (la más
  interesante); dos solo si de verdad lo merecen (p. ej. ahora, con las elecciones del 29-N). Si no hay nada mejor
  del mundo, se puede quedar parecido.
- IMÁGENES VARIADAS: no repitas fotos usadas en los 3 días anteriores (míralas en los guion.json de esas
  carpetas). Busca fotos nuevas aunque el tema se repita (p. ej. otra de Starship u otra del candidato).
- PORTADA: ya no siempre el mismo globo. Pasa como 6.º argumento de portada.py el id de una foto de la noticia
  principal: python3 portada.py guion.json portada.jpg "G1" "G2" "G3" <id_foto>. Sale de fondo y el globo con las
  chinchetas queda abajo.
- CORRECCIÓN DEL PROPIETARIO (14/11, más tarde): la PORTADA SE QUEDA CON EL GLOBO de fondo, como el 13/11.
  Solo cambian los 3 titulares. NO pases foto a portada.py.
- FUENTES PARA ELEGIR NOTICIAS: repasa cada día las portadas de los grandes medios del mundo (Reuters, AP,
  BBC, The New York Times, The Guardian, CNN, Al Jazeera, Le Monde, El País, El Mundo) y quédate con lo más
  relevante o llamativo. Incluye accidentes y sucesos de impacto mundial (p. ej. el 13/11, un petrolero embistió
  y hundió el crucero fluvial American Heritage en Nueva Orleans: 32 heridos y todos los pasajeros rescatados.
  Se nos escapó ese día).
- 14/11: REHECHO a petición del propietario (carpeta 2026-11-14b): Ormuz, Ucrania-OTAN, crucero hundido en
  Nueva Orleans, caos aéreo y Feijóo. YouTube c8Q95wp_0U0 programado a las 20:30. El primero (-37rvNoBuSY)
  quedó PRIVADO, sin publicar.
- OJO con los ids de fotos: no reutilices un id ya usado (r3a/r3b eran de Rosalía y se sobrescribieron con
  Nueva Orleans). Usa prefijos con la fecha, p. ej. 1115_a.
- FALLO CORREGIDO (14/11): render.py cortaba las noticias por la palabra «Dos» aunque fuera «dos petroleros».
  Ahora los números de noticia solo cuentan con punto («Dos.»). Evita frases donde un número quede justo
  delante de un punto. Revisa siempre que cada noticia empiece donde la voz dice su número.
- 14/11 versión final en YouTube: yE8p1Z1a0to (20:30). c8Q95wp_0U0 y -37rvNoBuSY quedan privados.
- 15/11: YouTube yM5jv6GcYxs programado 20:30 (Trump-Xi-Putin, drones Irán-Baréin, Gaza 18 países, encuestas 29-N,
  Grammy/Rosalía). Ojo: «Gamal Abdel Nasser Hospital» de Commons es de ALEJANDRÍA (Egipto), no de Gaza: comprueba
  SIEMPRE la descripción de la foto (extmetadata ImageDescription) cuando el nombre pueda ser de otro sitio.
- Pendiente: mandar a la papelera de Drive los trozos yt_* de los días 14 y 15.
- Stats 15/11 (antes de publicar): YouTube yE8p1Z1a0to 1.199 visitas, 31 likes, canal 16 suscriptores.
  Instagram (lo dice el propietario): día 1 → 91.000; día 2 → 11.000; 1.400 seguidores.

## FORMATO DESDE EL 15/11 (acordado con el propietario)
- ARRANQUE: primero el GANCHO (el titular más fuerte, 1-2 s) y JUSTO DESPUÉS la fecha, que es la seña de la cuenta:
  «<Gancho>. Es <día>, <fecha>, y esto es lo que ha pasado hoy.» En el guion: intro con "marca" = primera palabra
  del gancho y "gancho" = el texto (render2 lo pone en grande con «Y 4 NOTICIAS MÁS»).
- MÁS CORTO: ~140-150 palabras, unos 48-52 s (antes 64-67 s).
- ORDEN POR INTERÉS, MEZCLA (una que «te toca», una curiosa o de famosos, una de España, 1-2 grandes del mundo)
  y PRIMERA LÍNEA del pie con el gancho (no con la fecha).
- 15/11 ~18:40Z: el «FORMATO DESDE EL 15/11» está PENDIENTE de que el propietario lo apruebe tras ver la prueba
  (2026-11-15c). Si no lo aprueba, sigue con la estructura de siempre («<Día>, <fecha>. Esto es lo que ha
  pasado hoy en el mundo, en un minuto.» y ~180-190 palabras), manteniendo el orden por interés, la mezcla y el
  gancho en la primera línea del pie.
- DECISIÓN DEL PROPIETARIO (15/11): se queda la ESTRUCTURA DE SIEMPRE («<Día>, <fecha>. Esto es lo que ha pasado
  hoy en el mundo, en un minuto.», ~180-190 palabras, intro «LAS 5 NOTICIAS DE HOY»). NO uses "gancho" en la intro.
  Sí se mantienen: orden por interés, mezcla y la primera línea del pie con el gancho.

## Instagram CONECTADO (15/11, ~19:00Z)
- Minuto Mundi = instagram_delver-laurus, alias «minutomundi», username minuto.mundi, id 29572729702417607.
  Ha quedado como PREDETERMINADA. mundo.clasificado = instagram_aune-speiss, alias «mundoclasificado».
- Usa SIEMPRE account="minutomundi" y comprueba username == minuto.mundi antes de publicar.
- Publicar Reel: INSTAGRAM_POST_IG_USER_MEDIA (ig_user_id 29572729702417607, video_file {s3key} o video_url,
  media_type REELS, caption, cover_url, share_to_feed true) + INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH.
  La herramienta no tiene campo de etiqueta de IA: el pie ya dice «Voz generada con IA».
- HORA NUEVA (decisión del propietario, 15/11): desde el 16/11 se publica a las 21:00 de Madrid (20:00 UTC en
  invierno) en YouTube e Instagram. Instagram con send_later a las 21:00 porque la API no programa.
- HORA NUEVA (propietario, 15/11 noche): publicar a las 22:15 de Madrid (21:15 UTC en invierno) en YouTube e
  Instagram. Motivo: el Reel del 13/11 salió a las 22:17 y llevó ~91.000 visitas; los de las 21:05 y 20:13, mucho
  menos. Comparar cada semana visitas por hora de publicación.

## 16/11 — VOZ NUEVA y lecciones
- La voz Mateo (Rie0luvrYhyKLba1lK3c) da error «Voice has been disabled by the owner». Desde el 16/11 se usa
  **Rafalupi** (7xK0jqLEWCrIBJ8ymBJi, castellano peninsular, estilo noticias, eleven_v4). Si el propietario prefiere otra,
  alternativas peninsulares: David Martin 2 (y6WtESLj18d0diFRruBs), Emilio (ZCh4e9eZSUf41K4cmCEL).
- Commons: la API de búsqueda devolvió 429 casi siempre. Truco que funcionó: buscar los nombres de archivo con WebSearch
  (allowed_domains commons.wikimedia.org) y bajarlos con descargar2.py (una sola llamada de metadatos). en.wikipedia.org
  no está permitido en la red.
- OJO: no hagas `pkill -f <texto>` con un texto que también esté en tu propio comando (se mata a sí mismo).
- GOOGLEDRIVE_DOWNLOAD_FILE usa el campo `fileId` (no file_id).
- 16/11: YouTube 8PADF6h2-No programado 22:15 (Ucrania récord drones, Rosalía 9 Grammy, Félix Gallardo, cumbre Shenzhen
  confirmada, incendio Phuket). Instagram con send_later a las 22:15. Trozos viejos de Drive (14 y 15) ya en la papelera.
- Stats 16/11 (antes de publicar): IG 13/11 22:17 → 91.683 visitas; 14/11 21:05 → 12.108; 15/11 20:13 → 14.579;
  1.587 seguidores. YouTube: 14/11 1.252, 15/11 1.233 visitas; canal 20 suscriptores.
- 16/11 publicado: Instagram Reel https://www.instagram.com/reel/Df0TQ49B8Y1/ (22:17 Madrid), YouTube 8PADF6h2-No público 22:15.
  OJO: el workbench de Composio puede reiniciarse entre la preparación y la publicación (se pierden variables y archivos):
  mete el caption inline en la misma celda y comprueba que no es None antes de crear el contenedor.

## VOZ: SIEMPRE MATEO (orden del propietario, 16/11 noche: «No le cambies la voz»)
- ⚠️ ORDEN DEL PROPIETARIO (18/12): Mateo SOLO para el vídeo que se va a publicar. Para EJEMPLOS, pruebas, maquetas o
  versiones que el propietario tiene que ver antes de decidir, NUNCA Mateo (gasta créditos): usa Brian (`python3 brian.py <carpeta>`,
  gratis). Nada de «pruebas cortas» de Mateo para ver si hay créditos: se prueba directamente con la voz del vídeo del día.
- La copia guardada Rie0luvrYhyKLba1lK3c dejó de funcionar («disabled by the owner»), pero la MISMA voz sigue en la
  biblioteca con el id **gpMzl7dbkfC9dIxAqQZT** («Mateo – News & Digital Stories», mismo autor). Probada el 16/11: funciona.
- Usa gpMzl7dbkfC9dIxAqQZT (eleven_v4). Rafalupi NO. Si Mateo falla con ambos ids, NO elijas otra voz por tu cuenta:
  busca «Mateo News» en creative_list_voices; si no aparece, avisa al propietario antes de publicar.
- 16/11 REHECHO con Mateo (gpMzl7dbkfC9dIxAqQZT) a petición del propietario (borró el Reel con Rafalupi):
  Instagram https://www.instagram.com/reel/Df0VS-hOHFk/ (22:35 Madrid); YouTube leQW-aQdDgk público.
  El de Rafalupi en YouTube (8PADF6h2-No) queda PRIVADO. Versión Rafalupi guardada en 2026-11-16/rafalupi/.

## HORA NUEVA (propietario, 17/11): publicar a las 21:45 de Madrid (20:45 UTC en invierno) en YouTube e Instagram.
- Sustituye a las 22:15. YouTube publishAt 20:45Z; Instagram con send_later a las 21:45 Europe/Madrid. Archivos al propietario antes de las 21:30.

## Análisis 17/11 (lo que dicen los datos)
- Instagram 1.901 seguidores. Reels: 13/11 91.725 visitas (566 compartidos, 231 guardados); 14/11 12.148 (29 comp.);
  15/11 14.895 (17 comp.); 16/11 11.223 (5 comp., pero el mejor tiempo medio: 46 s de 69 s).
- El viral (13/11) abría con el APAGÓN DE MICROSOFT: una noticia que «te toca» a todos → se comparte. Los compartidos
  marcan la diferencia. Prioriza abrir con la noticia que afecta a la gente (tecnología, dinero, apagones, salud, viajes).
- PÚBLICO: ~90 % LATINOAMÉRICA. Instagram: México 16 %, Argentina 14 %, Colombia 11 %, Chile 10 %, España 10 %,
  Venezuela 9 %, EE. UU. 8 %. YouTube (vistas): España, México, Argentina, EE. UU., Bolivia, Perú, Chile.
  Edad: sobre todo 45+ (IG: 45-54 la mayor franja; YouTube: hombres 55+). → Incluir CADA DÍA al menos UNA noticia de
  Latinoamérica con peso; España como un país más (una noticia, dos solo si lo merece); evitar dar por hecho que el
  espectador es español (decir «en España» cuando toque).
- Casi cero comentarios: cerrar el pie con una pregunta concreta sobre una noticia («¿Crees que…?»), no genérica.
- YouTube estancado (~1.250 por vídeo, 20 suscriptores; retención alta, 80 %). Casi todo viene del feed de Shorts.
  Republicar tarde (16/11) hundió el vídeo (10 visitas): no repetir. Verificar el canal (miniaturas) sigue pendiente.

## 17/11 — SIN CRÉDITOS EN ELEVENLABS
- ElevenLabs: «quota of 131000, 0 credits remaining». Cada vídeo gasta ~2.130 (2 tomas × ~1.065). El conector no deja ver
  el uso (account_get_usage pide reconectar con permisos). El 17/11 el propietario autorizó otra voz «si no llegas».
- PLAN B GRATIS (usado el 17/11): edge-tts, voz es-ES-AlvaroNeural, --rate=+8%, SIEMPRE con --proxy "$HTTPS_PROXY"
  (host speech.platform.bing.com añadido a la red). Los subtítulos salen por frases (.vtt); palabras.json se reparte por
  caracteres dentro de cada frase (funciona con align_words). Solo como plan B: la voz oficial sigue siendo Mateo.
- Commons dio 429 casi todo el día también en upload.wikimedia.org: si faltan fotos, la noticia va solo con el globo,
  o usa fotos de más de 3 días que sirvan (p. ej. n5b Sheinbaum).
- 17/11: YouTube yHaEq1R5D2E programado 21:45; Instagram contenedor 18147903526590444 publicado con send_later a las 21:45.
- VOZ DE RESERVA (propietario, 17/11: «que sea muy parecida a la otra»): edge-tts es-ES-AlvaroNeural con
  --rate=+14% --pitch=+14Hz --proxy "$HTTPS_PROXY". Medido: mismo tono que Mateo (mediana 133 Hz) y misma duración
  (69,3 s frente a 69,2 s con el mismo texto). Es la única voz masculina gratuita con acento de España.
- REGLA DIARIA: primero intenta Mateo (gpMzl7dbkfC9dIxAqQZT) con generations_count=1 (ahorra la mitad). Si da error de
  cuota/créditos, usa la voz de reserva SIN preguntar y avísale en el resumen. En cuanto vuelva a haber créditos, Mateo.
- DECISIÓN DEL PROPIETARIO (17/11 noche): mientras ElevenLabs no tenga créditos, la voz es **Brian**
  (edge-tts en-US-BrianMultilingualNeural, --rate=+5%, --proxy "$HTTPS_PROXY"). Álvaro le pareció «horrible»; las de Piper
  (davefx/sharvard/carlfm, en piper/) y las de Google quedaron descartadas por ahora. Brian corta los textos largos:
  generar FRASE A FRASE (una línea de texto.txt por llamada, reintentos hasta que el .vtt tenga todas las palabras),
  unir con 0,25 s de silencio y construir palabras.json con el desfase de cada trozo (ver 2026-11-17).
  Cada día probar antes Mateo con 1 toma: en cuanto haya créditos, vuelve Mateo.
- 17/11 publicado a las 22:22 con Brian: Instagram https://www.instagram.com/reel/Df24lSpJ7KB/, YouTube K9UgutXctLQ.
  Quedan PRIVADOS sin publicar: YouTube yHaEq1R5D2E (Álvaro). Contenedor IG 18147903526590444 (Álvaro) no publicado.
- 17/11 (23:08): REHECHO a petición del propietario: gráfico propio «panel de salidas» (fotos/1117_k.jpg, vertical
  1080x1920, rótulo ILUSTRACIÓN; render2.credit_text pone «Gráfico: Minuto Mundi» si lic == "Gráfico propio") en la
  noticia de España, y pie MÁS CORTO y SIN «Voz generada con IA» (el propietario no lo quiere en el texto).
  Instagram https://www.instagram.com/reel/Df295Bct5CB/. YouTube: CUOTA DIARIA DE LA API AGOTADA (quotaExceeded tras
  3 subidas en un día; cada subida gasta mucho). Se renueva a medianoche del Pacífico (09:00 Madrid).
- REGLAS NUEVAS: pie corto (gancho + 5 líneas de una frase + pregunta + hashtags), sin fuentes ni «Voz generada con IA».
  Ninguna noticia sin imagen: si no hay foto de Commons, haz un gráfico propio vertical del tema (zona útil y≈600-1100).
  No subas más de 2 vídeos al día a YouTube (cuota).

## 18/11
- ElevenLabs no conectaba (y seguía sin créditos): voz Brian con brian.py (python3 brian.py <carpeta del día>; genera frase a
  frase, une y crea voz.mp3 + palabras.json, e imprime dónde caen Uno./Dos./...).
- grafico.py <id> "TÍTULO" "línea 2" "línea 3" [r,g,b]: gráfico vertical de reserva (tarjeta entre y=700 y 1060, rótulo
  ILUSTRACIÓN, crédito «Gráfico: Minuto Mundi»). En las HISTORIAS no uses el gráfico como primera imagen (choca con el
  texto): si la noticia solo tiene gráfico, genera esa historia sin foto (fondo con globo).
- Commons: descargas directas de upload.wikimedia.org salen de 1 en 1 cada pocos minutos (script en el scratchpad
  directo.py). Lánzalo NADA MÁS elegir las noticias y usa lo que haya llegado a la hora del render.
- OTRA VEZ: `pkill -f scratchpad/directo` se mató a sí mismo. Usa `pkill -f "[d]irecto.py"`.
- Stats 18/11: IG 2.061 seguidores; 17/11 (subido tarde, 23:08) 4.815 visitas. YouTube 17/11 K9UgutXctLQ (Brian) 1.500
  visitas, el mejor del canal; 27 suscriptores.
- 18/11: YouTube o6dY5YwNuZE programado 21:45; Instagram contenedor 18148006513590444 con send_later a las 21:45.
- 19/11: ElevenLabs sigue a 0 créditos → Brian. Commons bloqueado todo el día (429): gráficos propios + fotos antiguas
  (n2a Putin, n4b Sánchez, f5a Feijóo). YouTube gCZn60Af_70 programado 21:45; IG contenedor 18148120972590444 (send_later).
- DATOS DE VOZ: Instagram con Mateo 11-15 mil visitas/día; con Brian 4,3-4,9 mil (17 y 18/11, el 18 publicado a su hora).
  En YouTube no se nota (Brian 1.290-1.547, igual o mejor). Instagram 2.152 seguidores; YouTube 30 suscriptores.

## IMÁGENES DE FONDO EN TODAS LAS NOTICIAS (orden del propietario, 19/11 noche)
- «Pon imágenes de fondo, no solo texto, para que la gente se sienta en contexto. Imágenes buenas a la vista,
  entretenidas.» → CADA noticia lleva 2 FOTOS REALES y atractivas (lugar, monumento, escena, objeto del tema, o el
  protagonista si lo es). Los gráficos propios (grafico.py) SOLO si de verdad no hay ninguna foto, nunca como norma.
- Por qué fallaba Commons: pedía miniaturas de 1920 px (tamaño no estándar → 429 inmediato). A 1280 px van bien, pero
  la IP del proxy también se bloquea a ratos (api.php y upload dan 429 con retry-after 120-600 s).
- FUENTES DE FOTOS (por orden):
  1) OPENVERSE (hosts api.openverse.org y live.staticflickr.com permitidos): `python3 fotos_ov.py buscar "<consulta en
     inglés>" <prefijo> [n]` baja candidatas de Flickr/Commons con licencia comercial+modificación y hace
     fotos/cand/<prefijo>_hoja.jpg → MÍRALA A OJO → `python3 fotos_ov.py elegir <prefijo>_<i> <id_final>` (copia y
     escribe autor/licencia en creditos.json). page_size máximo 20 sin clave. Consultas simples y concretas funcionan
     mejor («Caracas», «Peace Palace», «Ebola», «Kremlin»); la relevancia es irregular: descarta lo que no encaje.
  2) COMMONS: nombres de archivo con WebSearch (allowed_domains commons.wikimedia.org), y `python3 directo.py`
     (fotos/plan.json con {"id": {"title","lic","author"}}; descarga a 1280 px). La licencia/autor sale del resumen del
     WebSearch o de Openverse (que también indexa Commons).
  3) Fotos propias antiguas (más de 3 días) que sirvan.  4) Último recurso: grafico.py.
- Lanza las búsquedas de fotos NADA MÁS elegir las noticias, en paralelo con la voz.
- 20/11: PRIMER DÍA CON FOTOS REALES EN TODAS LAS NOTICIAS (Openverse, 8 candidatas por búsqueda, elegidas a ojo).
  Funcionó bien: «Wall Street» (toro), «New York Stock Exchange», «Kyiv bridge Dnipro», «Warsaw», «Estadio Metropolitano
  Barranquilla», «Boca Juniors fans». No dieron nada: «Polish army», «Barranquilla stadium», «television debate studio».
  Para España sirvieron fotos antiguas (n3a Congreso, f5b Feijóo). Brian otra vez (0 créditos).
  YouTube RFURpgXnGDQ programado 21:45; IG contenedor 18148227040590444 con send_later.
  Stats: IG 19/11 3.255 visitas; 2.185 seguidores. YouTube 19/11 1.047; 38 suscriptores.
- 21/11: ElevenLabs sigue a 0 créditos (la generación se lanza pero falla con «exceeds your quota») → Brian.
  Noticias: Ormuz 48 h (te toca), sismo 6,7 Perú, COP31 sin acuerdo, impuesto banca hasta 2027, final Boca-Mineiro esta noche.
  Openverse dio 504 a menudo: reintentar 3-4 veces con timeout 90. OJO: `fotos_ov.py elegir` escribe en ./fotos del
  directorio actual: ejecútalo desde minutomundo/ (o copia luego a fotos/ y fusiona creditos.json).
  «Pedro Sanchez» en Openverse = otra persona (músico). Para sucesos sin foto real del lugar, usa algo genérico y
  honesto (sismógrafo) + paisaje de la zona; nunca fotos de otro terremoto (Nepal) haciéndolas pasar por Perú.
  Al bajar de Drive en el workbench usa data.downloaded_file_content.s3url (no el primer http que aparezca).
  YouTube 8lczxN7UNh0 programado 21:45; IG contenedor 18148343062590444 con send_later a las 21:45.
  Stats: IG 20/11 (primer día con fotos) 8.605 visitas (19/11: 3.335) → las fotos funcionan. 2.308 seguidores.
  YouTube 20/11 1.127; canal 41 suscriptores.
  21/11 publicado: Instagram https://www.instagram.com/reel/DgA6uDvuUZB/ (21:46 Madrid). Trozos de Drive en la papelera.
- 22/11: Brian otra vez (0 créditos). Noticias: COP31 sin acuerdo, captura del Chapo Isidro (11 muertos), FBI investiga
  hackeo del NCIC, Navidad de Madrid (500 drones), Boca campeón de la Sudamericana (2-0).
  LECCIÓN: un partido que se juega a la hora de producir (final ATP Finals Alcaraz-Zverev, 18:00 CET) NO llega a los
  buscadores a tiempo (el índice va ~1 h por detrás y las webs de marcadores están bloqueadas). Se prepararon versiones
  A/B (2026-11-22A/B) y al final se publicó la C (2026-11-22C) con otra noticia. No metas resultados que no puedas
  confirmar en 2 medios antes de las ~19:30 UTC; ten preparada una noticia de reserva.
  OJO: en Bash, `cd X && (...) > log &` manda TODO al fondo y el cd no se aplica a los comandos siguientes.
  YouTube XwIub54P0hc programado 21:45; IG contenedor 18148459750590444 con send_later a las 21:45.
  Stats: IG 21/11 8.987 visitas (20/11: 8.854) → las fotos se mantienen ~9 mil con Brian. 2.495 seguidores (+187).
  YouTube 21/11 8lczxN7UNh0 1.260 (público a su hora); canal 43 suscriptores.
  22/11 publicado: Instagram https://www.instagram.com/reel/DgDhZMQKMKB/ (21:46 Madrid). Trozos de Drive en la papelera.
- 23/11: Brian (0 créditos). Noticias: fallo de Delta (+1.000 vuelos, te toca), drones contra la Policía en Cúcuta,
  Trump amenaza con volver a bombardear Irán, incendio en fábrica de caramelos en Indonesia, Sánchez propone impuesto
  a fortunas de +100 M. Openverse dio 504 casi todo el rato y Commons 429 (API y descargas): se usaron fotos genéricas
  honestas (dron, escudo de la Policía, llamas, bomberos) y antiguas de más de 3 días (n4b Sánchez, 1115_h Congreso).
  Si los dos servicios fallan, reintenta Openverse con consultas cortas cada pocos minutos; Commons suele seguir bloqueado.
  YouTube V-RHyQARmJo programado 21:45; IG contenedor 18148567186590444 con send_later a las 21:45.
  Stats: IG 22/11 13.948 visitas y 25 compartidos (el mejor desde Mateo; abría con la COP31 y cerraba con Boca campeón).
  2.748 seguidores (+253). YouTube 22/11 XwIub54P0hc 1.126; canal 49 suscriptores.
  23/11 publicado: Instagram https://www.instagram.com/reel/DgGDFFFsllU/ (21:45 Madrid). Trozos de Drive en la papelera.
- 24/11: Brian (0 créditos). Noticias: Huang vuelve a Nvidia (+31 %, te toca), Ucrania ataca barcos rusos en Libia,
  Bukele candidato oficial a un 3.er mandato, 420 m de túneles bajo Santa Sofía, permiso por duelo de 10 días en España.
  Openverse funcionó (Jensen Huang, Nvidia chips, Hagia Sophia, Nayib Bukele, baby hand). «San Salvador» da la isla de
  las Bahamas: descártalo. «Russian warship» da sellos; para Ucrania sirvió 1116_a (drones SBU).
  YouTube N2nYm-iLuz8 programado 21:45; IG contenedor 18148674616590444 con send_later a las 21:45.
  Stats: IG 23/11 7.753 visitas (más bajo), pero tiempo medio récord: 58 s. 2.905 seguidores (+157).
  YouTube 23/11 V-RHyQARmJo 1.226; canal 52 suscriptores; 12.489 visitas totales.
  24/11 publicado: Instagram https://www.instagram.com/reel/DgIltr2pUJ6/ (21:45 Madrid). Trozos de Drive en la papelera.
- 25/11: Brian (0 créditos). Noticias: Brent pasa de 91 $ por ataques en Ormuz (te toca), rehenes liberados en un
  supermercado de Cartagena, 25N (ONU: 129 mujeres y niñas al día asesinadas por pareja o familiar), Huawei culpable
  en Nueva York, Kilmar Ábrego llega a Madrid. Openverse bien. Mapa sin país (solo pin "ONU") funciona en render3.
  YouTube oDgO8ELpawA programado 21:45; IG contenedor 18148774102590444 con send_later a las 21:45.
  Stats: IG 24/11 (Nvidia de apertura) 4.526 visitas y 1 compartido → la tecnología/bolsa NO engancha a este público.
  YouTube 24/11 N2nYm-iLuz8 solo 379. Los mejores días (13/11 apagón, 22/11 COP31+Boca) mezclan algo que afecta a todos
  con Latinoamérica fuerte. 2.996 seguidores en IG; YouTube 56 suscriptores.
  25/11 publicado: Instagram https://www.instagram.com/reel/DgLK4CxOKUZ/ (21:46 Madrid). Trozos de Drive en la papelera.
- 26/11: Brian (0 créditos). Noticias: México se libra de los nuevos aranceles de EE. UU. (te toca, México), cisterna
  en Egipto (31 muertos), Cartagena: los asaltantes usaban pistolas de juguete, desfile de Macy's aplazado por 1.ª vez
  en 100 años, muere Andy Taylor (Duran Duran) en España. Pregunta del pie sobre música para provocar comentarios.
  Miss Universo (Puerto Rico) se descartó por ser de hacía ~40 h.
  YouTube daxJVcKg-v4 programado 21:45; IG contenedor 18148879144590444 con send_later a las 21:45.
  Stats: IG 25/11 2.798 visitas (4.º día seguido a la baja: 14k→8k→4,6k→2,8k). 3.021 seguidores.
  YouTube 25/11 oDgO8ELpawA 1.059; 24/11 subió a 985; canal 60 suscriptores; 14.727 visitas totales.
  26/11 publicado: Instagram https://www.instagram.com/reel/DgNwChUhNPS/ (21:46 Madrid). Trozos de Drive en la papelera.
- 27/11: Brian (0 créditos). Noticias: tormenta deja sin luz a cientos de miles en EE. UU. (te toca), red en Jalisco que
  mataba para cobrar seguros de vida (gancho del pie), ébola >12.000 casos, Depardieu a juicio, fin de campaña en España.
  Openverse bien salvo «Mexican police», «Spanish election ballot», «Cortes Generales» (vacías). Sirvieron «ballot box»,
  «Spain flag», «life insurance».
  YouTube axLonvlYZuc programado 21:45; IG contenedor 18148987825590444 con send_later a las 21:45.
  Stats: IG 26/11 (Duran Duran + pregunta de música) 6.953 visitas y 15 guardados → remonta. 3.113 seguidores.
  YouTube 26/11 daxJVcKg-v4 372 (de momento); canal 61 suscriptores; 15.149 visitas totales.
  27/11 publicado: Instagram https://www.instagram.com/reel/DgQURh-Kk39/ (21:46 Madrid). Trozos de Drive en la papelera.
- 28/11: Brian (0 créditos). Noticias: hoy final de la Libertadores Palmeiras-Estudiantes en Montevideo (17:00 Argentina,
  ya en juego a la hora de publicar: se dijo «hoy se juega», sin resultado), revés para Argentina en Malvinas (Tribunal
  del Mar 18-3), Uganda prueba vacuna ARNm contra el ébola, 2 trabajadores de MSF muertos en Gaza, jornada de reflexión.
  NEUTRALIDAD EN MAPAS: en territorios en disputa (Malvinas, Gaza) usa "paises": [] y solo la chincheta.
  No uses fotos de MSF en otro país para una noticia de Gaza (se cambió por la vista aérea de Al-Mawasi).
  YouTube UjuUmQJ-a7o programado 21:45; IG contenedor 18149095240590444 con send_later a las 21:45.
  Stats: IG 27/11 7.295 visitas, 19 guardados, 13 compartidos. 3.270 seguidores (+157). YouTube 27/11 509; 26/11 1.009;
  canal 64 suscriptores. MAÑANA 29/11: elecciones generales en España. Los colegios cierran a las 20:00 Madrid (19:00 UTC):
  a esa hora salen los sondeos a pie de urna y el escrutinio avanza hasta ~21:30 Madrid. Puede dar tiempo a meter el
  escrutinio parcial si hay 2 fuentes antes de ~20:15 UTC; si no, participación de las 18:00 y sondeos (dichos como sondeos).
  28/11 publicado: Instagram https://www.instagram.com/reel/DgS5mblBJsI/ (21:46 Madrid). Trozos de Drive en la papelera.

## FILTRO DE ENGANCHE (petición del propietario, 29/11: «si hay algunos que no han enganchado, busca noticias más llamativas para el siguiente»)
YouTube va estable (~1.000-1.300 por vídeo); Instagram depende del tema de APERTURA. Datos 20-28/11 (IG views):
- ARRIBA: 22/11 14,3k (captura del Chapo Isidro, 11 muertos, México) · 21/11 9,2k (Ormuz + terremoto en Perú) · 20/11 8,9k · 23/11 8,0k (fallo de Delta, miles de viajeros en tierra) · 27/11 7,7k (red de Jalisco que mataba para cobrar seguros; 19 guardados, 13 compartidos) · 26/11 7,2k.
- ABAJO: 25/11 2,9k (petróleo/Brent) · 28/11 ~4k (final de la Libertadores) · 24/11 4,6k (Nvidia).
CONCLUSIÓN: engancha lo HUMANO Y CONCRETO (sucesos, crimen organizado, rescates, catástrofes, «primera vez en X años», gente atrapada o afectada), sobre todo de MÉXICO / COLOMBIA / ARGENTINA. NO engancha lo ABSTRACTO: bolsa, petróleo, empresas, aranceles, cumbres, ni el fútbol como apertura.
REGLA DIARIA:
1. Al leer estadísticas: si el Reel de AYER va por debajo de 6.000 views a las ~24 h o tiene <5 compartidos, el tipo de apertura de ayer queda VETADO hoy (y lo apuntas en el log del día).
2. Busca 8-10 candidatas y puntúa cada una de 0 a 3 en: (a) impacto humano o shock, (b) sorpresa/curiosidad («nunca había pasado», récord, hallazgo), (c) cercanía al público latino, (d) le afecta al espectador de forma CONCRETA (vuelos, luz, móvil, precios con cifra en su moneda). Abre con la de más puntos que tenga 2 fuentes; las de economía «macro» solo si se cuentan con su efecto directo y nunca de apertura.
3. Busca expresamente en Infobae, Milenio, El Universal, El Tiempo y Clarín la historia latinoamericana más fuerte del día (suceso, operativo, rescate, caso viral verificado): es la que más rinde.
4. Las 5 tienen que ser «contables a un amigo». Si una no lo es (procedimiento institucional, votación sin consecuencia, cumbre sin acuerdo), cámbiala por una más llamativa aunque sea menos «importante», siempre con 2 fuentes y de las últimas 24 h.
5. El gancho del pie y la portada salen de la noticia de apertura, con el dato más duro primero (cifra, lugar, qué pasó).
- 29/11: Brian (0 créditos; Mateo falló con «exceeds your quota»). FILTRO DE ENGANCHE: el Reel del 28/11 (fútbol de apertura)
  iba por 4.476 visitas y 2 compartidos a las ~22 h → vetado abrir con fútbol. Apertura: minero hallado sin vida tras 43 h en
  una mina de oro de Remedios (Antioquia), 3 rescatados (humano + Latinoamérica). Luego: España participación récord (68,1 %
  a las 18:00) + sondeo Sigma Dos/TVE (PP 129-134, PP+Vox rondan la mayoría) dicho como sondeo; Palmeiras tetracampeón (1-0
  a Estudiantes, Sosa; revancha de 1968); Ecuador vota con fronteras cerradas; Pakistán envía tropas a Arabia Saudí.
  Descartados por pasar de 24 h: sismo 5,0 en Los Ángeles (sáb 9:30 PT), choque de bus en Aguascalientes, 1.246 drones (28/11).
  Openverse dio 429 a ratos: reintentos cada 45 s. Fotos: «mine tunnel» (1129_p1/p2, genéricas honestas), «Puerta del Sol
  Madrid» (1129_m1) + 1115_h, «Estadio Centenario», «Rumichaca» (paso fronterizo Ecuador), «Quito Ecuador», «Riyadh skyline».
  OJO: el PUT de status en YouTube pone embeddable/publicStatsViewable a false si no los mandas: inclúyelos (True).
  YouTube hFtSarG4vi8 programado 21:45; IG contenedor 18149215738590444 con send_later a las 21:45.
  Stats: IG 28/11 4.476; 27/11 7.679. 3.337 seguidores. YouTube 28/11 454, 27/11 1.021; canal 68 suscriptores (faltan 932).
  29/11 publicado: Instagram https://www.instagram.com/reel/DgVjXs6tBgH/ (21:46 Madrid). Trozos de Drive en la papelera.
- 29/11 22:53 Madrid: ÚLTIMA HORA (petición del propietario): «El PP gana y suma mayoría absoluta con Vox» (PP 133, PSOE 117,
  Vox 51 con >80 % escrutado; PP+Vox 184 > 176). Carpeta 2026-11-29U, 37 s, Brian, formato de una noticia: guion con un solo
  segmento "noticia" con "marca": "hora" (de «Última hora.»), "sin_n": true (render2 ya no pone «1/5») + outro.
  Portada = fotograma del vídeo. Instagram https://www.instagram.com/reel/DgV1sKfB6S5/ (publicado al momento). No subido a YouTube.
- 30/11: Brian (0 créditos). FILTRO: Reel 29/11 (minero de apertura) 8.579 visitas pero 0 compartidos → hoy apertura «te toca»
  + Latinoamérica: sismo 6,8 en Chiapas con alerta en CDMX (sin víctimas). Luego: Sánchez dimite como líder del PSOE, Duterte
  no culpable en la CPI, choque e incendio en Saltillo (6 muertos), Kim Jong Un visitará China. El de ÚLTIMA HORA del 29/11
  (elecciones, 37 s) hizo 9.779 visitas y 15 compartidos con solo 1 h de ventaja → los vídeos de una noticia funcionan.
  Descartado: India camión sobre bus (no se confirmó en medios en inglés). Fotos: 1130_h_1 «Kim visiting Berlin» es un
  IMITADOR (Kim nunca fue a Berlín): descartado; usar fotos de kremlin.ru/Casa Blanca. Fotos genéricas: 1121_c sismógrafo,
  1123_h llamas, 1130_l2 tráfico de noche. 3.552 seguidores en IG.
  YOUTUBE: quotaExceeded en lecturas y en PUT de status desde las 18:12Z, pero la SUBIDA (multipart) sí funcionó: 3PfZ_b1QhZw
  quedó PRIVADO sin publishAt → el propietario lo programa a mano. IG contenedor 18149318572590444 con send_later 21:45.
  30/11 publicado: Instagram https://www.instagram.com/reel/DgYEKIFMQh4/ (21:46 Madrid). YouTube 3PfZ_b1QhZw: a las 20:46Z el PUT
  de status SÍ funcionó (la cuota se recuperó) → público a las 21:46 con containsSyntheticMedia. Trozos de Drive en la papelera.
  Si vuelve quotaExceeded por la tarde, reintentar el PUT a la hora de publicar antes de pedírselo al propietario.
- 01/12: Brian (0 créditos). FILTRO: Reel 30/11 (sismo Chiapas de apertura) 9.989 visitas, 13 compartidos, 20 guardados →
  bien (el mejor resumen desde el 22/11). Apertura de hoy: naufragio de un cayuco rumbo a Canarias frente a Mauritania (+100
  muertos, ~160 supervivientes). Luego: emergencia en Los Ángeles por tormenta, joven encadenada rescatada en un falso anexo
  de Ecatepec, Irán dice que 3 petroleros chocaron con minas en Ormuz (+5 % petróleo), Estonia cierra la frontera con Rusia.
  Descartados: planes del Pentágono contra Cuba (reportaje de julio), Sarkozy (veredicto del 30/11, >24 h), Kim en Pekín
  (1 sola fuente). 3.750 seguidores en IG (+198).
  ⚠️ YOUTUBE SUSPENDIDO: desde el 01/12 toda llamada da 403 «authenticatedUserAccountSuspended» (también
  YOUTUBE_LIST_CHANNELS). NO se sube nada a YouTube hasta que el propietario lo resuelva. IG contenedor 18149420668590444
  con send_later a las 21:45.
  01/12 publicado: Instagram https://www.instagram.com/reel/DganwM5tlOl/ (21:46 Madrid). YouTube no (cuenta suspendida). Trozos de Drive en la papelera.
- 02/12: Brian (0 créditos). FILTRO: Reel 01/12 (naufragio de apertura) 11.625 visitas, 5 compartidos → el más visto de la
  semana. Apertura de hoy: muere Warren Buffett (96 años; Berkshire, ABC, CBC). Luego: autobús cae en un socavón en Santo
  Domingo (Ecuador, 2 muertos, 13 heridos), macrojuicio en El Salvador a 563 pandilleros del Barrio 18 (14.497 delitos),
  incendio en un piso de Sant Boi (4 muertos), ataque ruso a la estación de autobuses de Járkov (6 muertos).
  Fotos: las de Buffett en Openverse salen con otras personas → se recortó 1202_a2 a 1202_a2c (solo Buffett). Openverse dio
  Gaza para «CECOT El Salvador» y fósiles para «San Salvador»: se usaron 1124_e/f (Bukele, >3 días). 3.971 seguidores en IG.
  YouTube sigue suspendido (403 authenticatedUserAccountSuspended). IG contenedor 18149515846590444 con send_later 21:45.
  02/12 publicado: Instagram https://www.instagram.com/reel/DgdMpVXBr03/ (21:46 Madrid). YouTube no (suspendido). Trozos de Drive en la papelera.
- 03/12: Brian (0 créditos). FILTRO: Reel 02/12 (Buffett de apertura) 14.649 visitas, 14 compartidos → el mejor desde el 22/11
  (los famosos muy conocidos sí enganchan). Apertura de hoy: camión sin frenos en Ezeiza (Argentina) mata a 2 policías y un
  civil que atendían un choque. Luego: detienen a la alcaldesa de Valle de Bravo y 12 funcionarios (Operación Enjambre),
  Nepal declara muertos a 3.915 desaparecidos por la riada glaciar de agosto, misil ruso en un centro comercial de Kiev
  (4 muertos), Feijóo y Abascal abren la negociación. Descartados (sin 2.ª fuente o >24 h): «choque de trenes en España» (era
  de octubre), club nocturno en Guatemala, embajada alemana en Kiev, rescate de 360 migrantes en Puebla (01/12).
  4.371 seguidores en IG (+400). YouTube sigue suspendido. IG contenedor 18149607727590444 con send_later 21:45.
  03/12 publicado: Instagram https://www.instagram.com/reel/Dgfxdv_Borb/ (21:46 Madrid). YouTube no (suspendido). Trozos de Drive en la papelera.
- 04/12 (propietario): «a mejor, las noticias enganchan más; sigue así y mira las estadísticas para que suban las visitas».
  Cree que ElevenLabs ya tiene créditos: probar MATEO hoy (gpMzl7dbkfC9dIxAqQZT, 1 toma). Si va, usar Mateo cada día.
- 04/12: MATEO probado (pedido del propietario) → sigue «0 credits remaining» (quota 131000) → Brian. FILTRO: Reel 03/12
  (Ezeiza, accidente de apertura) 11.055 visitas pero 2 compartidos → vetado abrir con accidente de tráfico. Apertura:
  Edmundo González vuelve a Venezuela (LatAm, emoción). Luego: incendio en el centro nuclear de Sarov (5 muertos), Karol G
  llena El Campín 3 noches, el buque Med Emre (volcado cerca de Ibiza) llega a Cartagena, otro petrolero explota en Ormuz.
  Descartados sin 2.ª fuente: llamada falsa Macron-Burnham, accidente en el Arco Norte, Bitcoin/IA, Gaza 5-6 días.
  YouTube: la lectura dio quotaExceeded pero la subida volvió a dar «suspended» → sigue suspendido. 4.566 seguidores en IG.
  IG contenedor 18149704462590444 con send_later 21:45.
  04/12 publicado: Instagram https://www.instagram.com/reel/DgiVx3rtqzC/ (21:46 Madrid). YouTube no (suspendido). Trozos de Drive en la papelera.
- 05/12: MATEO probado otra vez → sigue «0 credits remaining» → Brian. FILTRO: Reel 04/12 (Edmundo González, apertura
  política) 5.756 visitas y 2 compartidos → vetado abrir con política. Apertura: cae un F-16 de EE. UU. cerca de Ormuz y un
  barco dron rescata al piloto (misil o fuego amigo). Luego: camión arde en un túnel de Fujian (26 muertos), Argentina
  identifica a 11 desaparecidos junto a La Perla (Córdoba), autobús al abismo en el «Trampolín de la Muerte» (Pasto-Mocoa,
  4 muertos), puente de diciembre en España (7,5 M de viajes). 4.616 seguidores en IG. YouTube sigue suspendido.
  IG contenedor 18149796637590444 con send_later 21:45 (trig_01La6ToJHwVuBdsixxeZLbWA).
  05/12 publicado: Instagram https://www.instagram.com/reel/Dgk6kv0TqEN/ (21:45 Madrid). YouTube no (suspendido). Trozos de Drive en la papelera.
- 06/12: MATEO probado (prueba corta de 24 créditos) → «0 credits remaining» → Brian (73,7 s). FILTRO: Reel 05/12 (F-16 en Ormuz,
  apertura militar) 6.991 visitas pero 2 compartidos (3.er día seguido con 2) → vetado abrir con guerra/militar. Apertura:
  EE. UU. fusila a Nidal Hasan (Fort Hood), primera ejecución militar desde 1961 (shock + «primera vez en X años»; pregunta
  del pie sobre la pena de muerte para provocar comentarios). Luego: Concordia (Sinaloa) 8 presuntos Chapitos abatidos, norte
  de Perú inundado (Piura/Tumbes), 8 rehenes muertos en la mina Reko Diq (Pakistán), niebla deja a Feijóo sin vuelo el Día
  de la Constitución. Descartados: jefe militar de Hamás muerto (guerra, vetado), marcha por el INE (política), Schumer.
  Fotos: «Fort Hood» (1206_a2 memorial), «Fort Cavazos» (1206_m1, el nuevo nombre de la base), Mazatlán (1206_d2) + 1122_d
  Culiacán, Piura mototaxis (1206_f2) + gráfico 1206_g1, minas de cobre genéricas (1206_h2/h6), niebla (1206_q5) + n3a.
  Openverse vacío para «Piura», «Tumbes», «Balochistan», «Mexican navy», «Peru flood». historias.py usa la 1.ª foto: si
  choca con el titular, haz un guion_hist.json con las fotos en otro orden. 4.733 seguidores en IG. YouTube sigue suspendido.
  IG contenedor 18149898070590444 con send_later 21:45 (trig_01Ft6nDf48uyUmmQMPemwFYU).
  06/12 publicado: Instagram https://www.instagram.com/reel/DgnfsOphcGo/ (21:45 Madrid). YouTube no (suspendido). Trozos de Drive en la papelera.
- 07/12: MATEO probado → «0 credits remaining» → Brian (73 s). FILTRO: Reel 06/12 (Fort Hood, shock + «primera vez desde 1961»)
  16.653 visitas, 5 compartidos, 17 guardados → pasa (el mejor desde el 13/11). IG pasó de 5.000 seguidores (5.048).
  Apertura: vuelve la búsqueda del MH370 (misterio, 239 a bordo, 70 M$ si lo encuentran). Luego: sicarios en lancha matan a
  dos hombres que jugaban al dominó en Barú (Cartagena), Eisenkot forma Gobierno de emergencia contra Netanyahu, detienen otra
  vez a Sito Miñanco (+5 t de cocaína), Delcy Rodríguez y Machado en campaña sin fecha electoral.
  Openverse dio 504 casi todo el rato; Commons (directo.py a 1280 px) SÍ funcionó: 9M-MRO (el avión real, Aero Icarus),
  Knéset (Leif Knutsen; Gary Todd CC0), Machado 2023 (CC0), Delcy (Kremlin.ru), barcos de Cambados (Lmbuga), fardo de
  cocaína de la Guardia Costera (dominio público). Barú: 1207_c6/c4 de Openverse.
  IG contenedor 18149990791590444 con send_later 21:45 (trig_01R8r8RZhLbvv9UqRHarNL8M). YouTube sigue suspendido.
  07/12 publicado: Instagram https://www.instagram.com/reel/DgqFTb_h1bh/ (21:45 Madrid). YouTube no (suspendido). Trozos de Drive en la papelera.

## ANÁLISIS 07/12 (petición del propietario: «analiza qué engancha y aplícalo»)
Datos IG (visitas / compartidos / tiempo medio) por tipo de APERTURA, 25/11-06/12:
- 16,7k/5 Fort Hood (ejecución, «primera vez desde 1961») · 15,0k/14 muerte de Buffett (famoso) · 12,0k/5 naufragio a Canarias
  (+100 muertos) · 11,3k/2 Ezeiza (accidente) · 10,2k/13 sismo en Chiapas · 10,1k/15 ÚLTIMA HORA elecciones (vídeo de 1 noticia).
- 7,1k/2 F-16 (militar) · 6,0k/2 Edmundo González (política) · 4,6k/2 fútbol · 3,0k/1 petróleo.
- 07/12 MH370: a 1 h 15 min parecía flojo (1.879, 22 s de media), pero a las ~21 h iba por 10.941 visitas, 5 compartidos y
  46 s de media → normal. LECCIÓN: NO juzgar un Reel antes de ~20 h; la primera hora siempre va baja.
CONCLUSIONES (aplicar cada día, además del FILTRO DE ENGANCHE):
1. Apertura SOLO de: muerte/suceso de HOY con cifra de víctimas, catástrofe natural que afecta a Latinoamérica, muerte o escándalo
   de un famoso MUY conocido, o «primera vez en X años». Nunca: política, militar, economía ni fútbol. Los misterios que
   «vuelven» (MH370) funcionan de forma normal (~11k), no extraordinaria.
2. Máximo UNA noticia de política entre las 5 (el 07/12 hubo dos: Israel y Venezuela).
3. Las 2 primeras noticias deciden el tiempo de visionado: la n.º 2 también tiene que ser humana y fuerte (Latinoamérica).
4. Lo que más se comparte: famosos, catástrofes en Latinoamérica y ÚLTIMA HORA. Si hay una última hora grande por la tarde o noche,
   proponer al propietario un vídeo extra de una sola noticia (el del 29/11 dio 10k y 15 compartidos con 37 s).
5. VOZ: el 07/12 Mateo seguía a 0 créditos (cuota 131.000). En cuanto haya créditos, Mateo sin preguntar (probar cada día con
   1 toma corta antes de generar la voz entera).
- 08/12: MATEO probado → «0 credits remaining» → Brian (~75 s). FILTRO: Reel 07/12 (MH370) 10.941 visitas, 5 compartidos, 46 s →
  pasa. IG 5.169 seguidores (+121). Apertura: muere Frank Miller (Sin City, 300, Batman; famoso muy conocido, regla del 07/12).
  Luego: atentado frustrado con 420 kg de explosivos en Jamundí (Colombia), BBC: Grok y Gemini dieron instrucciones para una
  bomba, Pakistán bombardea Afganistán (Nimroz) por Reko Diq, Feijóo envía 93 exigencias a Sánchez para el traspaso (única de
  política). Fotos: Frank Miller Commons (Ferran Cornellà 2016 + Alan Light 1982), 1126_f (coche de Policía, Colombia, >3 días)
  + 1208_h5 (montañas de Cali), BBC Broadcasting House + ilustración «Chatbot», F-16 de Pakistán + Afganistán (Band-e-Amir),
  n4c + f5b Feijóo. Openverse vacío para «Jamundi» y «Colombian police»; «Carabineros» de Commons no servían.
  Descartados: Huthíes/Riad (sin muertos en Riad), Kordofán (1 fuente), futbolistas de Perú (04-05/12), huelga de El Prat (sin novedad).
  Fallo menor visto: el subtítulo largo «PAKISTÁN BOMBARDEA AFGANISTÁN» se corta por los lados (palabras largas juntas).
  IG contenedor 18150098689590444 con send_later 21:45 (trig_01Aub1xsoUdyfhZQDqPazYhv). YouTube sigue suspendido.
  08/12 publicado: Instagram https://www.instagram.com/reel/Dgso64rPBLp/ (21:45 Madrid). YouTube no (suspendido). Trozos de Drive en la papelera.
- 09/12: MATEO probado → «0 credits remaining» → Brian (74 s). FILTRO: Reel 08/12 (Frank Miller) 6.984 visitas a ~21,5 h, 10 compartidos,
  50,5 s de media → pasa (muchos compartidos). IG 5.335 seguidores. Apertura: temporal en Asunción y el centro de Paraguay (11 muertos,
  vientos de +100 km/h; catástrofe en Latinoamérica). Luego: un río arrastra un coche en Santa Elena (Ecuador; 2 médicas, una enfermera
  y un padre), ataque ucraniano con misiles contra Taganrog (8 muertos, 78 heridos), Plateau (Nigeria) 134 muertos, el Congreso suspende
  la entrega de credenciales tras el recurso de Vox al voto exterior (única de política).
  Fotos: Openverse (árbol sobre coche, roble caído, río crecido, Congreso) + Commons con directo.py (Asunción desde Chaco'i, parque de
  Santa Elena, paseos de Taganrog, Jos y Shere Hills) + 1115_h. OJO: varias de Commons llevan crédito genérico («CC BY-SA · Wikimedia
  Commons») sin autor verificado: revisar si se reutilizan. Openverse vacío para Asunción, Taganrog y Plateau.
  IG contenedor 18150194710590444 con send_later 21:45 (trig_01XEadQjfKUWLepWdrLYN8LU). YouTube sigue suspendido.
  09/12 publicado: Instagram https://www.instagram.com/reel/DgvOVssIjdI/ (21:45 Madrid). YouTube no (suspendido). Trozos de Drive en la papelera.
- 10/12: ¡MATEO VUELVE! La prueba corta (12 créditos) y la voz entera (485 créditos, 62,4 s, 1 toma) funcionaron con
  gpMzl7dbkfC9dIxAqQZT; tiempos con eleven_scribe_v1 (connect_from = nodo de la voz en el mismo flow; palabras.json = words.json
  descargado). FILTRO: Reel 09/12 (temporal en Paraguay) 15.719 visitas, 9 compartidos, 25 guardados, 46,8 s → pasa (2.º mejor
  desde el 13/11: catástrofe LatAm de apertura funciona). IG 5.577 seguidores (+242). Apertura: dron con explosivos cae sobre una
  casa de Pasto (Colombia) y mata a una mujer y a su padre durante la visita de De la Espriella. Luego: tiroteo con atrincherado
  en Santo Domingo Este (4 muertos, 2 oficiales), temporal en Gaza (chico de 14 y mujer de 65), el Parlamento de Israel vota el
  Gobierno de Eisenkot (votación hasta la noche; se dijo «vota hoy»; única de política), gripe duplicada en España (82/100.000).
  Descartados: Kingdom Tower de Riad (madrugada del 09/12, >24 h), Fed, Nobel de la Paz (Pillay), hackeo del Cyber Command.
  Fotos: Commons (catedral y calles de Pasto, Gersonparra11; Santo Domingo Este panoramio; Eisenkot Knesset Archives/Yahav
  Trudler; vacuna US Marine Corps) + Openverse Gaza (1210_c3 Kamal Adwan camp, 1210_c8 Al-Mawasi) + 1129_m1. Openverse 429/504
  casi todo el rato; Commons sí. IG contenedor 18150304057590444 con send_later 21:45 (trig_013jV3VJhTdfkf1vUSmT6FJk).
  10/12 publicado: Instagram https://www.instagram.com/reel/DgxzsvRqgm9/ (21:45 Madrid). YouTube no (suspendido). Trozos de Drive en la papelera.
- 11/12: MATEO (gpMzl7dbkfC9dIxAqQZT, 1 toma, 514 créditos, 69 s) + eleven_scribe_v1. FILTRO: Reel 10/12 (dron en Pasto, ataque
  ligado a un candidato presidencial) 2.884 visitas, 1 compartido, 40 s de media a ~21,5 h → NO pasa, aun con Mateo de vuelta →
  vetado abrir con atentados/drones de contexto político. Apertura: muere Don McLean («American Pie», 81 años; famoso muy conocido,
  regla del 07/12). Luego: México cumple 20 años de guerra contra el narco (+130.000 desaparecidos, RNPDNO), ciclón golpea las
  Maldivas por 1.ª vez en ~150 años (estado de desastre, sin víctimas), Eisenkot jura como primer ministro de Israel (58-50; única
  de política), la RAE tendrá su primera directora (Inés Fernández-Ordóñez). IG 5.606 seguidores.
  Fotos: Commons (McLean 2012, McLean Alan Howard sin usar, Guadalajara «Capital Mundial de los Desaparecidos», glorieta del
  ahuehuete, Eisenkot GPO, fachada RAE, sede R.A.E. 02) + Openverse (McLean York 2015 = 1211_a3, Maldivas 1211_c1/c2) + 1207_k1 Knéset.
  OJO: directo.py y fotos_ov.py elegir NO pueden correr a la vez: el último en escribir pisa fotos/creditos.json (se perdieron
  créditos y hubo que reponerlos).
  IG contenedor 18150403117590444 con send_later 21:45 (trig_011ZJzfiFuTL4orYmy8TCS7J). YouTube sigue suspendido.
  11/12 publicado: Instagram https://www.instagram.com/reel/Dg0X1o-RF5O/ (21:45 Madrid). YouTube no (suspendido). Trozos de Drive en la papelera.

- 12/12: Mateo + scribe. Barič (Serbia) 11 muertos/+1.700 heridos, ~9 M peregrinos en Guadalupe, ataque a mezquita en Milwaukee,
  vuelve Puigdemont, final River–Central. IG contenedor 18150512365590444.
  12/12 publicado: Instagram https://www.instagram.com/reel/Dg28UNozS0k/ (20:45:34Z). YouTube no (suspendido). Trozos de Drive en la papelera.
  Fotos 12/12: 1212_a1/a2 Belgrado, b1/b2 Guadalupe, c1/c2 Milwaukee, d1/d2 Puigdemont, e1 bandera River, e2 Estadio Único La Plata.
- 13/12: EL CONTENEDOR SE REINICIÓ: proyecto restaurado del tgz de Drive (19/11) + secciones 20/11-12/12 de CLAUDE.md recuperadas
  del historial. mapa/: `npm pack world-atlas@2.0.2` y descomprimir en mapa/package. Las fotos antiguas NO están en disco.
  13/12: MATEO (1 toma, 454 créditos, 61,5 s) + scribe. FILTRO: Reel 12/12 (explosión en Serbia) 7.862 visitas pero 1 compartido
  (<5) → NO pasa → vetado abrir con una explosión/accidente lejano. Sin famoso ni catástrofe latinoamericana confirmados hoy:
  apertura con Colombia (6 soldados muertos por drones en Ábrego/Catatumbo, tragedia latinoamericana con víctimas). Luego Serbia
  sube a 13 muertos, Italia 3-1 España final sub-17, Sánchez-Feijóo lunes en La Moncloa (traspaso de poderes; única de política),
  River campeón del Clausura (penaltis ante Central). Bélgica descartada (la dimisión de De Wever era del 02/11).
  Fotos: Commons (Moncloa, Feijóo CC0, Faro del Catatumbo, Monumental de Vigorelli) + Openverse (dron 1213_j1, Belgrado d5/d2,
  Doha e1, estadio f1, bandera River b1). Openverse dio 429 casi todo el rato: búsquedas en bucle con reintentos de 45 s.
  IG contenedor 18150623422590444 con send_later 21:45 (trig_01BQamDURFMJG31xDn4UuiEj). YouTube sigue suspendido.
  13/12 publicado: Instagram https://www.instagram.com/reel/Dg5h_POK9uC/ (20:45:34Z). YouTube no (suspendido). Trozos de Drive en la papelera. Código nuevo en Drive: minutomundo_codigo.tgz (1kMhWJN4ljM2YWMHvJGkusxA12rxiQf9Q); el del 19/11 renombrado a minutomundo_codigo_antiguo_1119.tgz.
- 14/12: MATEO (1 toma, 467 créditos, 60,6 s) + scribe. FILTRO: Reel 13/12 (Colombia, drones contra soldados) 10.879 visitas,
  11 compartidos, 14 guardados, 38 s de media → pasa. IG 6.134 seguidores. Apertura: terremoto en Gansu (China), al menos 62
  muertos y rescate entre la nieve a -3 °C (catástrofe con víctimas de hoy; cambia de tipo respecto a Colombia). Luego: masacre
  en una fiesta en Padilla (Cauca, 13 muertos, 22 heridos), muere Pasqual Maragall (85), Irán ataca con drones la base de Ali
  Al Salem en Kuwait antes del G20 de Miami (única de política/militar), Cruz Azul bicampeón (5-4 en penaltis ante Chivas).
  Fotos: Commons (Huining panoramio ×2, Maragall 2010 recortada, Estadi Olímpic, Kuwait Towers ×2, Akron ×2, atardecer en
  Popayán) + Openverse (chiva «Mañanero del Macizo Colombiano» 1214_c1). Openverse vacío para Gansu y Cauca; «Popayan» solo da
  personas sin identificar (descartado). La foto oficial de Maragall en Commons solo mide 225 px: usar «Pasqual Maragall 2010 (cropped)».
  IG contenedor 18150720916590444 con send_later 21:45 (trig_01DAiD7oAxvYN9eYiBLYgYYd). YouTube sigue suspendido.
  14/12 publicado: Instagram https://www.instagram.com/reel/Dg8HFz_oP9N/ (20:45:39Z). YouTube no (suspendido). Trozos de Drive en la papelera.
- 15/12: MATEO (1 toma, 473 créditos, 61,3 s) + scribe. FILTRO: Reel 14/12 (terremoto de Gansu) 13.824 visitas, 10 compartidos,
  20 guardados, 43 s de media → pasa. IG 6.602 seguidores (+468, el mejor salto en semanas). Apertura: explosión en la mina
  Chinakuri 3 (Bengala Occidental, India), al menos 50 mineros atrapados y más de 36 h sin contacto (catástrofe con rescate en
  curso hoy). Luego: muere el cacique Raoni (94 años; famoso + Latinoamérica), un mapache suelto mata a una bebé de 4 meses en una
  guardería de Avon Park (Florida), Colombia rompe relaciones con Cuba y Nicaragua (única de política), ciberataque a Redsys
  (hasta 500.000 tarjetas, los bancos bloquean algunas; «te toca» en España).
  Descartados: «El Seras» asesinado en directo en Irapuato (domingo 13/12, >24 h), choque de Sharjah (era de 1997, salió en una
  efeméride), Kitchen (Fernández Díaz 12 años; habría sido la 2.ª de política), tregua navideña rusa.
  Fotos: Commons (Raoni 2013 y 2010, mapache «Raccoon (Procyon lotor) 2» y Central Park, Casa de Nariño ×2, templo en mina de
  Raniganj) + Openverse (mina de ECL en Asansol 1215_a2, tarjetas en cartera 1215_f1, candado en tableta 1215_f2).
  Openverse y Commons dieron 429 los primeros minutos; luego fueron.
  IG contenedor 18150826246590444 con send_later 21:45 (trig_01LaUgFnUNzpR6trinj91kBG). YouTube sigue suspendido.
  15/12 publicado: Instagram https://www.instagram.com/reel/Dg-qwWQBz9W/ (20:45:32Z). YouTube no (suspendido). Trozos de Drive en la papelera.
- 16/12: MATEO (1 toma, 493 créditos, 64,7 s) + scribe. FILTRO: Reel 15/12 (mina de Chinakuri) 31.922 visitas, 63 compartidos,
  53 guardados, 43,3 s de media → pasa de sobra (el mejor desde el 13/11: rescate en curso con mineros atrapados). IG 8.015 seguidores
  (+1.400 en un día). Apertura: dron con explosivos sobre las fiestas de Inzá (Cauca), al menos 69 heridos casi todos jóvenes
  (catástrofe LatAm con víctimas de hoy; no es atentado ligado a un candidato como el del 10/12). Luego: India 18 mineros muertos y
  decenas atrapados (seguimiento de la apertura de ayer), Pike River: detenido en el extranjero 16 años después (29 cargos de
  homicidio), capilla ardiente de Maragall en el Palau de la Generalitat (fotos CC0 de HOY en Commons), pensiones +3,5 % (mínimas
  hasta 14 %; aprobado el 15/12, «te toca»). Sin política dura.
  Descartados: indulto de Delcy (14/12, >24 h), Yemen/Saada (sin 2.ª fuente), canje Rusia-Ucrania 500 (no confirmado), Baleares
  8.000 migrantes (sin confirmar), Chile sube tipos (sin confirmar), El Salvador Mundial de fútbol playa (solo candidatura).
  Fotos: Commons (calle de San Andrés de Pisimbalá y panorámica de Inzá; memorial de Pike River 1216_e4; bandera a media asta en el
  Beehive 1216_e1; capilla ardiente 1216_g1/g2; mina a cielo abierto de Jharkhand 1216_c3) + Openverse (mina con lago 1216_c2,
  euros 1216_i1/i2). OJO: 1216_c1 resultó ser la MISMA foto de Flickr que 1215_a2 (ECL Asansol, perro sobre carbón): compara también
  el título/página en creditos.json, no solo el id. 1216_e2 (acampada Stand With Pike) descartada: personas sin identificar.
  IG contenedor 18150933898590444 con send_later 21:45 (trig_01X8Dh8tBYq6ehg8sCZivQdE). YouTube sigue suspendido.
  16/12 publicado: Instagram https://www.instagram.com/reel/DhBQQWxhVO-/ (20:45:41Z). YouTube no (suspendido). Trozos de Drive en la papelera.

## ZONA SEGURA (petición del propietario, 17/12: «se ve como zoomeado, que quepa en el tamaño del móvil»)
- Causa: en móviles altos (19,5:9) Instagram amplía el vídeo 9:16 y recorta ~50 px por lado; arriba van la barra de estado y los
  iconos, abajo el pie y a la derecha los botones. Se cortaban la fecha («2026»), el borde de los textos y el crédito de la foto.
- Arreglo en render3.py: función safe(): todo el fotograma se reduce al 84 % y se coloca en (86, 150); el borde es el mismo
  fotograma ampliado, desenfocado y oscurecido. El crédito sube a CRED_Y = 1665 (antes 1880, quedaba bajo el pie).
  Copia del render anterior: render3_antes_1217.py. Se aplica desde el 17/12. APROBADO por el propietario el 18/12 («Formato nuevo vale»): es el formato fijo.
- ⚠️ REVERTIDO (propietario, 19/12: «muy pequeño, no me ha gustado; el de antes estaba bien»): desde el 19/12 render3.py vuelve a
  ser el de antes (tamaño completo, sin safe(), crédito en y=1880). La versión con zona segura queda en render3_zona_segura_1217.py:
  NO usarla salvo que el propietario lo pida.
  19/12 00:54Z: código nuevo en Drive minutomundo_codigo.tgz (1nFZ1B2mWzttXqzMw1qpsU5bW2Orl8OKZ, con render3.py de antes + esta nota);
  el del 18/12 renombrado a minutomundo_codigo_antiguo_1218.tgz.
- 17/12: MATEO (1 toma, 523 créditos, 69,6 s) + scribe. FILTRO: Reel 16/12 (dron en Inzá) 16.406 visitas pero 4 compartidos (<5)
  → NO pasa → vetado otra vez abrir con drones/atentados. Apertura: alud de lodo en Ascensión (Huancavelica, Perú), 13 muertos.
  Luego: Chinakuri 33 muertos, la Cámara de EE. UU. anula el veto de Trump a los archivos de Epstein (415-5; única de política),
  goleta Tom Boy (1880) hallada intacta en el lago Superior, vuelve el AVE Madrid-Andalucía tras Urda (60 % de trenes).
  Primer vídeo con la ZONA SEGURA. Fotos: Commons (Seccsachaca y Casa de la Memoria de Huancavelica, mina de Bengala Occidental,
  GEVRA dumpers, Capitolio con árbol de Navidad y cerezos, faro de Marquette ×2, AVE en Atocha y en Abdalajís).
  ⚠️ NO SE PUBLICÓ: tras subir los trozos a Drive (18:27Z) el proceso de la sesión se reinició y no volvió hasta el 18/12 a las 09:40Z;
  el contenedor de IG no llegó a crearse. No se publica al día siguiente (noticias caducadas). Trozos y portada en la papelera.
  LECCIÓN: crear el contenedor de IG y el send_later EN CUANTO esté el vídeo, antes de cualquier otra cosa. El workbench pierde
  las variables si se reinicia: la celda del contenedor debe volver a subir (o recibir) el s3key en la misma celda.
  18/12 09:42Z: código nuevo en Drive minutomundo_codigo.tgz (1Tli_qc3KqkoPeyiaulji6BviArByCnFD, con render3.py de la zona segura);
  el del 13/12 renombrado a minutomundo_codigo_antiguo_1213.tgz. El tgz ya no incluye otros .tgz ni mapa/world-atlas (npm pack al restaurar).
- 18/12: MATEO (1 toma, 529 créditos, 68,6 s) + scribe. FILTRO: el 17/12 no se publicó; el último Reel (16/12, dron en Inzá) va por
  16.654 visitas, 4 compartidos, 22 guardados, 46,7 s → sigue vetado abrir con drones/atentados. IG 8.470 seguidores.
  Apertura: el alud de Ascensión (Huancavelica) sube a al menos 19 muertos (RPP 19; Noticias SIN/COER 21; se dijo «al menos 19») y más
  de una docena de desaparecidos (catástrofe LatAm; el público no lo vio ayer). Luego: naufragio en Lampedusa (14 muertos, 6 niños,
  32 rescatados; ANSA, Vatican News), terremoto 7,2 frente a Hokkaido sin tsunami ni víctimas (AFP, ABC), anulan la condena de
  Richard Allen por el crimen de Delphi (AP, NBC), investidura de Feijóo entre el 15 y el 20 de enero según Rollán (única de política).
  Descartados: derrumbe en São Paulo (3 muertos, 1 familia; habría sido la 6.ª), Nvidia/Huang, sarampión en Indiana, Epstein (era del 17).
  España floja hoy: sin sucesos nacionales fuertes en las búsquedas.
  Openverse dio 429 en todo; Commons con cat.py + directo.py bien. OJO: «Nemuro 20170907201649» era un PLATO DE COMIDA → revisar
  siempre la hoja a ojo. Fotos: 1217_a2/a3 (no publicadas el 17), Lampedusa (Gregale cliffs, Cala Uccello), cabo Ochiishi con
  ciervos + hielo a la deriva de Hokkaido, centro de Delphi + canal Wabash-Erie, Senado (Albert galiza) + 1213_h1 Feijóo.
  IG contenedor 18151132516590444 creado a las 18:29Z, NADA MÁS terminar el vídeo; send_later 21:45 (trig_01BfRjuTt8SpHrDKJ9GRko3F).
  18/12 publicado: Instagram https://www.instagram.com/reel/DhGZjOqhQzA/ (20:46:07Z). YouTube no (suspendido). Trozos de Drive en la papelera.
- 19/12: MATEO (1 toma, 551 créditos, 75,7 s) + scribe. VUELVE EL TAMAÑO COMPLETO (render3.py de antes, sin zona segura). FILTRO: Reel 18/12
  (alud de Huancavelica) 26.861 visitas, 24 compartidos, 39 guardados, 45,8 s → pasa (2.º mejor desde el 13/11). IG 9.230 seguidores (+760).
  Apertura: El Niño en Ecuador (11 muertos y 12 desaparecidos el viernes, sobre todo San Vicente, Manabí; AFP/EFE) y Paraguay (24 muertos,
  +30.000 familias evacuadas; EFE/El Comercio) → catástrofe LatAm. Luego: madres buscadoras hallan 16 cuerpos en fosas de Mazatlán en 3 días
  (El Informador, Quadratín), Lampedusa sube a 19 muertos, 9 niños, uno con camiseta «Hope» (EFE, ANSA), León XIV recibe a Juan Carlos I
  (primera audiencia con un papa desde 2014; Infobae, The Objective), foto olvidada del funeral de Van Gogh hallada en Basilea (EFE, Artdaily).
  Sin política. Descartados: explosivos a YPF (Milei; 17-18/12, política), Houthis en Jazán (militar), cascos azules nepalíes (militar),
  globos con tabaco contra un Ryanair en Kaunas, desempleo 8,3 % en Argentina.
  Fotos: Commons con cat.py + directo.py (inundaciones de Paraguay panoramio ×2, catedral y malecón de Mazatlán, puerto y ferry de Lampedusa,
  Juan Carlos 2019 recortada, plaza de San Pedro, tumbas de Vincent y Theo + Auberge Ravoux). Openverse 429.
  ⚠️ OJO: directo.py reescribe fotos/creditos.json al terminar cada foto con lo que leyó AL ARRANCAR: no edites creditos.json mientras corre
  (se perdieron los autores y hubo que reponerlos y repetir historias y render). video_file en INSTAGRAM_POST_IG_USER_MEDIA tiene que ser un
  dict {"s3key","name","mimetype"}, no el s3key suelto.
  IG contenedor 18151224994590444 creado a las 18:30Z; send_later 21:45 (trig_013H3278xkz7QtjT7WPf3JfL).
  19/12 publicado: Instagram https://www.instagram.com/reel/DhI-ilQA5vH/ (20:47:49Z). YouTube no (suspendido). Trozos de Drive en la papelera.
- 20/12: MATEO (1 toma, 486 créditos, 69 s) + scribe. FILTRO: Reel 19/12 (El Niño en Ecuador y Paraguay) 20.018 visitas, 12 compartidos,
  23 guardados, 45,6 s → pasa. Reel 18/12 27.126 / 24 comp. IG 9.529 seguidores. Apertura: masacre de Quinchía (Risaralda, Colombia),
  8 jóvenes de 18-23 años muertos y 7 heridos en la vereda Irra, la n.º 122 del año según Indepaz (Semana, Vanguardia, El Universal CO).
  Luego: borrasca Diane, ola de 12,67 m en la boya de Gijón, 272 incidencias en Asturias, rachas de 156 km/h en el País Vasco (COPE, El Español);
  Jordania ahorca a 9 condenados por terrorismo, la mayor ejecución desde 2017 (AFP, RT); 2.º ataque ucraniano al puente de Crimea en <3 días,
  trenes suspendidos (Infobae, eldiario.es; mapa sin país); Starship Flight 16 intenta esta noche atrapar las dos etapas por 1.ª vez, «si el
  tiempo lo permite» (Space.com, Teslarati; el resultado no se sabe antes de publicar). Sin política dura; falta una 2.ª noticia LatAm humana
  (no apareció ninguna confirmada de hoy).
  Descartados: incendio del hospital de Volgogrado (>24 h), tregua navideña rusa (14/12), Ruta 9 Argentina (18/12), túnel de Fujian (05/12).
  Fotos: Commons con cat.py/srch.py + directo.py (Cerro Batero y río Cauca en Quinchía, El Musel y puerto de Gijón, Amán y ciudadela, puente
  de Kerch ×2, Starship booster catch de Steve Jurvetson + torre de Jenny Hautmann). directo.py con `timeout 400` se cortó a la mitad: lánzalo en
  segundo plano sin timeout corto (se salta las ya bajadas). srch.py (scratchpad) = búsqueda generator=search en Commons, va mejor que categorías.
  IG contenedor 18151325875590444 creado a las 18:37Z; send_later 21:45 (trig_01YG8qCPzBT7QTrLpAvckMH8). YouTube sigue suspendido.
  20/12 publicado: Instagram https://www.instagram.com/reel/DhLkGWBP-lr/ (20:50:40Z; el worker se reinició y se publicó 5 min tarde). YouTube no (suspendido). Trozos de Drive en la papelera.
- 21/12: ⚠️ NO SE PUBLICÓ. La rutina saltó a las 18:12Z y leí las estadísticas, pero el worker de la sesión se reinició y no volvió hasta el 22/12
  a las 11:56Z. No se publica al día siguiente (noticias caducadas). Stats leídas el 21/12 a las 18:13Z: Reel 20/12 (masacre de Quinchía, apertura
  con masacre LatAm) 61.144 visitas, 45.180 de alcance, 53 compartidos, 91 guardados, 46,7 s de media → EL MEJOR desde el 13/11. Reel 19/12 20.878/13;
  18/12 27.298/24. IG 11.870 seguidores (+2.300 en un día). Para el 22/12: la apertura de masacre/catástrofe LatAm con víctimas de hoy funciona muy bien.
- 22/12: MATEO FALLÓ: creative_generate_speech dio 3 veces «Query rejected by admin query settings… code 411 QueryRejectedBySettings» (error del
  servidor de ElevenLabs, no de créditos) → BRIAN (brian.py, 78,6 s de vídeo). edge-tts no estaba instalado tras el reinicio: `pip install edge-tts`.
  FILTRO: Reel 20/12 (Quinchía) 61.217 visitas, 53 compartidos, 90 guardados, 46,6 s → pasa. IG 11.870 seguidores.
  Apertura: huaico en San Gabán (Carabaya, Puno, Perú) arrastra vehículos y dos buses en la Interoceánica Sur, al menos 23 muertos (5 niños)
  y decenas de heridos (RPP, Correo, El Peruano, Infobae). Luego: ataque al campamento de desplazados de Bani al Harith (Saná, 19 muertos, 12 niños;
  EFE, Reuters), México pide explicaciones por otro mexicano muerto bajo custodia de ICE en Tennessee, «19 desde 2025» (La Jornada, Eje Central;
  única de política), Gordo 11.076 en Aranda de Duero (400.000 €/décimo; Telecinco, Mediaset), Starship Flight 16: torre atrapa el booster y hoy
  intenta la nave (Engadget, TNW). Descartados: muerte de Frankie Valli (sin confirmar), sismo Venezuela (junio), Ecuador El Niño (datos del 20),
  Doble Cero (1 fuente), bus en Delhi, ataques en Arauca (1 fuente).
  Fotos: Commons con directo.py (429 constantes, ~1 foto/min, hubo que relanzarlo): puente Lechemayo y cartel Interoceánica (Amazonía Puno - Madre
  de Dios, CC BY 2.0), Old Sana'a skyline + Bab al-Yemen (Jialiang Gao), Knoxville ×2, Ayuntamiento y Santa María la Real de Aranda, Starship ×2.
  Descartadas por personas sin identificar en primer plano: 1222_b2 (calle de Saná) y 1222_d1 (Wikiencuentro, grupo). Openverse 429 todo el rato.
  IG contenedor 18151525297590444 creado a las 18:57Z; send_later 21:45 (trig_01Bt821JyrTMQpFXhgdGfVbH). YouTube sigue suspendido.
  22/12 publicado: Instagram https://www.instagram.com/reel/DhQwAXzvv36/ (20:53:26Z; el worker se reinició y se publicó 8 min tarde). YouTube no (suspendido). Trozos de Drive en la papelera.
- 23/12: MATEO vuelve a ir (1 toma, 495 créditos, 67,3 s) + scribe. FILTRO: Reel 22/12 (huaico en Puno, catástrofe con vehículos) 15.729 visitas,
  2 compartidos (<5), 18 guardados, 52,7 s de media (el mejor tiempo medio) → NO pasa → vetado abrir con catástrofe natural/accidente de tráfico.
  IG 12.145 seguidores. Apertura: muere Clint Eastwood a los 96 (famoso muy conocido; CBS News, El Español, La Nación, Milenio; murió el 22/12 en
  Carmel). Luego: Rusia bombardea Zaporiyia y Kiev horas antes de la tregua de Navidad, al menos 10 muertos, una madre de 34 y sus hijas de 11 y 13
  (EFE, AFP); choque frontal de autobuses en la Veracruz-Xalapa, al menos 3 muertos (N+ dice 4) y ~30 heridos (Excélsior, Heraldo, N+); crecida del río
  Paraguay en Formosa, +2.000 familias evacuadas (Infobae 23/12, elDiarioAR); helicóptero antialudes estrellado junto a la Bonaigua, 3 muertos (Infobae,
  Crónica Global, Nevasport). Sin política. Descartados: músico Jonathan Meléndez (era de septiembre), CJNG en Michoacán, ataque paquistaní en Paktika,
  NYT sobre ataques a Cuba (1 fuente), sismo 4,7 en Granada.
  Fotos: Commons con directo.py, 429 casi constantes (~1 foto cada 2-3 min, 4 pasadas): Eastwood 2015 (Gary Harrington, Ejército de EE. UU., DP) y
  2011 (DoD, DP), ayuntamiento de Zaporiyia (Brücke-Osteuropa, DP) + fábricas junto al Dniéper, vista desde un autobús entrando en Xalapa, río Paraguay
  en Formosa, Bonaigua nevada y en verano. Veracruz y Formosa con UNA sola foto (no bajó ninguna más). 1223_b2 descartada (tienda con un hombre).
  Openverse 429 todo el rato. Si Commons está así, prioriza en plan.json las noticias sin foto (directo.py baja en el orden del plan).
  IG contenedor 18151620349590444 creado a las 19:14Z; send_later 21:45 (trig_015DEBTMrCDiQHWdv8sgVGEJ). YouTube sigue suspendido.
  23/12 publicado: Instagram https://www.instagram.com/reel/DhTWu-kqmkr/ (20:47:14Z). YouTube no (suspendido). Trozos de Drive en la papelera.
- 24/12: MATEO (1 toma, 502 créditos, 68,6 s) + scribe. FILTRO: Reel 23/12 (muerte de Clint Eastwood, famoso) 38.720 visitas, 42 compartidos,
  62 guardados, 47,4 s → pasa (los famosos muy conocidos siguen funcionando). IG 14.012 seguidores (+1.900).
  Apertura: el alud de San Gabán (Puno) sube a 61 muertos, 60 desaparecidos y 59 heridos; >10.000 incomunicados (Indeci vía EFE; RCN, BioBioChile,
  Excélsior). Es la misma tragedia que abrió el 22/12 (entonces 23 muertos): el salto de cifra la hace nueva. Luego: combi de Transportes Tacaná al
  barranco en Unión Juárez (Chiapas), 13 muertos (3 menores) y 9 heridos graves (El Universal, Excélsior, Informador); suicida en un funeral en Bara
  (Khyber, Pakistán), al menos 27 muertos y +50 heridos (Al Jazeera/AFP, Express Tribune); empieza la primera tregua de Navidad de la guerra, 48 h
  hasta el 26 (AP, EFE; única de política); Nochebuena con nieve (cadenas en 16-19 carreteras, casi todas de Huesca) y -5,7 °C en el puerto del Pico
  (EFE vía Infobae, El Debate). España floja otra vez: sin sucesos nacionales fuertes de hoy.
  Descartados: Patrick Stewart (murió en OCTUBRE; un listado de fin de año lo mezclaba), petroleros en Ormuz (era del 14/12), tormenta de Nochebuena
  en EE. UU. (800 cancelaciones; quedó fuera por la regla de España), discurso del rey (a las 21:00, contenido desconocido al producir).
  Fotos: Commons con directo.py (429 a ratos): altiplano de Puno con alpacas («Puno region.jpg»), volcán Tacaná (Eduardo Robles Pacheco, CC BY 2.0)
  y Unión Juárez, Bab-e-Khyber ×2 (Muhammad Imran Saeed CC BY 2.5; la 2.ª lleva una marca de agua pequeña), árbol de Navidad de Kiev 2019 (KressInsel)
  y 2021, mar de nubes en el puerto del Pico. Perú y España con UNA foto: «Nevado Allincapac.jpg» solo mide 960x304 (inservible en vertical) y
  «Ruta interoceánica Brasil-Perú» es la frontera de Acre (lejos de Puno): descartadas. Openverse 429 todo el rato.
  Mapa de la tregua: solo "Ukraine" (con "Russia" el país rojo tapaba medio globo).
  IG contenedor 18151716982590444 creado a las 18:41Z; send_later 21:45 (trig_01SWh8wsu5cgWS9qSBP5fmFY). YouTube sigue suspendido.
  24/12 publicado: Instagram https://www.instagram.com/reel/DhV3xfcT-R3/ (20:45:59Z). YouTube no (suspendido). Trozos de Drive en la papelera.
- 25/12 (Navidad): MATEO (1 toma, 514 créditos, 68,7 s) + scribe. FILTRO: Reel 24/12 (alud de Puno, actualización) 14.653 visitas, 5 compartidos,
  34 guardados, 47,1 s → pasa justo (5 compartidos). Ojo: una actualización de una tragedia ya contada rinde mucho menos que la primera vez
  (22/12: 16.165; 24/12: 14.653) y que un famoso (23/12 Eastwood: 39.286). IG 14.229 seguidores (+217).
  Apertura: estampida en Calabar (Nigeria) por un falso reparto de arroz: 19 muertos (15 mujeres) y 12 heridos (Reuters vía US News, Geo, Infobae).
  Luego: balance de Navidad en R. Dominicana, 9 muertos y 278 afectados (COE vía Diario Libre, 7dias); primer Urbi et Orbi de León XIV (COPE, La Nación,
  Dallas News); ataque ruso con 2 muertos en Donetsk durante la tregua (AP/US News, Infobae); mensaje de Nochebuena del rey con Adamuz y Urda (EFE/El
  Progreso, Telecinco, La Región). Día de Navidad flojo: pocos sucesos grandes en Latinoamérica (solo casos sueltos en Ecatepec, Siuna, Honduras).
  Fotos: Commons con directo.py (OJO: en plan.json el "title" va SIN el prefijo "File:"; con él da 404). Calabar Duke Town (960x540); el «Calabar Banner»
  mide 1280x183 → descartado. Av. 27 de Febrero (Ronny Medina) y Zona Colonial de Santo Domingo; León XIV en el balcón (Pope Leo XIV 2.jpg; «on the
  loggia.jpg» parecía de otro papa → descartada); Kramatorsk nevado (Donetsk); Palacio Real ×2. Nigeria, Vaticano y Ucrania con UNA foto.
  IG contenedor 18151836997590444 creado a las 18:46Z; send_later 21:45 (trig_01XDSEPrcjv1iWqnpNSNx3Ln). YouTube sigue suspendido.
  25/12 publicado: Instagram https://www.instagram.com/reel/DhYdGiMOTwY/ (20:46:06Z). YouTube no (suspendido). Trozos de Drive en la papelera.
- 26/12: MATEO (1 toma, 493 créditos, 68,2 s) + scribe. FILTRO: Reel 25/12 (estampida en Nigeria) 21.719 visitas pero solo 3 compartidos
  → NO pasa (<5 compartidos): hoy vetada la apertura de "tragedia lejana en África/mundo". IG 14.504 seguidores (+275).
  Apertura: catástrofe en LATAM: incendio en la residencia de ancianos Lírio do Campo de Porto Belo (Santa Catarina, Brasil) en la noche de Navidad,
  14 muertos y 7 rescatados (Agência Brasil, NSC Total). Luego: el río Paraguay bate en Asunción el récord de 1983 (9,03 m), 28 muertos y 56.355 en
  albergues (ABC Color, La Nación, El Tiempo); ébola en el Congo supera los 7.000 muertos (7.021), 2.º brote más mortal (AP vía WaPo/PBS, Reuters vía
  Irish Times); Rusia ataca Kiev nada más acabar la tregua, 1 muerto, 13 heridos, +3.000 edificios sin calefacción (AP, Reuters, France 24);
  España: niño de 4 años ahogado en una piscina en Son Carrió, Mallorca (Guardia Civil vía EFE/Infobae; España floja otra vez).
  Descartados: El Niño "200 muertos en Latinoamérica" (balance agregado de EFE, ya cubierto por Paraguay), protestas de Hasina, incendio en Nueva Zelanda.
  Fotos: Commons con directo.py (429 constantes; se cortó a los 400 s y hubo que relanzarlo). Porto Belo ×2 (atardeceres), río Paraguay (Asunción
  skyline solo 500x375 → descartada), unidad de tratamiento del ébola + foto CDC de 1976 (Zaire), Kiev skyline + apagón en Kiev, Sant Llorenç.
  Paraguay y España con UNA foto.
  IG contenedor 18151935529590444 creado a las 18:55Z; send_later 21:45 (trig_01R8mJrb8CDgq8vf1PJVxGe9). YouTube sigue suspendido.
  26/12 publicado: Instagram https://www.instagram.com/reel/DhbC9UGtI8V/ (20:45:58Z). YouTube no (suspendido). Trozos de Drive en la papelera.
- 27/12: MATEO (1 toma, 509 créditos, 71,7 s) + scribe. FILTRO: Reel 26/12 (incendio en la residencia de Porto Belo, catástrofe LatAm) 19.150 visitas,
  12 compartidos, 23 guardados, 41,3 s → pasa. IG 14.973 seguidores (+469).
  Apertura: catástrofe en LATAM: naufraga frente a Esmeraldas (Ecuador) una lancha con familias que viajaban por mar para esquivar los deslaves,
  6 muertos y 3 desaparecidos (una adolescente de 13); los deslizamientos ya dejan 18 muertos en la provincia (El Universo, El Comercio, Extra, AP).
  Luego: ola de calor en Tarija (Bolivia), 13 muertos en Bermejo y Villa Montes, 44,3 °C (Sedes vía Unitel, La Razón, ABI); estampida a las puertas
  del estadio militar de Yaundé antes del concierto de Tiakola, 21 muertos (EFE/Infobae, El Comercio); Israel mata cerca de Beirut al jefe militar de
  Hezbolá, su ataque más cercano a la capital desde junio (Al Jazeera, NPR, Times of Israel; única de política/militar); España: la sede y la app de la
  DGT siguen caídas 6 días tras un ciberataque, plazos congelados (Xataka, El Español).
  Descartados: maniobras Cuba-EE. UU. (del 22/12), paseo espacial de la NASA, funeral en Pakistán (antiguo), balance agregado de El Niño.
  Fotos: Commons con directo.py (timeout 900; 429 constantes): Esmeraldas ×2, puente sobre el Pilcomayo e iglesia de Villa Montes, entrada de la
  Universidad de Yaundé I, Beirut skyline (Vyacheslav Argenberg), sede de la DGT (Zarateman, CC0). Camerún, Líbano y España con UNA foto.
  Créditos sin autor verificado: render2.credit_text ya no deja «Foto:  ·» vacío cuando falta el autor (omite los campos vacíos).
  IG contenedor 18152039776590444 creado a las 19:13Z; send_later 21:45 (trig_01PsxFw14p9GxSPXZkHoAaKT). YouTube sigue suspendido.
  27/12 publicado: Instagram https://www.instagram.com/reel/DhdpvaEhH_y/ (21:29:27Z; el worker se reinició a la hora de publicar y salió 44 min tarde). YouTube no (suspendido). Trozos de Drive en la papelera.
- 28/12: MATEO (1 toma, 539 créditos, 71,2 s) + scribe. FILTRO: Reel 27/12 (naufragio en Esmeraldas, catástrofe LatAm; publicado 44 min tarde, 21:29Z,
  por un reinicio del worker) 34.278 visitas, 60 compartidos, 59 guardados, 47,3 s → pasa de sobra (el 3.er mejor desde el 13/11; publicarlo tarde no lo hundió).
  IG 15.980 seguidores (+1.007).
  EXCEPCIÓN A LA REGLA «nunca militar de apertura»: hoy EE. UU. bombardeó instalaciones militares del puerto de La Habana (Trump: misiles y drones;
  Díaz-Canel: «limitado pero injustificado», 1 herido; AP/PBS, Al Jazeera, CBS, CNBC, El Universal, Milenio). Es LA noticia del día para un público
  ~90 % latinoamericano y no hubo ninguna catástrofe LatAm nueva confirmada. Mirar mañana si una apertura geopolítica tan grande rinde como una tragedia.
  Luego: reacciones (Sheinbaum rechaza, De la Espriella aplaude, Díaz-Canel convoca protesta; Milenio, Libertad Digital, El Universal); 3.ª estampida
  navideña en Nigeria, Ebonyi, 12 muertos y 26 heridos (AP vía CTV, Dawn, Gulf News); bombardeo de un mercado mayorista en Yemen, 12 muertos y 40 heridos
  (AP vía US News, KSAT); el rey empieza la ronda de consultas para la investidura (elDiario.es, Infobae agenda). Hoy hubo 3 de política/militar (Cuba ×2
  y consultas): no había nada mejor confirmado en España ni en Latinoamérica.
  Descartados: alud de Puno 73 muertos (cifra del 25/12), choque de Mina NL (era de dic. 2025), Chad 56 soldados (sin confirmar), Gaza 75.000 (sin
  confirmar), cuásar más lejano (24/11), Esparza Luri y montañero del Veleta (1 fuente).
  Fotos: Commons con directo.py: puerto de La Habana ×2, Zócalo con bandera, Abakaliki con el cerro Azugwu, Taiz (Mussaffar), plano antiguo de la Zarzuela
  (Juan Gómez de Mora, DP; el «Fachada principal» bajó como ese dibujo) + 1213_h1 Feijóo. 1228_c2 (molino de arroz con mujeres) descartada.
  Historia 1: un titular de 5 líneas tapaba el dato y las fuentes → acortado a «EE. UU. bombardea el puerto de La Habana». Titulares de ≤ 45 caracteres.
  IG contenedor 18152129941590444 creado a las 18:38Z; send_later 21:45 (trig_01F6jm6nfRrhZtY9mQuoftjo). YouTube sigue suspendido.
  28/12 publicado: Instagram https://www.instagram.com/reel/DhgKkhdtbTu/ (21:20:44Z; el worker se reinició otra vez justo a la hora de publicar: 35 min tarde, 2.º día seguido). YouTube no (suspendido). Trozos de Drive en la papelera.
- 29/12: MATEO (1 toma, 503 créditos, 69 s) + scribe. FILTRO: Reel 28/12 (ataque de EE. UU. a Cuba, apertura geopolítica; publicado 35 min tarde)
  8.913 visitas, 6 compartidos, 11 guardados, 41,2 s a ~23 h → pasa justo, pero rinde 4 veces menos que las catástrofes LatAm (27/12: 34.591).
  CONCLUSIÓN: la excepción geopolítica del 28/12 NO funcionó: vuelve la regla (nada militar/político de apertura). IG 16.121 seguidores (+141).
  Apertura: «lunes negro» en Sinaloa, 18 asesinatos en un día, 12 en Mazatlán, 5 mujeres (Infobae, Zócalo, Luz Noticias, Plaza de Armas; Línea
  Directa dice 17) → crimen organizado LatAm. Luego: atacan a balazos a un grupo norteño tras un concierto en Villanueva (Zacatecas), 1 músico muerto
  (Infobae, Heraldo de México); Caminando Fronteras: 5.735 muertos o desaparecidos rumbo a España en 2026, 510 menores (Telecinco, Qué, El Boletín,
  Noticias SIN); drones rusos matan a 7 civiles en Járkov y Sumi, 4 en dos coches (Reuters, Kyiv Independent, UNITED24; única militar); Bolivia:
  El Niño, 13 muertos por calor (AFP vía Emol, Euronews) y 9 por riadas en el norte de La Paz (24horas, eju.tv). Bolivia es de 26-27/12: el día no dio más.
  Descartados: Camerún/Tiakola (ya contado el 27/12), Yemen 28 muertos (sin confirmar), embajada de España en Cuba (sin 2.ª fuente), tiroteo en
  templo sij de California (sin confirmar), Gaza niña de 10 (1 fuente), Perú 3.500 muertos en carretera (sin confirmar), Shanghái 10 M turistas (02/12).
  Fotos: Openverse 429 al lanzar 5 búsquedas en paralelo (lanzarlas DE UNA EN UNA). Commons con directo.py + reintento solo de las fallidas (plan.json
  temporal con esas 5 y luego restaurado): malecón y panorámica de Mazatlán, parroquia de Villanueva + La Quemada, puerto de La Restinga (El Hierro),
  restos de dron en el óblast de Járkov (desminador), río La Paz. España, Ucrania y Bolivia con UNA foto (c2 y e2 fallaron).
  IG contenedor 18152216203590444 creado a las ~19:03Z; send_later 21:45 (trig_01298pPSQrcnnozfEVVn7BQu). YouTube sigue suspendido.
  29/12 publicado: Instagram https://www.instagram.com/reel/DhiyTrUB69h/ (20:45:57Z, a su hora). YouTube no (suspendido). Trozos de Drive en la papelera.
- 30/12: MATEO (1 toma, 553 créditos, 72,5 s) + scribe. FILTRO: Reel 29/12 (lunes negro en Sinaloa, crimen organizado LatAm) 25.987 visitas,
  18.657 de alcance, 23 compartidos, 37 guardados, 45,3 s → pasa. 28/12 (Cuba) 9.094/6; 27/12 34.671/60. IG 16.543 seguidores (+422).
  Apertura: muere Diógenes, portero del Santos (25), en un accidente de lancha en Búzios junto a su madre y su hijo de 11 meses (Metrópoles,
  CNN Brasil, Lance!, ESPN; famoso + LatAm). Luego: Sinaloa 31 asesinatos en 42 h, 11 mujeres y 3 niñas, Sheinbaum manda más militares a Mazatlán
  (Infobae, Revista Espejo, Viva la Noticia); Pablo Lyle sale de prisión en Florida, ICE/caso migratorio abierto (Radio Fórmula, AM, Infobae);
  Leverkusen-Alkenrath 8 muertos (una niña de 7) en el derrumbe tras una explosión, investigan a un vecino de 56 (t-online, ingenieur.de);
  España: detenido en Barcelona el presunto autor del ciberataque a la DGT, 21 años, prisión provisional (elDiario.es, El Debate, motor.es).
  Sin política. Descartados: explosión de pirotecnia en la GAM (era del 23/12 y 1 muerto, no 4), Apodaca (marzo), ELN drones (sin fecha de hoy),
  Camerún Darak (26/12), alud de Puno 79 (27/12), El Niño en Ecuador (cifras del 26/12), luz 120 € (sin confirmar), papa/Cuba (fechas mezcladas).
  Fotos: Commons con directo.py (429 a ratos, 3 pasadas): Praia Brava de Búzios, Vila Belmiro, catedral de Culiacán ×2, Miami desde Biscayne,
  Rathaus de Leverkusen, Jefatura de Tráfico de Pontevedra. OJO: mi primer plan repetía el malecón y la panorámica de Mazatlán (1229_a1/a2) y la
  sede de la DGT (1227_e1): mira SIEMPRE plan.json de los 3 días antes de pedir fotos. Descartadas: «Alkenrath.jpg» (una feria, no pega con una
  tragedia) y «Miami skyline from west 20100630» (no parecía Miami). Leverkusen, Miami y España con UNA foto.
  IG contenedor 18152316355590444 creado a las 18:54Z; send_later 21:45 (trig_01SqLcYTWGoqtf6wJtewszhm). YouTube sigue suspendido.
  30/12 publicado: Instagram https://www.instagram.com/reel/DhlV_DYhsuG/ (20:45:56Z, a su hora). YouTube no (suspendido). Trozos de Drive en la papelera.
- 31/12 (Nochevieja): MATEO (1 toma, 512 créditos, 68,1 s) + scribe. FILTRO: Reel 30/12 (muerte de Diógenes, portero del Santos; famoso + LatAm)
  32.525 visitas, 23.382 de alcance, 16 compartidos, 48 guardados, 52,3 s de media → pasa (el mejor tiempo medio hasta ahora). 29/12 26.203/23;
  28/12 9.148/6. IG 17.509 seguidores (+966).
  Apertura: alud de nieve sepulta la aldea de Gund Gul Sheikh, valle de Gurez (Bandipora, Cachemira), >65 muertos (41 cuerpos recuperados, 25
  desaparecidos), aislada una semana por la mayor nevada en décadas (EFE/Infobae, CNN, UPI). Mapa con "paises": [] (territorio en disputa).
  Luego: Piura (Perú), la quebrada Río Seco arrastra una miniván de la ruta Huancabamba en Buenos Aires (Morropón), 5 rescatados y al menos
  5 desaparecidos (Andina, RPP, La República, Infobae); Turquía, autobús turístico Diyarbakır→Tiflis cae por un barranco helado en la
  Erzurum–Tortum, 23 muertos y 25 heridos, dos chicas de 14 y 15 (NBC, RTÉ, Gulf News); Santiago abre la Puerta Santa (Año Santo 2027, el
  próximo en 2032; El Debate, Infovaticana, El Español); Kiribati y Sídney entran en 2027, 12 min de fuegos (El Tiempo, Informador, Minuto30).
  Sin política. Cierre con «Feliz año nuevo». Descartados (1 fuente o sin confirmar): El Hierro 155 migrantes, niña gitana en Hungría, tráiler
  en Chiapas, niño de Nueva York, Kursk 21 muertos (militar), canje de presos (las cifras no cuadraban).
  Fotos: Commons con directo.py (429 a ratos): Gurez Valley 04 (Journo Mohsin) + Habba Khatoon, río Chira crecido, D950 Erzurum-Artvin +
  Erzurum, Puerta Santa (Filpo Cabana), Sídney 2025 y 2008. Fallaron el puente Bolognesi (Piura) y la Puerta Santa de Flickr: Perú y España con UNA foto.
  IG contenedor 18152423866590444 creado a las 18:30Z; send_later 21:45 (trig_01TZTfzaNHR9EprZhpkUEr2q). YouTube sigue suspendido.
  31/12 publicado: Instagram https://www.instagram.com/reel/Dhn4AGFhs5-/ (20:45:44Z, a su hora). YouTube no (suspendido). Trozos de Drive en la papelera.
- 01/01/2027: MATEO (1 toma, 1.063 créditos — se acabó el descuento del 50 % del conector —, 71 s) + scribe. FILTRO: Reel 31/12 (alud de Gurez)
  26.845 visitas, 19.574 de alcance, 23 compartidos, 46 guardados, 40,5 s → pasa. 30/12 32.858/16; 29/12 26.259/23. IG 17.917 seguidores (+408).
  ⚠️ CORRECCIÓN: la cifra del 31/12 («más de 65 muertos») mezclaba muertos y desaparecidos: el 01/01 iban 41 cuerpos recuperados y ~13 atrapados
  en dos aldeas (Deccan Herald, ANI, Oneindia). Con cifras de rescates en curso, decir «al menos N muertos» (cuerpos) + «N desaparecidos».
  Apertura: Año Nuevo trágico en LATAM: explosión de pirotecnia en São Bernardo do Campo (Gran São Paulo) mata a un padre (60, PM retirado), su hijo
  (30) y su yerno (33); una cámara lo grabó (Metrópoles, A Tarde, Diario de Pernambuco, Cruzeiro FM). Luego: coche bomba (NPR con 20-30 lanzadores)
  contra el Batallón García Rovira de Pamplona (Norte de Santander), atribuido al ELN, mata a una niña de 10 y una mujer de 80 (Infobae, Teleantioquia,
  Pulzo, Metropolitano); muere Arthur Sales (24), delantero brasileño del Mamelodi Sundowns, tras un golpe en la cabeza entrenando el 19/12 (ESPN, CNN
  Brasil, Placar, Terra); Reino Unido: desde hoy prohibido de por vida vender tabaco a los nacidos desde el 1/1/2009 (Reuters, gov.uk, Newshub);
  España: Vera (Majadahonda) y Aitana Alejandra (Clínico de Valencia), primeras bebés de 2027 (Telecinco, Público, El Plural). Sin política.
  Descartados: Leo Dan (murió el 01/01/2025: un «efemérides» lo coló como de hoy), Louie Pérez de Los Lobos (bulo, sigue vivo), Storm Éric en
  Francia (sin confirmar), tiroteos de Año Nuevo en EE. UU. (sueltos), Soweto (31/12).
  Fotos: Commons con directo.py (429 constantes, 3 pasadas): panorámica de São Bernardo, Pamplona (Colombia) panorámica, Loftus Versfeld ×2
  (estadio de los Sundowns), paquete británico «UK DUTY PAID» (Cig.packet.750pix), recién nacido (Bonnie Gruenberg) + Danderyd. Brasil, Colombia y
  Reino Unido con UNA foto. 0101_a2 descartada: era Dilma Rousseff con gente (el título no lo decía). Openverse 429 todo el rato. Había un gráfico de
  reserva (0101_g1) que al final no hizo falta.
  IG contenedor 18152551792590444 creado a las 18:48Z; send_later 21:45 (trig_01KptY1dPJwXrv4t8APK5UWr). YouTube sigue suspendido.
  01/01 publicado: Instagram https://www.instagram.com/reel/Dhqe34xKLHG/ (20:45:52Z, a su hora). YouTube no (suspendido). Trozos de Drive en la papelera.
