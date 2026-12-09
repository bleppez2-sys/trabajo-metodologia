# Interfaz 7 - Contacto con el propietario y coordinación de la entrega
# Historias: HU-11 (y HU-17 aviso por correo) | Casos de uso: CU-12 Contactar al propietario, CU-13 Notificar por correo
# Requisito: RF-13 | Actor: Recepcionista
# Criterios de la HU-11:
#   1. Cada contacto guarda medio, fecha, hora y resultado.
#   2. Tras un contacto exitoso, la atención pasa a Listo para entrega.

import customtkinter as ctk
import json, os, subprocess, sys
from datetime import datetime

CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_DATOS = os.path.join(CARPETA, "atencion_demo.json")

# Datos de ejemplo (ficticios). Si existe atencion_demo.json se usan esos.
atencion = {
    "codigo": "AT-0001",
    "propietario": "Juan Pérez (ficticio)",
    "telefono": "+56 9 1234 5678",
    "correo": "juan.perez@correo.cl",
    "equipo": "Notebook Lenovo IdeaPad 3",
    "estado": "En proceso",
    "contactos": [],
}
if os.path.exists(ARCHIVO_DATOS):
    with open(ARCHIVO_DATOS, encoding="utf-8") as f:
        atencion.update(json.load(f))
atencion.setdefault("contactos", [])
atencion.setdefault("telefono", "+56 9 1234 5678")
atencion.setdefault("correo", "juan.perez@correo.cl")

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
ventana.title("Interfaz clinica del pc - Contacto con el propietario")
ventana.geometry("1000x900")
ventana.configure(fg_color="#09435E")

ventana_lateral = ctk.CTkFrame(ventana, fg_color="#0DD2F5", width=180, height=80, corner_radius=15)
ventana_lateral.pack(side="top", fill="x")
ventana_lateral.pack_propagate(False)
titulo = ctk.CTkLabel(ventana_lateral, text="CLINICA DEL PC", font=("Arial", 23, "bold"), text_color="#FFFFFF")
titulo.pack(pady=22)

subtitulo = ctk.CTkLabel(ventana, text="Paso 7 · Contacto con el propietario y coordinación de la entrega",
                         font=("Arial", 20, "bold"), text_color="#FFFFFF")
subtitulo.pack(pady=(15, 5))

barra = ctk.CTkFrame(ventana, fg_color="#FFFFFF", corner_radius=15)
barra.pack(fill="x", padx=30, pady=5)
info = (f"Atención: {atencion['codigo']}     Propietario: {atencion['propietario']}     "
        f"Teléfono: {atencion['telefono']}     Correo: {atencion['correo']}")
ctk.CTkLabel(barra, text=info, font=("Arial", 13, "bold"), text_color="#09435E").pack(pady=10)

contenedor = ctk.CTkFrame(ventana, fg_color="transparent")
contenedor.pack(fill="both", expand=True, padx=30, pady=10)
contenedor.grid_columnconfigure((0, 1), weight=1)
contenedor.grid_rowconfigure(0, weight=1)

# ---- Tarjeta izquierda: registrar el contacto (criterio 1) ----
tarjeta_registro = ctk.CTkFrame(contenedor, fg_color="#FFFFFF", corner_radius=15)
tarjeta_registro.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
ctk.CTkLabel(tarjeta_registro, text="Registrar contacto", font=("Arial", 16, "bold"),
             text_color="#09435E").pack(pady=(15, 10))

ctk.CTkLabel(tarjeta_registro, text="Medio de contacto", font=("Arial", 13, "bold"), text_color="#333333").pack(pady=(5, 2))
medio = ctk.CTkOptionMenu(tarjeta_registro, values=["Llamada telefónica", "Correo electrónico", "Presencial"], width=260)
medio.pack(pady=(0, 10))

ctk.CTkLabel(tarjeta_registro, text="Resultado del contacto", font=("Arial", 13, "bold"), text_color="#333333").pack(pady=(5, 2))
resultado = ctk.CTkOptionMenu(tarjeta_registro, values=["Contactado: acordó el retiro", "No contesta", "Datos de contacto incorrectos"], width=260)
resultado.pack(pady=(0, 10))

ctk.CTkLabel(tarjeta_registro, text="Fecha y hora", font=("Arial", 13, "bold"), text_color="#333333").pack(pady=(5, 2))
fecha_hora = ctk.CTkLabel(tarjeta_registro, text="", font=("Arial", 13), text_color="#333333")
fecha_hora.pack(pady=(0, 10))

def actualizar_reloj():
    fecha_hora.configure(text=datetime.now().strftime("%d/%m/%Y  %H:%M") + "  (se registra sola)")
    ventana.after(1000, actualizar_reloj)

ctk.CTkLabel(tarjeta_registro, text="Acuerdo de entrega", font=("Arial", 13, "bold"), text_color="#333333").pack(pady=(5, 2))
acuerdo = ctk.CTkEntry(tarjeta_registro, placeholder_text="Ej: retira el jueves a las 10:00", width=260)
acuerdo.pack(pady=(0, 10))

aviso_correo = ctk.CTkCheckBox(tarjeta_registro, text="Enviar aviso por correo (HU-17)", text_color="#333333")
aviso_correo.select()
aviso_correo.pack(pady=(5, 15))

# ---- Tarjeta derecha: historial de contactos y estado (criterio 2) ----
tarjeta_historial = ctk.CTkFrame(contenedor, fg_color="#FFFFFF", corner_radius=15)
tarjeta_historial.grid(row=0, column=1, sticky="nsew", padx=(10, 0))
ctk.CTkLabel(tarjeta_historial, text="Estado de la atención", font=("Arial", 16, "bold"),
             text_color="#09435E").pack(pady=(15, 5))
etiqueta_estado = ctk.CTkLabel(tarjeta_historial, text="", font=("Arial", 18, "bold"),
                               corner_radius=10, width=260, height=40)
etiqueta_estado.pack(pady=(0, 15))
ctk.CTkLabel(tarjeta_historial, text="Contactos registrados", font=("Arial", 14, "bold"),
             text_color="#09435E").pack(pady=(5, 5))
lista_contactos = ctk.CTkScrollableFrame(tarjeta_historial, fg_color="#EEF3F7", height=260)
lista_contactos.pack(fill="both", expand=True, padx=20, pady=(0, 20))

def pintar_estado():
    if atencion["estado"] == "Listo para entrega":
        etiqueta_estado.configure(text="Listo para entrega", fg_color="#1E8449", text_color="#FFFFFF")
    else:
        etiqueta_estado.configure(text=atencion["estado"], fg_color="#F4D03F", text_color="#333333")

def pintar_contactos():
    for hijo in lista_contactos.winfo_children():
        hijo.destroy()
    if not atencion["contactos"]:
        ctk.CTkLabel(lista_contactos, text="Aún no hay contactos registrados.", text_color="#666666").pack(pady=10)
    for c in reversed(atencion["contactos"]):
        texto = f"{c['fecha']} {c['hora']} · {c['medio']}\n{c['resultado']}"
        if c.get("acuerdo"):
            texto += f"\nAcuerdo: {c['acuerdo']}"
        if c.get("correo_enviado"):
            texto += "\nAviso por correo enviado"
        ctk.CTkLabel(lista_contactos, text=texto, justify="left", anchor="w", text_color="#333333",
                     fg_color="#FFFFFF", corner_radius=8).pack(fill="x", pady=4, padx=4, ipady=6, ipadx=8)

mensaje = ctk.CTkLabel(ventana, text="", font=("Arial", 13, "bold"))
mensaje.pack(pady=(0, 5))

def registrar_contacto():
    exitoso = resultado.get().startswith("Contactado")
    if exitoso and acuerdo.get().strip() == "":
        mensaje.configure(text="Escribe el acuerdo de entrega (día y hora de retiro).", text_color="#FF8A80")
        return
    ahora = datetime.now()
    atencion["contactos"].append({
        "medio": medio.get(),
        "fecha": ahora.strftime("%d/%m/%Y"),
        "hora": ahora.strftime("%H:%M"),
        "resultado": resultado.get(),
        "acuerdo": acuerdo.get().strip(),
        "correo_enviado": bool(exitoso and aviso_correo.get()),
    })
    if exitoso:
        atencion["estado"] = "Listo para entrega"
        mensaje.configure(text="Contacto registrado. La atención pasó a Listo para entrega.", text_color="#FFFFFF")
        boton_siguiente.configure(state="normal", fg_color="#1E8449")
    else:
        mensaje.configure(text="Contacto registrado. Intenta de nuevo más tarde.", text_color="#F4D03F")
    guardar_datos()
    acuerdo.delete(0, "end")
    pintar_estado()
    pintar_contactos()

botones = ctk.CTkFrame(ventana, fg_color="transparent")
botones.pack(pady=(0, 20))
ctk.CTkButton(botones, text="Registrar contacto", width=200, height=40,
              command=registrar_contacto).pack(side="left", padx=10)
boton_siguiente = ctk.CTkButton(botones, text="Siguiente: Prueba conjunta  >", width=220, height=40,
                                fg_color="#1E8449" if atencion["estado"] == "Listo para entrega" else "#7F8C8D",
                                hover_color="#196F3D", text_color_disabled="#D5D8DC",
                                state="normal" if atencion["estado"] == "Listo para entrega" else "disabled",
                                command=lambda: abrir_pantalla("interfaz8_prueba_conjunta.py"))
boton_siguiente.pack(side="left", padx=10)

actualizar_reloj()
pintar_estado()
pintar_contactos()
ventana.mainloop()
