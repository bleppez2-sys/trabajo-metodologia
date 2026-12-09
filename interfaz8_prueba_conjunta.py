# Interfaz 8 - Prueba conjunta con el propietario
# Historia: HU-12 | Caso de uso: CU-14 Realizar prueba conjunta | Requisito: RF-14
# Actores: Técnico y Propietario
# Criterios de la HU-12:
#   1. El resultado solo puede ser Conforme o No conforme.
#   2. Si es No conforme, el sistema exige un comentario.

import customtkinter as ctk
import json, os, subprocess, sys
from datetime import datetime

CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_DATOS = os.path.join(CARPETA, "atencion_demo.json")

# Datos de ejemplo (ficticios). Si existe atencion_demo.json se usan esos.
atencion = {
    "codigo": "AT-0001",
    "propietario": "Juan Pérez (ficticio)",
    "equipo": "Notebook Lenovo IdeaPad 3",
    "servicio": "Mantención Lógica",
    "estado": "Listo para entrega",
}
if os.path.exists(ARCHIVO_DATOS):
    with open(ARCHIVO_DATOS, encoding="utf-8") as f:
        atencion.update(json.load(f))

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
ventana.title("Interfaz clinica del pc - Prueba conjunta")
ventana.geometry("1000x900")
ventana.configure(fg_color="#09435E")

ventana_lateral = ctk.CTkFrame(ventana, fg_color="#0DD2F5", width=180, height=80, corner_radius=15)
ventana_lateral.pack(side="top", fill="x")
ventana_lateral.pack_propagate(False)
titulo = ctk.CTkLabel(ventana_lateral, text="CLINICA DEL PC", font=("Arial", 23, "bold"), text_color="#FFFFFF")
titulo.pack(pady=22)

subtitulo = ctk.CTkLabel(ventana, text="Paso 8 · Prueba conjunta con el propietario",
                         font=("Arial", 20, "bold"), text_color="#FFFFFF")
subtitulo.pack(pady=(15, 5))

barra = ctk.CTkFrame(ventana, fg_color="#FFFFFF", corner_radius=15)
barra.pack(fill="x", padx=30, pady=5)
info = (f"Atención: {atencion['codigo']}     Propietario: {atencion['propietario']}     "
        f"Equipo: {atencion['equipo']}     Estado: {atencion['estado']}")
ctk.CTkLabel(barra, text=info, font=("Arial", 13, "bold"), text_color="#09435E").pack(pady=10)

contenedor = ctk.CTkFrame(ventana, fg_color="transparent")
contenedor.pack(fill="both", expand=True, padx=30, pady=10)
contenedor.grid_columnconfigure((0, 1), weight=1)
contenedor.grid_rowconfigure(0, weight=1)

# ---- Tarjeta izquierda: resumen del trabajo para revisarlo junto al propietario ----
tarjeta_resumen = ctk.CTkFrame(contenedor, fg_color="#FFFFFF", corner_radius=15)
tarjeta_resumen.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
ctk.CTkLabel(tarjeta_resumen, text="Resumen del trabajo realizado", font=("Arial", 16, "bold"),
             text_color="#09435E").pack(pady=(15, 10))

final = atencion.get("estado_final", {"Enciende": "Sí", "Pantalla": "Sin daños", "Teclado": "Funciona", "Batería": "Carga"})
resumen = [
    ("Servicio", atencion.get("servicio", "Mantención Lógica")),
    ("Checklist", "Completado"),
    ("Verificación final", "Registrada"),
] + [(k, v) for k, v in final.items() if k != "Comentario"]
for etiqueta, valor in resumen:
    fila = ctk.CTkFrame(tarjeta_resumen, fg_color="transparent")
    fila.pack(fill="x", padx=25, pady=4)
    ctk.CTkLabel(fila, text=etiqueta + ":", font=("Arial", 13, "bold"), text_color="#333333",
                 width=140, anchor="w").pack(side="left")
    ctk.CTkLabel(fila, text=valor, font=("Arial", 13), text_color="#333333").pack(side="left")
ctk.CTkLabel(tarjeta_resumen, text="Enciendan el equipo y revisen juntos\nque el problema quedó resuelto.",
             font=("Arial", 13, "italic"), text_color="#555555").pack(pady=20)

# ---- Tarjeta derecha: resultado de la prueba (criterios 1 y 2) ----
tarjeta_prueba = ctk.CTkFrame(contenedor, fg_color="#FFFFFF", corner_radius=15)
tarjeta_prueba.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
ctk.CTkLabel(tarjeta_prueba, text="Resultado de la prueba", font=("Arial", 16, "bold"),
             text_color="#09435E").pack(pady=(15, 10))

resultado = ctk.StringVar(value="")
ctk.CTkRadioButton(tarjeta_prueba, text="Conforme", variable=resultado, value="Conforme",
                   text_color="#333333", font=("Arial", 14)).pack(pady=8, padx=40, anchor="w")
ctk.CTkRadioButton(tarjeta_prueba, text="No conforme", variable=resultado, value="No conforme",
                   text_color="#333333", font=("Arial", 14)).pack(pady=8, padx=40, anchor="w")

ctk.CTkLabel(tarjeta_prueba, text="Comentario (obligatorio si es No conforme)", font=("Arial", 13, "bold"),
             text_color="#333333").pack(pady=(15, 5), padx=25, anchor="w")
comentario = ctk.CTkTextbox(tarjeta_prueba, height=120, border_width=1, border_color="#9AA5B1")
comentario.pack(fill="x", padx=25, pady=(0, 20))

mensaje = ctk.CTkLabel(ventana, text="", font=("Arial", 13, "bold"))
mensaje.pack(pady=(0, 5))

def registrar_prueba():
    eleccion = resultado.get()
    texto = comentario.get("1.0", "end").strip()
    if eleccion == "":
        mensaje.configure(text="Selecciona Conforme o No conforme.", text_color="#FF8A80")
        return
    if eleccion == "No conforme" and texto == "":
        mensaje.configure(text="Si el propietario no está conforme, escribe un comentario.", text_color="#FF8A80")
        return
    atencion["prueba_conjunta"] = {"resultado": eleccion, "comentario": texto,
                                   "fecha": datetime.now().strftime("%d/%m/%Y %H:%M")}
    guardar_datos()
    mensaje.configure(text="Prueba conjunta registrada: " + eleccion + ".", text_color="#FFFFFF")
    boton_siguiente.configure(state="normal", fg_color="#1E8449")

botones = ctk.CTkFrame(ventana, fg_color="transparent")
botones.pack(pady=(0, 20))
ctk.CTkButton(botones, text="Registrar prueba", width=200, height=40,
              command=registrar_prueba).pack(side="left", padx=10)
boton_siguiente = ctk.CTkButton(botones, text="Siguiente: Cierre  >", width=200, height=40, state="disabled",
                                fg_color="#7F8C8D", hover_color="#196F3D", text_color_disabled="#D5D8DC",
                                command=lambda: abrir_pantalla("interfaz9_cierre.py"))
boton_siguiente.pack(side="left", padx=10)

ventana.mainloop()
