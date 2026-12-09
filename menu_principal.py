# Menú principal - Prototipo navegable del Sistema de Gestión de la Clínica del PC
# Une las 9 interfaces del flujo de atención en un solo recorrido.
# Requiere: pip install customtkinter qrcode pillow

import customtkinter as ctk
import json, os, subprocess, sys

CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_DATOS = os.path.join(CARPETA, "atencion_demo.json")

# Enlace que abre el QR de inscripción (cambiar por el enlace real del formulario)
LINK_INSCRIPCION = "https://github.com/bleppez2-sys/trabajo-metodologia"

# Los 9 pasos del flujo: (número, nombre, historia, archivo)
PANTALLAS = [
    (1, "Inscripción por QR", "HU-01 a HU-03", "interfaz1_inscripcion.py"),
    (2, "Recepción y validación de RUT", "HU-04, HU-05", "interfaz2_recepcion.py"),
    (3, "Verificación inicial", "HU-07", "interfaz3_verificacion_inicial.py"),
    (4, "Checklist por actividad", "HU-08", "interfaz4_checklist.py"),
    (5, "Observaciones", "HU-09", "interfaz5_observaciones.py"),
    (6, "Verificación posterior", "HU-10", "interfaz6_verificacion_posterior.py"),
    (7, "Contacto y coordinación de entrega", "HU-11, HU-17", "interfaz7_contacto_entrega.py"),
    (8, "Prueba conjunta", "HU-12", "interfaz8_prueba_conjunta.py"),
    (9, "Cierre con estado final", "HU-13", "interfaz9_cierre.py"),
]

# Atención de ejemplo con datos ficticios, para recorrer el flujo desde cero
ATENCION_INICIAL = {
    "codigo": "AT-0001",
    "propietario": "Juan Pérez (ficticio)",
    "telefono": "+56 9 1234 5678",
    "correo": "juan.perez@correo.cl",
    "equipo": "Notebook Lenovo IdeaPad 3",
    "servicio": "Mantención Lógica",
    "estado": "En proceso",
    "estado_inicial": {"Enciende": "Sí", "Pantalla": "Sin daños", "Teclado": "Funciona",
                       "Batería": "Carga", "Comentario": "Lento al iniciar"},
    "contactos": [],
}

def reiniciar_demo():
    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as f:
        json.dump(ATENCION_INICIAL, f, ensure_ascii=False, indent=2)
    mensaje.configure(text="Atención de ejemplo reiniciada.")

def abrir_pantalla(nombre_archivo):
    subprocess.Popen([sys.executable, os.path.join(CARPETA, nombre_archivo)])

# ---------------- Ventana ----------------
ventana = ctk.CTk()
ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")
ventana.title("Interfaz clinica del pc - Menú principal")
ventana.geometry("1000x900")
ventana.configure(fg_color="#09435E")

ventana_lateral = ctk.CTkFrame(ventana, fg_color="#0DD2F5", width=180, height=80, corner_radius=15)
ventana_lateral.pack(side="top", fill="x")
ventana_lateral.pack_propagate(False)
titulo = ctk.CTkLabel(ventana_lateral, text="CLINICA DEL PC", font=("Arial", 23, "bold"), text_color="#FFFFFF")
titulo.pack(pady=22)

subtitulo = ctk.CTkLabel(ventana, text="Flujo de atención en 9 pasos", font=("Arial", 20, "bold"), text_color="#FFFFFF")
subtitulo.pack(pady=(15, 10))

contenedor = ctk.CTkFrame(ventana, fg_color="transparent")
contenedor.pack(fill="both", expand=True, padx=30, pady=5)

# ---- Lista de pasos ----
tarjeta_pasos = ctk.CTkFrame(contenedor, fg_color="#FFFFFF", corner_radius=15)
tarjeta_pasos.pack(side="left", fill="both", expand=True, padx=(0, 10))
ctk.CTkLabel(tarjeta_pasos, text="Selecciona un paso para abrir su pantalla", font=("Arial", 15, "bold"),
             text_color="#09435E").pack(pady=(15, 10))

for numero, nombre, historia, archivo in PANTALLAS:
    existe = os.path.exists(os.path.join(CARPETA, archivo))
    texto = f"{numero}.  {nombre}   ({historia})" + ("" if existe else "   - pendiente")
    ctk.CTkButton(tarjeta_pasos, text=texto, anchor="w", height=48, width=470, font=("Arial", 14),
                  fg_color="#1F6AA5" if existe else "#B0B7C3", text_color_disabled="#4A4F57",
                  state="normal" if existe else "disabled",
                  command=lambda a=archivo: abrir_pantalla(a)).pack(pady=5, padx=20)

# ---- QR de inscripción (paso 1) ----
tarjeta_qr = ctk.CTkFrame(contenedor, fg_color="#8C9CD3", corner_radius=15, width=330)
tarjeta_qr.pack(side="right", fill="y", padx=(10, 0))
tarjeta_qr.pack_propagate(False)
ctk.CTkLabel(tarjeta_qr, text="Inscripción por QR", font=("Arial", 17, "bold"),
             text_color="#FFFFFF").pack(pady=(20, 5))
ctk.CTkLabel(tarjeta_qr, text="El propietario escanea este código\ncon su celular para inscribirse\nsin hacer fila.",
             font=("Arial", 13), text_color="#FFFFFF").pack(pady=(0, 10))
try:
    import qrcode
    imagen_qr = qrcode.make(LINK_INSCRIPCION).get_image().convert("RGB")
    foto_qr = ctk.CTkImage(light_image=imagen_qr, dark_image=imagen_qr, size=(240, 240))
    ctk.CTkLabel(tarjeta_qr, image=foto_qr, text="").pack(pady=10)
except ImportError:
    ctk.CTkLabel(tarjeta_qr, text="Instala la librería qrcode:\npip install qrcode",
                 text_color="#FFFFFF").pack(pady=40)

ctk.CTkButton(tarjeta_qr, text="Reiniciar atención de ejemplo", fg_color="#09435E", hover_color="#06303F",
              width=240, height=40, command=reiniciar_demo).pack(pady=(30, 5))
mensaje = ctk.CTkLabel(tarjeta_qr, text="", font=("Arial", 12, "bold"), text_color="#FFFFFF")
mensaje.pack()

if not os.path.exists(ARCHIVO_DATOS):
    reiniciar_demo()
    mensaje.configure(text="")

ventana.mainloop()
