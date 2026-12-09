# Interfaz 1 - Inscripcion por QR (diseño original: Victoria Soza, historia2.py)
# Historias: HU-01, HU-02, HU-03 | Casos de uso: CU-01, CU-02, CU-03 | Requisitos: RF-01 a RF-04
# Actor: Propietario
# Criterios que se agregan:
#   HU-01: campo obligatorio vacio -> se marca y no se envia; al enviar se muestra el numero de inscripcion.
#   HU-02: boton Agregar dispositivo; sin servicio elegido no se puede enviar.
#   HU-03: sin consentimiento no se envia; al aceptar se guarda la fecha y hora.

import customtkinter as ctk
import json, os, re, subprocess, sys
from datetime import datetime

CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_DATOS = os.path.join(CARPETA, "atencion_demo.json")
SERVICIOS = ["Seleccione un servicio", "Mantención Física", "Mantención Lógica", "Formateo"]
dispositivos = []

def rut_valido(rut):
    rut = rut.replace(".", "").replace(" ", "").upper()
    if not re.fullmatch(r"\d{7,8}-[\dK]", rut):
        return False
    cuerpo, dv = rut.split("-")
    suma, factor = 0, 2
    for d in reversed(cuerpo):
        suma += int(d) * factor
        factor = 2 if factor == 7 else factor + 1
    resto = 11 - (suma % 11)
    esperado = "0" if resto == 11 else "K" if resto == 10 else str(resto)
    return dv == esperado

def abrir_pantalla(nombre_archivo):
    ruta = os.path.join(CARPETA, nombre_archivo)
    if os.path.exists(ruta):
        subprocess.Popen([sys.executable, ruta])
        ventana.destroy()
    else:
        mensaje.configure(text="No se encontró " + nombre_archivo, text_color="#FF8A80")

ventana = ctk.CTk()

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")

ventana.title("Interfaz clinica del pc")
ventana.geometry("1000x900")
ventana.configure(fg_color="#09435E")

ventana_lateral = ctk.CTkFrame(
    ventana,
    fg_color="#0DD2F5",
    width=180,
    height=80,
    corner_radius=15
)
ventana_lateral.pack(side="top", fill="x")
ventana_lateral.pack_propagate(False)

titulo = ctk.CTkLabel(
    ventana_lateral,
    text="CLINICA DEL PC",
    font=("Arial", 23, "bold"),
    text_color="#FFFFFF"
)
titulo.pack(pady=20)

subtitulo = ctk.CTkLabel(ventana, text="Paso 1 · Inscripción del propietario",
                         font=("Arial", 20, "bold"), text_color="#FFFFFF")
subtitulo.pack(pady=(12, 0))

# CONTENEDOR DE LOS DOS PANELES

contenedor_paneles = ctk.CTkFrame(
    ventana,
    fg_color="transparent"
)
contenedor_paneles.pack(
    fill="x",
    padx=30,
    pady=(12, 6)
)
panel_cliente = ctk.CTkFrame(
    contenedor_paneles,
    fg_color="#FFFFFF",
    width=440,
    height=560,
    corner_radius=15
)
panel_cliente.pack(side="left", anchor="n")
panel_cliente.pack_propagate(False)

etiqueta_nombre_cliente = ctk.CTkLabel(
    panel_cliente,
    text="Escriba aquí su nombre completo *",
    font=("Arial", 16, "bold"),
    text_color="#333333",
    width=250
)
etiqueta_nombre_cliente.pack(pady=(14, 4))

entrada_nombre_cliente = ctk.CTkEntry(
    panel_cliente,
    placeholder_text="Escriba su nombre",
    width=280
)
entrada_nombre_cliente.pack(pady=(0, 8))

etiqueta_rut = ctk.CTkLabel(
    panel_cliente,
    text="Escriba aquí su RUT *",
    font=("Arial", 15, "bold"),
    text_color="#333333",
    width=250
)
etiqueta_rut.pack(pady=(6, 4))

entrada_rut = ctk.CTkEntry(
    panel_cliente,
    placeholder_text="12345678-5",
    width=280
)
entrada_rut.pack(pady=(0, 8))

etiqueta_telefono = ctk.CTkLabel(
    panel_cliente,
    text="Escriba aquí su número de teléfono *",
    font=("Arial", 16, "bold"),
    text_color="#333333"
)
etiqueta_telefono.pack(pady=(6, 4))

entrada_telefono = ctk.CTkEntry(
    panel_cliente,
    placeholder_text="Ej: +56 9 1234 5678",
    width=280
)
entrada_telefono.pack(pady=(0, 8))

etiqueta_correo = ctk.CTkLabel(
    panel_cliente,
    text="Escriba aquí su correo *",
    font=("Arial", 16, "bold"),
    text_color="#333333"
)
etiqueta_correo.pack(pady=(6, 4))

entrada_correo = ctk.CTkEntry(
    panel_cliente,
    placeholder_text="Ej: nombre@correo.cl",
    width=280
)
entrada_correo.pack(pady=(0, 8))

etiqueta_numero = ctk.CTkLabel(
    panel_cliente,
    text="Número de cliente asignado por el sistema",
    font=("Arial", 16, "bold"),
    text_color="#333333"
)
etiqueta_numero.pack(pady=(6, 4))

numero_atencion = ctk.CTkEntry(
    panel_cliente,
    width=280,
    state="readonly"
)
numero_atencion.pack(pady=(0, 8))

consentimiento = ctk.CTkCheckBox(
    panel_cliente,
    text="Acepto el tratamiento de mis datos personales\npara la atención en la Clínica del PC (Ley 19.628) *",
    text_color="#333333",
    font=("Arial", 12)
)
consentimiento.pack(pady=(8, 8), padx=20)

boton_cliente = ctk.CTkButton(
    panel_cliente,
    text="Registrar cliente",
    width=200,
    height=40
)
boton_cliente.pack(pady=10)

panel_computador = ctk.CTkFrame(
    contenedor_paneles,
    fg_color="#F6F6F8",
    width=440,
    height=560,
    corner_radius=15
)
panel_computador.pack(side="right", anchor="n")
panel_computador.pack_propagate(False)

etiqueta_tipo_computador = ctk.CTkLabel(
    panel_computador,
    text="Escriba aquí el modelo del computador *",
    font=("Arial", 16, "bold"),
    text_color="#333333"
)
etiqueta_tipo_computador.pack(pady=(14, 4))

entrada_tipo_computador = ctk.CTkEntry(
    panel_computador,
    placeholder_text="Lenovo / Asus / Mac",
    width=280
)
entrada_tipo_computador.pack(pady=(0, 8))

Estado_actual = ctk.CTkLabel(
    panel_computador,
    text="En qué estado llegó el equipo",
    font=("Arial", 16, "bold"),
    text_color="#333333"
)
Estado_actual.pack(pady=(6, 4))

Entrada_actual_pc = ctk.CTkEntry(
    panel_computador,
    placeholder_text="Descripción actual del pc",
    width=280,
)
Entrada_actual_pc.pack(pady=(0, 8))

Etiqueta_servicio_tecnico = ctk.CTkLabel(
    panel_computador,
    text="Seleccione el tipo de servicio *",
    font=("Arial", 16, "bold"),
    text_color="#333333"
)
Etiqueta_servicio_tecnico.pack(pady=(6, 4))

opciones = ctk.CTkOptionMenu(
    panel_computador,
    values=SERVICIOS,
    width=280
)
opciones.set(SERVICIOS[0])
opciones.pack(pady=(0, 10))

def leer_dispositivo():
    modelo = entrada_tipo_computador.get().strip()
    servicio = opciones.get()
    if modelo == "" and servicio == SERVICIOS[0]:
        return None, ""
    if modelo == "":
        return None, "Escriba el modelo del computador."
    if servicio == SERVICIOS[0]:
        return None, "Elija el tipo de servicio del equipo (HU-02)."
    return {"modelo": modelo, "estado": Entrada_actual_pc.get().strip(), "servicio": servicio}, ""

def agregar_dispositivo():
    disp, error = leer_dispositivo()
    if disp is None:
        mensaje.configure(text=error or "Complete el modelo y el servicio del equipo.", text_color="#FF8A80")
        return
    dispositivos.append(disp)
    entrada_tipo_computador.delete(0, "end")
    Entrada_actual_pc.delete(0, "end")
    opciones.set(SERVICIOS[0])
    pintar_dispositivos()
    mensaje.configure(text="Dispositivo agregado. Puede agregar otro o registrar.", text_color="#FFFFFF")

boton_agregar = ctk.CTkButton(
    panel_computador,
    text="+ Agregar dispositivo",
    width=200,
    height=36,
    fg_color="#8C9CD3",
    hover_color="#6F80BE",
    command=agregar_dispositivo
)
boton_agregar.pack(pady=(4, 10))

ctk.CTkLabel(panel_computador, text="Dispositivos registrados", font=("Arial", 15, "bold"),
             text_color="#333333").pack(pady=(6, 4))
lista_dispositivos = ctk.CTkLabel(panel_computador, text="Ninguno todavía.", font=("Arial", 13),
                                  text_color="#555555", justify="left")
lista_dispositivos.pack(pady=(0, 10))

def pintar_dispositivos():
    if not dispositivos:
        lista_dispositivos.configure(text="Ninguno todavía.")
    else:
        lista_dispositivos.configure(text="\n".join(f"{i+1}. {d['modelo']} · {d['servicio']}" for i, d in enumerate(dispositivos)))

mensaje = ctk.CTkLabel(ventana, text="", font=("Arial", 14, "bold"), text_color="#FFFFFF", wraplength=900)
mensaje.pack(pady=(4, 4))

def registrar_cliente():
    faltan = []
    campos = [(entrada_nombre_cliente, "nombre"), (entrada_rut, "RUT"), (entrada_telefono, "teléfono"), (entrada_correo, "correo")]
    for entrada, nombre in campos:
        entrada.configure(border_color="#979DA2")
        if entrada.get().strip() == "":
            entrada.configure(border_color="#E74C3C")
            faltan.append(nombre)
    if faltan:
        mensaje.configure(text="Faltan datos obligatorios: " + ", ".join(faltan) + ".", text_color="#FF8A80")
        return
    if not rut_valido(entrada_rut.get()):
        entrada_rut.configure(border_color="#E74C3C")
        mensaje.configure(text="El RUT no es válido. Escríbalo sin puntos y con guion, por ejemplo 12345678-5.", text_color="#FF8A80")
        return
    if "@" not in entrada_correo.get() or "." not in entrada_correo.get().split("@")[-1]:
        entrada_correo.configure(border_color="#E74C3C")
        mensaje.configure(text="El correo no es válido. Ejemplo: nombre@correo.cl", text_color="#FF8A80")
        return
    disp, error = leer_dispositivo()
    if error:
        mensaje.configure(text=error, text_color="#FF8A80")
        return
    if not dispositivos and not disp:
        mensaje.configure(text="Registre al menos un dispositivo con su servicio.", text_color="#FF8A80")
        return
    if not consentimiento.get():
        mensaje.configure(text="Debe aceptar el tratamiento de sus datos para enviar la inscripción (HU-03).", text_color="#FF8A80")
        return
    if disp:
        dispositivos.append(disp)
        entrada_tipo_computador.delete(0, "end")
        Entrada_actual_pc.delete(0, "end")
        opciones.set(SERVICIOS[0])
        pintar_dispositivos()
    ahora = datetime.now()
    numero = "AT-0001"
    numero_atencion.configure(state="normal")
    numero_atencion.delete(0, "end")
    numero_atencion.insert(0, numero)
    numero_atencion.configure(state="readonly")
    datos = {
        "codigo": numero,
        "propietario": entrada_nombre_cliente.get().strip(),
        "rut": entrada_rut.get().strip(),
        "telefono": entrada_telefono.get().strip(),
        "correo": entrada_correo.get().strip(),
        "dispositivos": dispositivos,
        "equipo": dispositivos[0]["modelo"],
        "servicio": dispositivos[0]["servicio"],
        "consentimiento": ahora.strftime("%d/%m/%Y %H:%M"),
        "estado": "Inscrito",
        "contactos": [],
    }
    if os.path.exists(ARCHIVO_DATOS):
        with open(ARCHIVO_DATOS, encoding="utf-8") as f:
            anterior = json.load(f)
        anterior.update(datos)
        datos = anterior
    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)
    mensaje.configure(text=f"Inscripción enviada. Su número es {numero}.", text_color="#FFFFFF")
    boton_siguiente.configure(state="normal", fg_color="#1E8449")

boton_cliente.configure(command=registrar_cliente)

boton_siguiente = ctk.CTkButton(ventana, text="Siguiente: Recepción  >", width=220, height=40, state="disabled",
                                fg_color="#7F8C8D", hover_color="#196F3D", text_color_disabled="#D5D8DC",
                                command=lambda: abrir_pantalla("interfaz2_recepcion.py"))
boton_siguiente.pack(pady=(2, 10))

ventana.mainloop()
