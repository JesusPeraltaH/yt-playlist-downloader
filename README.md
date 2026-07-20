# 🎵 YouTube Playlist MP3 Downloader

Una aplicación de escritorio desarrollada en **Python** utilizando **CustomTkinter** y **yt-dlp** que permite obtener el listado de canciones de una playlist de YouTube y descargar automáticamente todo su audio en formato **MP3** con la mejor calidad disponible.

## ✨ Características

- Buscar playlists de YouTube mediante una URL.
- Mostrar todas las canciones encontradas.
- Descargar automáticamente toda la playlist.
- Conversión automática a MP3 mediante **FFmpeg**.
- Interfaz gráfica sencilla y fácil de usar.
- Guarda todas las canciones en una carpeta llamada **Descargas_YouTube**.

---

# 📋 Requisitos

- Python 3.12 o superior.
- FFmpeg instalado y agregado al **PATH** del sistema.
- Conexión a Internet.

---

# 🚀 Instalación

## 1. Clonar el repositorio

```bash
git clone https://github.com/TU_USUARIO/TU_REPOSITORIO.git
cd TU_REPOSITORIO
```

---

## 2. Crear un entorno virtual (venv)

### macOS / Linux

```bash
python3 -m venv venv
```

### Windows

```bash
python -m venv venv
```

---

## 3. Activar el entorno virtual

### macOS / Linux

```bash
source venv/bin/activate
```

### Windows (CMD)

```cmd
venv\Scripts\activate
```

### Windows (PowerShell)

```powershell
venv\Scripts\Activate.ps1
```

---

## 4. Instalar las dependencias

Si el proyecto incluye un archivo `requirements.txt`:

```bash
pip install -r requirements.txt
```

Si no existe, puedes instalar las dependencias manualmente:

```bash
pip install customtkinter yt-dlp
```

---

## 5. Ejecutar la aplicación

```bash
python main.py
```

---

# 📖 Uso

1. Ejecuta la aplicación.
2. Pega la URL de una playlist de YouTube.
3. Haz clic en **Buscar Playlist**.
4. Espera a que aparezca la lista de canciones.
5. Presiona **Descargar Todo**.
6. Espera a que termine el proceso.

Las canciones se descargarán automáticamente en formato MP3 dentro de la carpeta:

```text
Descargas_YouTube/
```

La carpeta se crea automáticamente la primera vez que se ejecuta la aplicación.

---

# 📁 Estructura del proyecto

```text
YouTube-Playlist-MP3-Downloader/
│
├── main.py
├── requirements.txt
├── README.md
├── Descargas_YouTube/
│   ├── Cancion 1.mp3
│   ├── Cancion 2.mp3
│   └── ...
│
└── venv/               (No se sube a GitHub)
```

---

# 📦 Archivo requirements.txt

El contenido del archivo `requirements.txt` debe ser:

```text
customtkinter
yt-dlp
```

Después de clonar el repositorio solo será necesario ejecutar:

```bash
pip install -r requirements.txt
```

---

# 🛠️ Tecnologías utilizadas

- Python
- CustomTkinter
- yt-dlp
- FFmpeg

---

# ⚠️ Notas

- Algunas canciones pueden no descargarse si fueron eliminadas, son privadas o tienen restricciones de acceso.
- La velocidad de descarga dependerá de tu conexión a Internet.
- La descarga se realiza de forma secuencial, una canción a la vez.
- Si la carpeta `Descargas_YouTube` no existe, la aplicación la creará automáticamente.

---

# 📄 Licencia

Este proyecto está disponible bajo la licencia **MIT**. Puedes usarlo, modificarlo y distribuirlo libremente respetando los términos de dicha licencia.
