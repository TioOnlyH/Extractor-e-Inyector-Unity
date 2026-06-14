# Unity Translation Toolkit

Una suite de herramientas automatizada para la extracción e inyección nativa de textos en juegos creados con Unity. Diseñada para trabajar de forma sencilla con carpetas de entrada y salida, sin necesidad de usar la consola de comandos manualmente.

## 🚀 Uso Rápido

El toolkit funciona a través de dos carpetas principales:
- **`Input`**: Aquí debes colocar los archivos originales del juego (la carpeta `_Data`, archivos `.assets`, `.level`, y el `Assembly-CSharp.dll` que se encuentra en `Managed`).
- **`Output`**: Aquí aparecerán tus archivos de texto listos para ser traducidos y es de donde el inyector los leerá.

### Paso 1: Extraer Textos
1. Coloca los archivos originales del juego en la carpeta `Input`.
2. Ejecuta (doble clic) el archivo **`1_Extraer_Todo.bat`**.
3. El programa generará dos archivos en la carpeta `Output`:
   - `Assets_Traduccion.json` (Para la interfaz y menús).
   - `DLL_Traduccion.json` (Para los diálogos y lógica del juego).

### Paso 2: Traducir
1. Abre los archivos de la carpeta `Output` con tu editor preferido (Bloc de Notas o VSCode).
2. Escribe tu traducción al español junto al texto japonés original y guarda los cambios.

### Paso 3: Inyectar Textos
1. Ejecuta (doble clic) el archivo **`2_Inyectar_Todo.bat`**.
2. El sistema leerá tus traducciones de la carpeta `Output` y las inyectará nativamente sobre los archivos que están en la carpeta `Input`.
3. Finalmente, copia los archivos de `Input` (ahora parcheados) y pégalos de vuelta en la carpeta original del juego.

---

## ⚠️ Mensaje del Autor

Hola, yo soy **OnlyH**. Si están viendo esto, es porque les interesa la traducción, y eso es bueno. Espero que el programa los ayude y que puedan traducir sin riesgo de que te roben la cuenta de Steam, o que te gasten el dinero de la tarjeta en Discord Nitro xD.

Este programa es sin ánimo de lucro, así que si alguien se los vendió, repórtenlo. Además, aunque este programa funcione, tengan cuidado de dónde lo descargan porque posiblemente lo habrán modificado. 

Como OnlyH, me responsabilizo si el problema se creó y la descarga fue en mis redes, o en el GitHub oficial: 
👉 [https://github.com/TioOnlyH/Extractor-e-Inyector-de-archivos-Unity](https://github.com/TioOnlyH/Extractor-e-Inyector-de-archivos-Unity)

Si no es este el caso, entonces la responsabilidad recae en el que lo distribuyó, siempre estén atentos... Con esto dicho, ¡suerte con la traducción :D!
