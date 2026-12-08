import customtkinter as ctk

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


# CONTENEDOR DE LOS DOS PANELES

contenedor_paneles = ctk.CTkFrame(
    ventana,
    fg_color="transparent"
)
contenedor_paneles.pack(
    fill="both",
    expand=True,
    padx=30,
    pady=30
)
panel_cliente = ctk.CTkFrame(
    contenedor_paneles,
    fg_color="#FFFFFF",
    width=400,
    height=500,
    corner_radius=15
)
panel_cliente.pack(side="left", anchor="n")
panel_cliente.pack_propagate(False)


etiqueta_nombre_cliente = ctk.CTkLabel(
    panel_cliente,
    text="Escriba aquí su nombre completo",
    font=("Arial", 16, "bold"),
    width=250
)
etiqueta_nombre_cliente.pack(pady=10)

entrada_nombre_cliente = ctk.CTkEntry(
    panel_cliente,
    placeholder_text="Escriba su nombre",
    width=280
)
entrada_nombre_cliente.pack(pady=10)

etiqueta_rut = ctk.CTkLabel(
    panel_cliente,
    text="Escriba aquí su RUT",
    font=("Arial", 15, "bold"),
    width=250
)
etiqueta_rut.pack(pady=10)

entrada_rut = ctk.CTkEntry(
    panel_cliente,
    placeholder_text="223942844-6",
    width=280
)
entrada_rut.pack(pady=10)

etiqueta_telefono = ctk.CTkLabel(
    panel_cliente, 
    text="Escriba aqui su numero de telefono",
    font=("Arial", 16, "bold")
)
etiqueta_telefono.pack(pady=10)

entrada_telefono = ctk.CTkEntry(
    panel_cliente,
    placeholder_text="Ejemp +5602849",
    width=280
)
entrada_telefono.pack(pady=10)

numero_atención = ctk.CTkLabel(
    panel_cliente,
    text="Numero de cliente Asignado por el sistema",
    font=("Arial", 16, "bold"),
)

numero_atención.pack(pady=10)

numero_atención = ctk.CTkEntry(
    panel_cliente,
    width=280,
    state="readonly"
)
numero_atención.pack(pady=10)


boton_cliente = ctk.CTkButton(
    panel_cliente,
    text="Registrar cliente",
    width=200,
    height=40
)
boton_cliente.pack(pady=15)

panel_computador = ctk.CTkFrame(
    contenedor_paneles,
    fg_color="#F6F6F8",
    width=400,
    height=500,
    corner_radius=15
)
panel_computador.pack(side="right", anchor="n")
panel_computador.pack_propagate(False)


etiqueta_tipo_computador = ctk.CTkLabel(
    panel_computador,
    text="Escriba aquí el modelo del computador",
    font=("Arial", 16, "bold")
)
etiqueta_tipo_computador.pack(pady=10)

entrada_tipo_computador = ctk.CTkEntry(
    panel_computador,
    placeholder_text="Lenovo / Asus / Mac",
    width=280
)
entrada_tipo_computador.pack(pady=10)

Estado_actual = ctk.CTkLabel(
    panel_computador,
    text="En que estado llego el equipo",
    font=("Arial", 16, "bold"),
)
Estado_actual.pack(pady=10)

Entrada_actual_pc = ctk.CTkEntry(
    panel_computador,
    placeholder_text="Descripción actual del pc",
    width=250,
)
Entrada_actual_pc.pack(pady=10)

Etiqueta_servicio_tecnico = ctk.CTkLabel(
    panel_computador,
    text="Seleciona el tipo de servicio",
    font=("Arial", 16, "bold"),
)
Etiqueta_servicio_tecnico.pack(pady=10)

opaciones = ctk.CTkOptionMenu(
    panel_computador,
    values=[
        "Limpieza",
        "Revisión Técnica",
        "Formateo",
        "Reparación",
        "Instalación de Programción",
    ],
    width=280
)
opaciones.pack(pady=10)

ventana.mainloop()
