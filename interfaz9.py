
import customtkinter as ctk

ventana = ctk.CTk()

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

ventana.title("CIERRE DE LA CLINICA DE PC")
ventana.geometry("1000x900")
ventana.configure(fg_color="#F4F6FB")

ventana_lateral = ctk.CTkFrame(
    ventana,
    fg_color="#8C9CD3",
    width=480,
    height=650,
    corner_radius=15
)
ventana_lateral.pack(side="right", padx=10, pady=10)
ventana_lateral.pack_propagate(False)

etiqueta_titulo = ctk.CTkLabel(
    ventana_lateral,
    text="Estado Final del Equipo y Cierre",
    font=("Arial", 23, "bold"),
    text_color="#FFFFFF"
)
etiqueta_titulo.pack(pady=10)

etiqueta_observaciones = ctk.CTkLabel(
    ventana_lateral,
    text="Los detalles vistos son:",
    font=("Segoe UI", 16, "bold"),
    text_color="#FFFFFF"
)
etiqueta_observaciones.pack(pady=5)

entrada_observacion = ctk.CTkTextbox(
    ventana_lateral,
    width=400,
    height=120,
    wrap="word",
    fg_color="#FFFFFF",
    border_color="#B5C3C9"
)
entrada_observacion.pack(pady=5)

ventana_lateral2 = ctk.CTkFrame(
    ventana,
    fg_color="#EEF1F7",
    width=480,
    height=650,
    corner_radius=15
)
ventana_lateral2.pack(side="left", padx=10, pady=10)
ventana_lateral2.pack_propagate(False)

Etiqueta_Resumen_pc = ctk.CTkLabel(
    ventana_lateral2,
    text="RESUMEN DEL EQUIPO Y ATENCIÓN",
    font=("Arial", 21, "bold"),
    text_color="#263746"
)
Etiqueta_Resumen_pc.pack(pady=10)

Etiqueta_datos_propietario = ctk.CTkLabel(
    ventana_lateral2,
    text="Escribe que los datos del cliente",
    font=("Arial", 16, "bold"),
    text_color="#263746"
)
Etiqueta_datos_propietario.pack(pady=5)

Etiqueta_Nombre = ctk.CTkLabel(
    ventana_lateral2,
    text="Escriba Aquí el nombre del su nombre completo",
    font=("Arial", 16, "bold"),
    text_color="#263746"
)
Etiqueta_Nombre.pack(pady=5)

Entrada_Nombre = ctk.CTkEntry(
    ventana_lateral2,
    placeholder_text="Escriba nombre su nombre y su apellido: lorenzo Reyes",
    width=350
)
Entrada_Nombre.pack(pady=5)

Etiqueta_rut = ctk.CTkLabel(
    ventana_lateral2,
    text="Escriba Aquí su Rut",
    font=("Arial", 16, "bold"),
    text_color="#263746"
)
Etiqueta_rut.pack(pady=5)

Entrada_rut = ctk.CTkEntry(
    ventana_lateral2,
    placeholder_text="5829439-7",
    width=350
)
Entrada_rut.pack(pady=5)

Etiqueta_conctato = ctk.CTkLabel(
    ventana_lateral2,
    text="Conctacto",
    font=("Arial", 16, "bold"),
    text_color="#263746"
)
Etiqueta_conctato.pack(pady=5)

Entrada_conctato = ctk.CTkEntry(
    ventana_lateral2,
    placeholder_text="+56385928",
    width=350
)
Entrada_conctato.pack(pady=5)

frame_checklist = ctk.CTkFrame(
    ventana_lateral,
    width=420,
    height=180,
    fg_color="#F0F2FA",
    corner_radius=12
)
frame_checklist.pack(pady=5)
frame_checklist.pack_propagate(False)

titulo2 = ctk.CTkLabel(
    frame_checklist,
    text="CHECKLIST OPERATIVO DE LA CLINICA PC",
    font=("Arial", 12, "bold"),
    text_color="#263746"
)
titulo2.pack(pady=10)

opcion1 = ctk.CTkCheckBox(
    frame_checklist,
    text="Este Equipo enciende correctamente",
    text_color="#263746",
    fg_color="#8C9CD3",
    hover_color="#6578BC"
)
opcion1.pack(anchor="w", padx=15, pady=3)

opcion2 = ctk.CTkCheckBox(
    frame_checklist,
    text="Pantalla funciona correctamente",
    text_color="#263746",
    fg_color="#8C9CD3",
    hover_color="#6578BC"
)
opcion2.pack(anchor="w", padx=15, pady=3)

opcion3 = ctk.CTkCheckBox(
    frame_checklist,
    text="El teclado funciona correctamente",
    text_color="#263746",
    fg_color="#8C9CD3",
    hover_color="#6578BC"
)
opcion3.pack(anchor="w", padx=15, pady=3)

opcion4 = ctk.CTkCheckBox(
    frame_checklist,
    text="Conexiones verificadas",
    text_color="#263746",
    fg_color="#8C9CD3",
    hover_color="#6578BC"
)
opcion4.pack(anchor="w", padx=15, pady=3)

ventana.mainloop()
