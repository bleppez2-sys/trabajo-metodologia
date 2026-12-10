# Interfaz 4 - Checklist por actividad
# Historia: HU-08 | Caso de uso: CU-09 Ejecutar checklist | Requisito: RF-09
# Actor: Tecnico
# Criterios de la HU-08:
#   1. Dado Mantencion Fisica, el sistema carga el checklist de hardware.
#   2. Dado Mantencion Logica o Formateo, carga el checklist de sistema operativo y software.
#   3. Si se pidieron ambos, se completan en orden: hardware y luego sistema operativo y software.
#   4. Dado un item sin marcar, el sistema no permite dar el checklist por terminado.

import customtkinter as ctk
import json, os, subprocess, sys
from datetime import datetime

CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_DATOS = os.path.join(CARPETA, "atencion_demo.json")

CHECKLIST_HARDWARE = [
    "Limpieza interna de polvo",
    "Revisión de ventiladores",
    "Cambio de pasta térmica",
    "Revisión de conectores y cables",
    "Revisión de memoria RAM y disco",
    "Limpieza externa de teclado y carcasa",
]
CHECKLIST_SOFTWARE = [
    "Respaldo de la información del propietario",
    "Actualización del sistema operativo",
    "Análisis con antivirus",
    "Eliminación de archivos temporales",
    "Revisión de programas de inicio",
    "Instalación o actualización de drivers",
]

# Datos de ejemplo (ficticios). Si existe atencion_demo.json se usan esos.
atencion = {
    "codigo": "AT-0001",
    "propietario": "Juan Pérez (ficticio)",
    "equipo": "Notebook Lenovo IdeaPad 3",
    "servicio": "Mantención Lógica",
    "estado": "En proceso",
}
if os.path.exists(ARCHIVO_DATOS):
    with open(ARCHIVO_DATOS, encoding="utf-8") as f:
        atencion.update(json.load(f))

servicios_pedidos = {d.get("servicio") for d in atencion.get("dispositivos", [])} or {atencion.get("servicio", "")}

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
ventana.title("Interfaz clinica del pc - Checklist por actividad")
ventana.geometry("1000x900")
ventana.configure(fg_color="#09435E")

ventana_lateral = ctk.CTkFrame(ventana, fg_color="#0DD2F5", width=180, height=80, corner_radius=15)
ventana_lateral.pack(side="top", fill="x")
ventana_lateral.pack_propagate(False)
titulo = ctk.CTkLabel(ventana_lateral, text="CLINICA DEL PC", font=("Arial", 23, "bold"), text_color="#FFFFFF")
titulo.pack(pady=22)

subtitulo = ctk.CTkLabel(ventana, text="Paso 4 · Checklist según el servicio", font=("Arial", 20, "bold"), text_color="#FFFFFF")
subtitulo.pack(pady=(15, 5))

barra = ctk.CTkFrame(ventana, fg_color="#FFFFFF", corner_radius=15)
barra.pack(fill="x", padx=30, pady=5)
info = (f"Atención: {atencion['codigo']}     Propietario: {atencion['propietario']}     "
        f"Equipo: {atencion['equipo']}     Estado: {atencion['estado']}")
ctk.CTkLabel(barra, text=info, font=("Arial", 13, "bold"), text_color="#09435E").pack(pady=10)

# ---- Servicio solicitado: decide qué checklist se carga (criterios 1 a 3) ----
tarjeta_servicio = ctk.CTkFrame(ventana, fg_color="#FFFFFF", corner_radius=15)
tarjeta_servicio.pack(fill="x", padx=30, pady=5)
ctk.CTkLabel(tarjeta_servicio, text="Servicio solicitado:", font=("Arial", 14, "bold"),
             text_color="#09435E").pack(side="left", padx=(25, 15), pady=12)
pide_fisica = ctk.CTkCheckBox(tarjeta_servicio, text="Mantención Física", text_color="#333333")
pide_fisica.pack(side="left", padx=10)
pide_logica = ctk.CTkCheckBox(tarjeta_servicio, text="Mantención Lógica o Formateo", text_color="#333333")
pide_logica.pack(side="left", padx=10)
if "Mantención Física" in servicios_pedidos:
    pide_fisica.select()
if servicios_pedidos & {"Mantención Lógica", "Formateo"}:
    pide_logica.select()

progreso = ctk.CTkLabel(tarjeta_servicio, text="", font=("Arial", 13, "bold"), text_color="#09435E")
progreso.pack(side="right", padx=25)

# ---- Lista de ítems ----
lista = ctk.CTkScrollableFrame(ventana, fg_color="#FFFFFF", corner_radius=15, height=470)
lista.pack(fill="both", expand=True, padx=30, pady=10)

items = []   # (nombre, etiqueta, selector)

def actualizar_progreso(_=None):
    marcados = sum(1 for _, _, s in items if s.get())
    progreso.configure(text=f"Marcados {marcados} de {len(items)}" if items else "")

def cargar_checklist():
    for hijo in lista.winfo_children():
        hijo.destroy()
    items.clear()
    secciones = []
    if pide_fisica.get():
        secciones.append(("Hardware (Mantención Física)", CHECKLIST_HARDWARE))
    if pide_logica.get():
        secciones.append(("Sistema operativo y software (Mantención Lógica o Formateo)", CHECKLIST_SOFTWARE))
    if not secciones:
        ctk.CTkLabel(lista, text="Marque el servicio solicitado para cargar su checklist.",
                     text_color="#666666", font=("Arial", 14)).pack(pady=30)
    for orden, (nombre_seccion, lista_items) in enumerate(secciones, start=1):
        prefijo = f"{orden}° " if len(secciones) > 1 else ""
        ctk.CTkLabel(lista, text=prefijo + nombre_seccion, font=("Arial", 15, "bold"),
                     text_color="#09435E").pack(anchor="w", padx=20, pady=(14, 6))
        for nombre in lista_items:
            fila = ctk.CTkFrame(lista, fg_color="#EEF3F7", corner_radius=8)
            fila.pack(fill="x", padx=15, pady=3)
            etiqueta = ctk.CTkLabel(fila, text=nombre, font=("Arial", 13), text_color="#333333", anchor="w")
            etiqueta.pack(side="left", padx=15, pady=8)
            selector = ctk.CTkSegmentedButton(fila, values=["Hecho", "No aplica"], width=200,
                                              command=lambda valor, e=etiqueta: (e.configure(text_color="#333333"), actualizar_progreso()))
            selector.pack(side="right", padx=15, pady=6)
            items.append((nombre, etiqueta, selector))
    actualizar_progreso()

pide_fisica.configure(command=cargar_checklist)
pide_logica.configure(command=cargar_checklist)

mensaje = ctk.CTkLabel(ventana, text="", font=("Arial", 13, "bold"))
mensaje.pack(pady=(0, 5))

def terminar_checklist():
    if not items:
        mensaje.configure(text="Marque el servicio solicitado para cargar el checklist.", text_color="#FF8A80")
        return
    faltan = [(n, e) for n, e, s in items if not s.get()]
    if faltan:
        for _, e in faltan:
            e.configure(text_color="#C0392B")
        mensaje.configure(text=f"Faltan {len(faltan)} ítems por marcar como Hecho o No aplica (marcados en rojo).",
                          text_color="#FF8A80")
        return
    atencion["checklist"] = {
        "items": {n: s.get() for n, _, s in items},
        "fecha": datetime.now().strftime("%d/%m/%Y %H:%M"),
    }
    guardar_datos()
    mensaje.configure(text="Checklist terminado y guardado.", text_color="#FFFFFF")
    boton_siguiente.configure(state="normal", fg_color="#1E8449")

botones = ctk.CTkFrame(ventana, fg_color="transparent")
botones.pack(pady=(0, 20))
ctk.CTkButton(botones, text="Terminar checklist", width=200, height=40,
              command=terminar_checklist).pack(side="left", padx=10)
boton_siguiente = ctk.CTkButton(botones, text="Siguiente: Observaciones  >", width=220, height=40, state="disabled",
                                fg_color="#7F8C8D", hover_color="#196F3D", text_color_disabled="#D5D8DC",
                                command=lambda: abrir_pantalla("interfaz5_observaciones.py"))
boton_siguiente.pack(side="left", padx=10)

cargar_checklist()
ventana.mainloop()
