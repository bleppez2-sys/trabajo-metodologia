# Interfaz 6 - Verificacion posterior
# Historia: HU-10 | Caso de uso: CU-11 Verificar estado final | Requisito: RF-12
# Actor: Tecnico
# Criterios de la HU-10:
#   1. El sistema muestra lado a lado el estado inicial y el final.
#   2. Si el estado final es peor que el inicial, exige una observacion antes de continuar.

import customtkinter as ctk
import json, os, subprocess, sys

CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_DATOS = os.path.join(CARPETA, "atencion_demo.json")

# Datos de ejemplo (ficticios). Si existe atencion_demo.json se usan esos.
atencion = {
    "codigo": "AT-0001",
    "propietario": "Juan Pérez (ficticio)",
    "equipo": "Notebook Lenovo IdeaPad 3",
    "servicio": "Mantención Lógica",
    "estado": "En proceso",
    "estado_inicial": {"Enciende": "Sí", "Pantalla": "Sin daños", "Teclado": "Funciona",
                       "Batería": "Carga", "Comentario": "Lento al iniciar"},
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
        mensaje.configure(text="No se encontró " + nombre_archivo, text_color="#C0392B")

# ---------------- Ventana ----------------
ventana = ctk.CTk()
ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")
ventana.title("Interfaz clinica del pc - Verificación posterior")
ventana.geometry("1000x900")
ventana.configure(fg_color="#09435E")

ventana_lateral = ctk.CTkFrame(ventana, fg_color="#0DD2F5", width=180, height=80, corner_radius=15)
ventana_lateral.pack(side="top", fill="x")
ventana_lateral.pack_propagate(False)
titulo = ctk.CTkLabel(ventana_lateral, text="CLINICA DEL PC", font=("Arial", 23, "bold"), text_color="#FFFFFF")
titulo.pack(pady=22)

subtitulo = ctk.CTkLabel(ventana, text="Paso 6 · Verificación posterior", font=("Arial", 20, "bold"), text_color="#FFFFFF")
subtitulo.pack(pady=(15, 5))

# Barra con los datos de la atencion
barra = ctk.CTkFrame(ventana, fg_color="#FFFFFF", corner_radius=15)
barra.pack(fill="x", padx=30, pady=5)
info = (f"Atención: {atencion['codigo']}     Propietario: {atencion['propietario']}     "
        f"Equipo: {atencion['equipo']}     Estado: {atencion['estado']}")
ctk.CTkLabel(barra, text=info, font=("Arial", 13, "bold"), text_color="#09435E").pack(pady=10)

# Dos tarjetas lado a lado (criterio 1)
contenedor = ctk.CTkFrame(ventana, fg_color="transparent")
contenedor.pack(fill="both", padx=30, pady=10)
contenedor.grid_columnconfigure((0, 1), weight=1)

tarjeta_inicial = ctk.CTkFrame(contenedor, fg_color="#FFFFFF", corner_radius=15)
tarjeta_inicial.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
tarjeta_final = ctk.CTkFrame(contenedor, fg_color="#FFFFFF", corner_radius=15)
tarjeta_final.grid(row=0, column=1, sticky="nsew", padx=(10, 0))

ctk.CTkLabel(tarjeta_inicial, text="Estado inicial (registrado en el paso 3)",
             font=("Arial", 15, "bold"), text_color="#09435E").pack(pady=(15, 10))
ctk.CTkLabel(tarjeta_final, text="Estado final (después del trabajo)",
             font=("Arial", 15, "bold"), text_color="#09435E").pack(pady=(15, 10))

# Opciones de cada item: la primera es la "buena", la segunda la "mala"
OPCIONES = {
    "Enciende": ["Sí", "No"],
    "Pantalla": ["Sin daños", "Con daños"],
    "Teclado": ["Funciona", "No funciona"],
    "Batería": ["Carga", "No carga"],
}
selecciones = {}

for item, opciones in OPCIONES.items():
    fila_i = ctk.CTkFrame(tarjeta_inicial, fg_color="transparent")
    fila_i.pack(fill="x", padx=25, pady=6)
    ctk.CTkLabel(fila_i, text=item + ":", font=("Arial", 13, "bold"), text_color="#333333", width=110, anchor="w").pack(side="left")
    ctk.CTkLabel(fila_i, text=atencion["estado_inicial"][item], font=("Arial", 13), text_color="#333333").pack(side="left")

    fila_f = ctk.CTkFrame(tarjeta_final, fg_color="transparent")
    fila_f.pack(fill="x", padx=25, pady=6)
    ctk.CTkLabel(fila_f, text=item + ":", font=("Arial", 13, "bold"), text_color="#333333", width=110, anchor="w").pack(side="left")
    seleccion = ctk.CTkOptionMenu(fila_f, values=opciones, width=170)
    seleccion.set(opciones[0])
    seleccion.pack(side="left")
    selecciones[item] = seleccion

ctk.CTkLabel(tarjeta_inicial, text="Comentario: " + atencion["estado_inicial"]["Comentario"],
             font=("Arial", 13), text_color="#333333").pack(padx=25, pady=(6, 20), anchor="w")
comentario_final = ctk.CTkEntry(tarjeta_final, placeholder_text="Comentario del estado final", width=300)
comentario_final.pack(padx=25, pady=(6, 20), anchor="w")

# Observacion obligatoria si el estado empeora (criterio 2)
tarjeta_obs = ctk.CTkFrame(ventana, fg_color="#FFFFFF", corner_radius=15)
tarjeta_obs.pack(fill="x", padx=30, pady=10)
ctk.CTkLabel(tarjeta_obs, text="Observación (obligatoria si el estado final es peor que el inicial)",
             font=("Arial", 13, "bold"), text_color="#09435E").pack(padx=25, pady=(15, 5), anchor="w")
observacion = ctk.CTkTextbox(tarjeta_obs, height=90, border_width=1, border_color="#9AA5B1")
observacion.pack(fill="x", padx=25, pady=(0, 10))
mensaje = ctk.CTkLabel(tarjeta_obs, text="", font=("Arial", 13, "bold"))
mensaje.pack(pady=(0, 10))

def estado_empeoro():
    peores = []
    for item, opciones in OPCIONES.items():
        inicial_bueno = atencion["estado_inicial"][item] == opciones[0]
        final_malo = selecciones[item].get() == opciones[1]
        if inicial_bueno and final_malo:
            peores.append(item)
    return peores

def guardar_verificacion():
    peores = estado_empeoro()
    texto_obs = observacion.get("1.0", "end").strip()
    if peores and texto_obs == "":
        mensaje.configure(text="El estado final es peor en: " + ", ".join(peores) +
                          ". Escribe una observación para continuar.", text_color="#C0392B")
        boton_siguiente.configure(state="disabled")
        return
    atencion["estado_final"] = {item: selecciones[item].get() for item in OPCIONES}
    atencion["estado_final"]["Comentario"] = comentario_final.get()
    atencion["observacion_verificacion"] = texto_obs
    guardar_datos()
    mensaje.configure(text="Verificación posterior guardada.", text_color="#1E8449")
    boton_siguiente.configure(state="normal", fg_color="#1E8449")

botones = ctk.CTkFrame(ventana, fg_color="transparent")
botones.pack(pady=10)
ctk.CTkButton(botones, text="Volver al checklist", fg_color="#8C9CD3", hover_color="#6F80BE", width=180, height=40,
              command=lambda: abrir_pantalla("interfaz4_checklist.py")).pack(side="left", padx=10)
ctk.CTkButton(botones, text="Guardar verificación", width=200, height=40,
              command=guardar_verificacion).pack(side="left", padx=10)
boton_siguiente = ctk.CTkButton(botones, text="Siguiente: Contacto  >", width=200, height=40, state="disabled",
                                fg_color="#7F8C8D", hover_color="#196F3D", text_color_disabled="#D5D8DC",
                                command=lambda: abrir_pantalla("interfaz7_contacto_entrega.py"))
boton_siguiente.pack(side="left", padx=10)

ventana.mainloop()
