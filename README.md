<!-- markdownlint-disable MD033 MD036 MD041 MD045 MD046 -->
<div align="center">
    <img width="150" src="https://i.imgur.com/dca7pcI.png" alt="Coco Logo">
</div>
<div align="center">
    <img width="350" src="https://i.imgur.com/tZhUf6Y.png" alt="Coco Logo">
</div>
<div align="center">

<h1 style="border-bottom: none">
    <b><a href="#">Codigo Facilito Downloader (Pro Version)</a></b>
</h1>

Descarga automatizada de los cursos de **_`Codigo Facilito`_**<br />
con un script actualizado y profesional creado con **_`Python`_**, **_`Playwright`_** y el motor **_`yt-dlp`_**.

</div>

---

## 🚀 Novedades de la Versión Pro

Esta nueva versión ha sido reescrita para ofrecer características profesionales y una experiencia de descarga mucho más robusta:

- **Calidad Máxima Asegurada (`bv*+ba/best`)**: Descarga siempre el mejor segmento de video y audio disponible.
- **Reanudación Automática**: Si se cancela tu descarga o pierdes la conexión, la descarga se retomará automáticamente desde donde se quedó.
- **Multihilo Optimizado (`--concurrent-fragments`)**: Aceleración drástica en la descarga de videos divididos en segmentos (HLS / `.m3u8`).
- **Incrustación de Capítulos y Metadatos**: Los videos descargados incluyen los marcadores de capítulos y los metadatos originales listos para tu reproductor.
- **Motor Robusto**: Reemplazo de dependencias frágiles por **`yt-dlp`**, resolviendo problemas de cookies, resoluciones y errores SSL (`--no-check-certificates`).

---

## Instalación | Configuración

### 1. Requisitos Previos: **FFmpeg**

El motor de descarga requiere **`ffmpeg`** para unir el audio y video.
* **Windows**: Puedes descargarlo desde [aquí](https://ffmpeg.org) o usar PowerShell/CMD: `scoop install ffmpeg` o `choco install ffmpeg`.
* **Ubuntu/Debian**: `sudo apt install ffmpeg -y`
* **Mac**: `brew install ffmpeg`

### 2. Instalación del Proyecto (Con **`poetry`**)

1. Instala `poetry` en tu sistema si aún no lo tienes:
   ```console
   pip install poetry
   ```

2. Entra al directorio del proyecto:
   ```console
   cd codigo_facilito_downloader
   ```

3. Instala el paquete y sus dependencias (incluido yt-dlp):
   ```console
   poetry install
   ```

4. Instala los navegadores de `playwright` (necesarios para loguearte y obtener cookies):
   ```console
   poetry run playwright install chromium
   ```

---

## Guía de uso

El `CLI` proporciona los siguientes comandos principales:

### 1. Login

Para poder acceder y descargar los cursos, primero necesitas iniciar sesión en tu cuenta:

```console
poetry run facilito login
```
*(Esto abrirá un navegador de Chromium donde podrás ingresar tus credenciales. Una vez que hayas iniciado sesión exitosamente, puedes cerrar la ventana).*

### 2. Descargar

Descarga un bootcamp, curso, video o lección de Código Facilito con todas las opciones profesionales activadas.

```console
poetry run facilito download <url> [OPCIONES]
```

**Opciones disponibles:**
- `--quality`, `-q`: Especifica la resolución del video (ej: `1080p`, `720p`, `max`). Por defecto intentará la máxima.
- `--threads`, `-t`: Número de hilos simultáneos a utilizar (por defecto: `10`, ideal para máxima velocidad).
- `--override`, `-w`: Sobrescribe el archivo si ya existe. (Si no lo pones, por defecto las descargas que se interrumpan se **reanudarán** automáticamente sin sobreescribir lo que ya descargaste).

### Ejemplos Prácticos:

**Descargar un curso completo a 720p usando 5 hilos de descarga:**
```console
poetry run facilito download https://codigofacilito.com/cursos/introduccion-devops -q 720p -t 5
```

**Descargar un bootcamp completo en la máxima calidad (opciones por defecto):**
```console
poetry run facilito download https://codigofacilito.com/programas/ingles-conversacional
```

> [!TIP]
> **Pausa y Reanuda**: Si por algún motivo se cancela la descarga (por un corte de internet o porque presionaste `Ctrl+C`), simplemente vuelve a ejecutar exactamente el mismo comando. El sistema de yt-dlp detectará los fragmentos ya guardados y retomará la descarga donde se quedó.

> [!NOTE]
> **Git Independiente**: Esta versión ha sido desvinculada del repositorio original y sus historiales (`.git` ha sido reinicializado). Puedes hacer tus propios `git add .`, `git commit` y `git push` a tu propio repositorio de GitHub o GitLab de forma segura.

---

# **Aviso de Uso**

Este proyecto se realiza con fines exclusivamente educativos y de aprendizaje. El código proporcionado se ofrece "tal cual" sin ninguna garantía de su funcionamiento o idoneidad para ningún propósito específico.

No me hago responsable por cualquier mal uso, daño o consecuencia que pueda surgir del uso de este proyecto. Es responsabilidad del usuario utilizarlo de manera adecuada y dentro de los límites legales y éticos.
