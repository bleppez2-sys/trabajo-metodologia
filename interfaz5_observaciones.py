# Interfaz 5 - Observaciones
# Historia: HU-09 | Caso de uso: CU-10 Registrar observaciones | Requisito: RF-11
# Actor: Tecnico
# Criterios de la HU-09:
#   1. Cada observacion guarda autor, fecha y hora.
#   2. Las observaciones no se pueden borrar: solo se agregan.

import customtkinter as ctk
import json, os, subprocess, sys
from datetime import datetime

CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_DATOS = os.path.join(CARPETA, "atencion_demo.json")
TECNICOS = ["Seleccione el técnico", "Técnico 1 (ficticio)", "Técnico 2 (ficticio)", "Técnico 3 (ficticio)"]

# Datos de ejemplo (ficticios). Si existe atencion_demo.json se usan esos.
atencion = {
    "codigo": "AT-0001",
    "propietario": "Juan Pérez (ficticio)",
    "equipo": "Notebook Lenovo IdeaPad 3",
    "servicio": "Mantención Lógica",
    "estado": "En proceso",
    "observaciones": [],
}
if os.path.exists(ARCHIVO_DATOS):
    with open(ARCHIVO_DATOS, encoding="utf-8") as f:
        atencion.update(json.load(f))
atencion.setdefault("observaciones", [])

def guardar_datos():
    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as f:
        json.dump(atencion, f, ensure_ascii=False, indent=2)

def abrir_pantalla(nombre_archivo):
    ruta = os.path.join(CARPETA, nombre_archivo)
    if os.path.exists(ruta):
        subprocess.Popen([sys.executable, ruta])
        ventana.destroy()
    else:
        mensaje.configure(text="No se encontró " + nombre_archivo, text_color="#FF8A80")

# ---------------- Ventana ----------------
ventana = ctk.CTk()
ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")
ventana.title("Interfaz clinica del pc - Observaciones")
ventana.geometry("1000x900")
ventana.configure(fg_color="#09435E")

ventana_lateral = ctk.CTkFrame(ventana, fg_color="#0DD2F5", width=180, height=80, corner_radius=15)
ventana_lateral.pack(side="top", fill="x")
ventana_lateral.pack_propagate(False)
titulo = ctk.CTkLabel(ventana_lateral, text="CLINICA DEL PC", font=("Arial", 23, "bold"), text_color="#FFFFFF")
titulo.pack(pady=22)

subtitulo = ctk.CTkLabel(ventana, text="Paso 5 · Observaciones del técnico", font=("Arial", 20, "bold"), text_color="#FFFFFF")
subtitulo.pack(pady=(15, 5))

barra = ctk.CTkFrame(ventana, fg_color="#FFFFFF", corner_radius=15)
barra.pack(fill="x", padx=30, pady=5)
info = (f"Atención: {atencion['codigo']}     Propietario: {atencion['propietario']}     "
        f"Equipo: {atencion['equipo']}     Servicio: {atencion.get('servicio', '')}")
ctk.CTkLabel(barra, text=info, font=("Arial", 13, "bold"), text_color="#09435E").pack(pady=10)

contenedor = ctk.CTkFrame(ventana, fg_color="transparent")
contenedor.pack(fill="both", expand=True, padx=30, pady=10)
contenedor.grid_columnconfigure((0, 1), weight=1)
contenedor.grid_rowconfigure(0, weight=1)

# ---- Tarjeta izquierda: nueva observación (criterio 1) ----
tarjeta_nueva = ctk.CTkFrame(contenedor, fg_color="#FFFFFF", corner_radius=15)
tarjeta_nueva.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
ctk.CTkLabel(tarjeta_nueva, text="Nueva observación", font=("Arial", 16, "bold"),
             text_color="#09435E").pack(pady=(15, 10))

ctk.CTkLabel(tarjeta_nueva, text="Técnico que registra *", font=("Arial", 13, "bold"), text_color="#333333").pack(pady=(5, 2))
autor = ctk.CTkOptionMenu(tarjeta_nueva, values=TECNICOS, width=280)
autor.set(TECNICOS[0])
autor.pack(pady=(0, 10))

ctk.CTkLabel(tarjeta_nueva, text="Fecha y hora", font=("Arial", 13, "bold"), text_color="#333333").pack(pady=(5, 2))
fecha_hora = ctk.CTkLabel(tarjeta_nueva, text="", font=("Arial", 13), text_color="#333333")
fecha_hora.pack(pady=(0, 10))

def actualizar_reloj():
    fecha_hora.configure(text=datetime.now().strftime("%d/%m/%Y  %H:%M") + "  (se registra sola)")
    ventana.after(1000, actualizar_reloj)

ctk.CTkLabel(tarjeta_nueva, text="Observación *", font=("Arial", 13, "bold"), text_color="#333333").pack(pady=(5, 2))
texto_obs = ctk.CTkTextbox(tarjeta_nueva, height=170, border_width=1, border_color="#9AA5B1")
texto_obs.pack(fill="x", padx=25, pady=(0, 10))
ctk.CTkLabel(tarjeta_nueva, text="Ej: el disco tiene sectores dañados; se recomienda respaldo.",
             font=("Arial", 12, "italic"), text_color="#666666").pack(pady=(0, 15))

# ---- Tarjeta derecha: historial de observaciones (criterio 2) ----
tarjeta_lista = ctk.CTkFrame(contenedor, fg_color="#FFFFFF", corner_radius=15)
tarjeta_lista.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
ctk.CTkLabel(tarjeta_lista, text="Observaciones registradas", font=("Arial", 16, "bold"),
             text_color="#09435E").pack(pady=(15, 2))
ctk.CTkLabel(tarjeta_lista, text="Quedan guardadas y no se pueden borrar.", font=("Arial", 12),
             text_color="#666666").pack(pady=(0, 8))
lista = ctk.CTkScrollableFrame(tarjeta_lista, fg_color="#EEF3F7", height=330)
lista.pack(fill="both", expand=True, padx=20, pady=(0, 20))

def pintar_observaciones():
    for hijo in lista.winfo_children():
        hijo.destroy()
    if not atencion["observaciones"]:
        ctk.CTkLabel(lista, text="Aún no hay observaciones.", text_color="#666666").pack(pady=10)
    for o in reversed(atencion["observaciones"]):
        ctk.CTkLabel(lista, text=f"{o['fecha']} {o['hora']} · {o['autor']}\n{o['texto']}", justify="left",
                     anchor="w", wraplength=330, text_color="#333333", fg_color="#FFFFFF",
                     corner_radius=8).pack(fill="x", pady=4, padx=4, ipady=6, ipadx=8)

mensaje = ctk.CTkLabel(ventana, text="", font=("Arial", 13, "bold"))
mensaje.pack(pady=(0, 5))

def agregar_observacion():
    if autor.get() == TECNICOS[0]:
        mensaje.configure(text="Seleccione el técnico que registra la observación.", text_color="#FF8A80")
        return
    texto = texto_obs.get("1.0", "end").strip()
    if texto == "":
        mensaje.configure(text="Escriba la observación antes de agregarla.", text_color="#FF8A80")
        return
    ahora = datetime.now()
    atencion["observaciones"].append({"autor": autor.get(), "fecha": ahora.strftime("%d/%m/%Y"),
                                      "hora": ahora.strftime("%H:%M"), "texto": texto})
    guardar_datos()
    texto_obs.delete("1.0", "end")
    pintar_observaciones()
    mensaje.configure(text="Observación agregada con autor, fecha y hora.", text_color="#FFFFFF")

botones = ctk.CTkFrame(ventana, fg_color="transparent")
botones.pack(pady=(0, 20))
ctk.CTkButton(botones, text="Agregar observación", width=200, height=40,
              command=agregar_observacion).pack(side="left", padx=10)
ctk.CTkButton(botones, text="Siguiente: Verificación posterior  >", width=260, height=40,
              fg_color="#1E8449", hover_color="#196F3D",
              command=lambda: abrir_pantalla("interfaz6_verificacion_posterior.py")).pack(side="left", padx=10)

actualizar_reloj()
pintar_observaciones()
ventana.mainloop()
