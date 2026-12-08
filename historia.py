import customtkinter as ctk 

ventana = ctk.CTk()

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")

ventana.title("CIERRE DE LA CLINICA DE PC")
ventana.geometry("1000x900")
ventana.configure(fg_color="#FFFFFF")

ventana_lateral = ctk.CTkFrame(
    ventana, 
    fg_color="#8C9CD3",
    width=480,
    height=650,
    corner_radius=15
)
ventana_lateral.pack(side="right", fill="y")
ventana_lateral.pack_propagate(False)

etiqueta_titulo = ctk.CTkLabel(
    ventana_lateral, 
    text="Estado Final del Equipo y Cierre",
    font=("Arial", 23, "bold"),
)
etiqueta_titulo.pack(pady=10)

etiqueta_observaciones = ctk.CTkLabel(
    ventana_lateral, 
    text="Los detalles vistos son: ",
    font=("Segoe UI", 16, "bold"),
)
etiqueta_observaciones.pack(pady=10)

entrada_observacion = ctk.CTkTextbox(
    ventana_lateral, 
    width=400,
    height=200,
    wrap="word"
)
entrada_observacion.pack(pady=10)


ventana_lateral2 = ctk.CTkFrame(
    ventana, 
    fg_color="#B5C3C9",
    width=480,
    height=650,
    corner_radius=15
)
ventana_lateral2.pack(side="left", fill="y")
ventana_lateral2.pack_propagate(False)

Etiqueta_Resumen_pc = ctk.CTkLabel(
    ventana_lateral2, 
    text="RESUMEN DEL EQUIPO Y ATENCIÓN",
    font=("Arial", 21, "bold"),
)
Etiqueta_Resumen_pc.pack(pady=10)

Etiqueta_datos_propietario = ctk.CTkLabel(
    ventana_lateral2, 
    text="Escribe que los datos del cliente",
    font=("Arial", 16, "bold")
)
Etiqueta_datos_propietario.pack(pady=10)

Etiqueta_Nombre = ctk.CTkLabel(
    ventana_lateral2, 
    text="Escriba Aquí el nombre del su nombre completo",
    font=("Arial", 16, "bold")
)
Etiqueta_Nombre.pack(pady=10)

Entrada_Nombre = ctk.CTkEntry(
    ventana_lateral2, 
    placeholder_text="Escriba nombre su nombre y su apellido: lorenzo Reyes"
)
Entrada_Nombre.pack(pady=10)

Etiqueta_rut = ctk.CTkLabel(
    ventana_lateral2, 
    text="Escriba Aquí su Rut",
    font=("Arial", 16, "bold")
)
Etiqueta_rut.pack(pady=10)

Entrada_rut = ctk.CTkEntry(
    ventana_lateral2, 
    placeholder_text="5829439-7",
)
Entrada_rut.pack(pady=10)

Etiqueta_conctato = ctk.CTkLabel(
    ventana_lateral2,
    text="Conctacto",
    font=("Arial", 16, "bold"),
)
Etiqueta_conctato.pack(side="left",  padx=10)

Entrada_conctato = ctk.CTkEntry(
    ventana_lateral2,
    placeholder_text="+56385928",
    width=200
)
Entrada_conctato.pack(side="left", padx=5)




ventana.mainloop()
