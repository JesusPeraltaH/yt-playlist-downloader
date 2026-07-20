import os
import threading
import customtkinter as ctk
from tkinter import messagebox

import yt_dlp
playlist_info = None

TOTAL_CANCIONES = 0
CANCIONES_DESCARGADAS = 0

# ==============================
# Configuración de la aplicación
# ==============================


ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


CARPETA_DESCARGAS = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "Descargas_YouTube"
)

os.makedirs(CARPETA_DESCARGAS, exist_ok=True)






# ==============================
# Funciones
# ==============================
def progreso(d):

    global CANCIONES_DESCARGADAS

    if d["status"] == "finished":

        CANCIONES_DESCARGADAS += 1

        nombre = os.path.basename(d["filename"])

        print(
            f"[{CANCIONES_DESCARGADAS}/{TOTAL_CANCIONES}] "
            f"Completada: {nombre}"
        )

def buscar_playlist():

    url = entrada_url.get().strip()

    if not url:
        messagebox.showwarning("Aviso", "Ingresa una URL.")
        return

    boton_buscar.configure(state="disabled")
    boton_descargar.configure(state="disabled")

    lista.delete(0, "end")
    estado.configure(text="Buscando playlist...")

    hilo = threading.Thread(
        target=obtener_playlist,
        args=(url,),
        daemon=True
    )
    hilo.start()


def obtener_playlist(url):

    global playlist_info

    opciones = {
        "extract_flat": "in_playlist",
        "quiet": True,
        "ignoreerrors": True,
        "skip_download": True,
        "progress_hooks": [progreso],
    }

    try:

        with yt_dlp.YoutubeDL(opciones) as ydl:
            info = ydl.extract_info(url, download=False)
        
        entries = info.get("entries")

        if entries is None:
            raise Exception(
                f"No se encontraron videos.\n\nRespuesta:\n{info}"
            )

        print(type(info))
        print(info.keys())
        print(info)

        playlist_info = info
        global TOTAL_CANCIONES

        TOTAL_CANCIONES = len([
            x for x in entries
            if x is not None
        ])

        canciones = []

        for item in entries:

            if item is None:
                continue

            canciones.append(item.get("title", "Sin título"))

        ventana.after(
            0,
            lambda: mostrar_playlist(canciones)
        )

    except Exception as e:

        error = str(e)

        ventana.after(
            0,
            lambda err=error: error_busqueda(err)
        )





def error_busqueda(error):

    boton_buscar.configure(state="normal")

    estado.configure(text="Error.")

    messagebox.showerror(
        "Error",
        error
    )


def descargar_playlist():

    if playlist_info is None:
        return

    boton_buscar.configure(state="disabled")
    boton_descargar.configure(state="disabled")

    estado.configure(text="Descargando...")

    hilo = threading.Thread(
        target=descargar,
        daemon=True
    )

    hilo.start()


def descargar():

    opciones = {
    # Mejor calidad de audio
    "progress_hooks": [progreso],
    "format": "bestaudio/best",

    # Carpeta de salida
    "outtmpl": os.path.join(
        CARPETA_DESCARGAS,
        "%(title)s.%(ext)s"
    ),

    # Descargar toda la playlist
    "noplaylist": False,

    # Ignorar videos privados/eliminados
    "ignoreerrors": True,

    # Menos salida por consola
    "quiet": True,
    "no_warnings": True,

    # Evita algunos problemas recientes de YouTube
    "extractor_args": {
        "youtube": {
            "player_client": ["android"]
        }
    },

    # Reintentos si falla alguna petición
    "retries": 5,
    "fragment_retries": 5,

    # Convertir a MP3
    "postprocessors": [
        {
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "320"
        }
    ]
}

    try:

        with yt_dlp.YoutubeDL(opciones) as ydl:
            print(entrada_url.get().strip())
            ydl.download([entrada_url.get().strip()])

        ventana.after(0, descarga_finalizada)

    except Exception as e:

        ventana.after(
            0,
            lambda: descarga_error(str(e))
        )


def descarga_finalizada():

    boton_buscar.configure(state="normal")
    boton_descargar.configure(state="normal")

    estado.configure(
        text="Descarga finalizada."
    )

    messagebox.showinfo(
        "Éxito",
        f"Los archivos fueron guardados en:\n\n{CARPETA_DESCARGAS}"
    )


def descarga_error(error):

    boton_buscar.configure(state="normal")
    boton_descargar.configure(state="normal")

    estado.configure(text="Error.")

    messagebox.showerror(
        "Error",
        error
    )


# ==============================
# Interfaz
# ==============================

ventana = ctk.CTk()

ventana.title("Descargador de Playlists YouTube")
ventana.geometry("750x600")


titulo = ctk.CTkLabel(
    ventana,
    text="Descargador de Playlists de YouTube",
    font=("Arial", 22, "bold")
)
titulo.pack(pady=20)


entrada_url = ctk.CTkEntry(
    ventana,
    width=600,
    placeholder_text="Pega aquí la URL de la playlist..."
)
entrada_url.pack(pady=10)


boton_buscar = ctk.CTkButton(
    ventana,
    text="Buscar Playlist",
    command=buscar_playlist
)
boton_buscar.pack(pady=10)


frame_lista = ctk.CTkFrame(ventana)

frame_lista.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=20
)

from tkinter import Listbox, Scrollbar

scrollbar = Scrollbar(frame_lista)
scrollbar.pack(side="right", fill="y")

lista = Listbox(
    frame_lista,
    font=("Arial", 12),
    yscrollcommand=scrollbar.set
)

lista.pack(
    side="left",
    fill="both",
    expand=True
)

scrollbar.config(command=lista.yview)

# Simular Listbox
lista.insert("end", "Aquí aparecerán las canciones...\n")


def limpiar_lista():

    lista.delete(0, "end")


def mostrar_playlist(canciones):

    limpiar_lista()

    for i, cancion in enumerate(canciones, start=1):
        lista.insert("end", f"{i}. {cancion}\n")

    estado.configure(
        text=f"Se encontraron {len(canciones)} canciones."
    )

    boton_buscar.configure(state="normal")
    boton_descargar.configure(state="normal")


boton_descargar = ctk.CTkButton(
    ventana,
    text="Descargar Todo",
    command=descargar_playlist,
    state="disabled",
    fg_color="green",
    hover_color="#006600"
)

boton_descargar.pack(pady=10)


estado = ctk.CTkLabel(
    ventana,
    text="Esperando..."
)

estado.pack(pady=10)


ventana.mainloop()