# Interfaz 9 - Cierre con estado final (diseño original: Victoria Soza, historia1.py)
# Historia: HU-13 | Caso de uso: CU-15 Cerrar atencion | Requisito: RF-15
# Actor: Recepcionista
# Criterios que se agregan:
#   1. Sin prueba conjunta registrada, el sistema no permite cerrar.
#   2. Una atencion cerrada no se puede editar.

import customtkinter as ctk
import json, os
from datetime import datetime

CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_DATOS = os.path.join(CARPETA, "atencion_demo.json")
ESTADOS = ["Seleccione el estado final", "Entregado conforme", "Entregado con observaciones", "Devuelto sin intervención"]

atencion = {"codigo": "AT-0001", "propietario": "Juan Pérez (ficticio)", "rut": "12345678-5",
            "telefono": "+56 9 1234 5678", "equipo": "Notebook Lenovo IdeaPad 3", "estado": "Listo para entrega"}
if os.path.exists(ARCHIVO_DATOS):
    with open(ARCHIVO_DATOS, encoding="utf-8") as f:
        atencion.update(json.load(f))

ventana = ctk.CTk()

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")

ventana.title("CIERRE DE LA CLINICA DE PC")
ventana.geometry("1000x900")
ventana.configure(fg_color="#FFFFFF")

barra = ctk.CTkFrame(ventana, fg_color="#0DD2F5", height=80, corner_radius=15)
barra.pack(side="top", fill="x")
barra.pack_propagate(False)
ctk.CTkLabel(barra, text="CLINICA DEL PC", font=("Arial", 23, "bold"), text_color="#FFFFFF").pack(pady=22)

ventana_lateral = ctk.CTkFrame(
    ventana,
    fg_color="#8C9CD3",
    width=480,
    height=650,
    corner_radius=15
)
ventana_lateral.pack(side="right", fill="y", padx=(0, 10), pady=10)
ventana_lateral.pack_propagate(False)

etiqueta_titulo = ctk.CTkLabel(
    ventana_lateral,
    text="Estado Final del Equipo y Cierre",
    font=("Arial", 23, "bold"),
    text_color="#1B1B1B"
)
etiqueta_titulo.pack(pady=10)

etiqueta_estado = ctk.CTkLabel(
    ventana_lateral,
    text="Estado final de la atención *",
    font=("Segoe UI", 16, "bold"),
    text_color="#1B1B1B"
)
etiqueta_estado.pack(pady=(10, 4))

estado_final = ctk.CTkOptionMenu(ventana_lateral, values=ESTADOS, width=320)
estado_final.set(ESTADOS[0])
estado_final.pack(pady=(0, 10))

etiqueta_observaciones = ctk.CTkLabel(
    ventana_lateral,
    text="Los detalles vistos son: (obligatorio si hay observaciones)",
    font=("Segoe UI", 14, "bold"),
    text_color="#1B1B1B"
)
etiqueta_observaciones.pack(pady=10)

entrada_observacion = ctk.CTkTextbox(
    ventana_lateral,
    width=400,
    height=200,
    wrap="word"
)
entrada_observacion.pack(pady=10)

mensaje = ctk.CTkLabel(ventana_lateral, text="", font=("Arial", 14, "bold"), wraplength=400)
mensaje.pack(pady=(10, 6))

boton_cerrar = ctk.CTkButton(ventana_lateral, text="Cerrar atención", width=220, height=42,
                             fg_color="#09435E", hover_color="#06303F")
boton_cerrar.pack(pady=10)


ventana_lateral2 = ctk.CTkFrame(
    ventana,
    fg_color="#B5C3C9",
    width=480,
    height=650,
    corner_radius=15
)
ventana_lateral2.pack(side="left", fill="y", padx=(10, 0), pady=10)
ventana_lateral2.pack_propagate(False)

Etiqueta_Resumen_pc = ctk.CTkLabel(
    ventana_lateral2,
    text="RESUMEN DEL EQUIPO Y ATENCIÓN",
    font=("Arial", 21, "bold"),
    text_color="#1B1B1B"
)
Etiqueta_Resumen_pc.pack(pady=10)

Etiqueta_datos_propietario = ctk.CTkLabel(
    ventana_lateral2,
    text="Datos del cliente (vienen de la inscripción)",
    font=("Arial", 16, "bold"),
    text_color="#1B1B1B"
)
Etiqueta_datos_propietario.pack(pady=10)

def campo(texto, valor):
    ctk.CTkLabel(ventana_lateral2, text=texto, font=("Arial", 16, "bold"), text_color="#1B1B1B").pack(pady=(8, 2))
    entrada = ctk.CTkEntry(ventana_lateral2, width=320)
    entrada.insert(0, valor)
    entrada.configure(state="readonly")
    entrada.pack(pady=(0, 4))
    return entrada

Entrada_codigo = campo("Código de atención", atencion.get("codigo", ""))
Entrada_Nombre = campo("Nombre completo", atencion.get("propietario", ""))
Entrada_rut = campo("RUT", atencion.get("rut", ""))
Entrada_conctato = campo("Contacto", atencion.get("telefono", ""))
Entrada_equipo = campo("Equipo", atencion.get("equipo", ""))
prueba = atencion.get("prueba_conjunta")
Entrada_prueba = campo("Prueba conjunta (paso 8)", prueba["resultado"] if prueba else "Sin registrar")

def bloquear():
    estado_final.configure(state="disabled")
    entrada_observacion.configure(state="disabled")
    boton_cerrar.configure(state="disabled", text="Atención cerrada")

def cerrar_atencion():
    if not atencion.get("prueba_conjunta"):
        mensaje.configure(text="No se puede cerrar: falta registrar la prueba conjunta (paso 8).", text_color="#7B0000")
        return
    eleccion = estado_final.get()
    detalle = entrada_observacion.get("1.0", "end").strip()
    if eleccion == ESTADOS[0]:
        mensaje.configure(text="Seleccione el estado final de la atención.", text_color="#7B0000")
        return
    if eleccion == "Entregado con observaciones" and detalle == "":
        mensaje.configure(text="Escriba los detalles vistos para entregar con observaciones.", text_color="#7B0000")
        return
    atencion["estado"] = "Cerrado"
    atencion["cierre"] = {"estado_final": eleccion, "detalles": detalle,
                          "fecha": datetime.now().strftime("%d/%m/%Y %H:%M")}
    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as f:
        json.dump(atencion, f, ensure_ascii=False, indent=2)
    mensaje.configure(text=f"Atención cerrada como «{eleccion}». Ya no se puede editar.", text_color="#0B5D2A")
    bloquear()

boton_cerrar.configure(command=cerrar_atencion)

# Si la atención ya estaba cerrada, se muestra bloqueada (criterio 2)
if atencion.get("estado") == "Cerrado" and atencion.get("cierre"):
    estado_final.set(atencion["cierre"]["estado_final"])
    entrada_observacion.insert("1.0", atencion["cierre"].get("detalles", ""))
    mensaje.configure(text="Esta atención está cerrada y no se puede editar.", text_color="#0B5D2A")
    bloquear()

ventana.mainloop()
