import customtkinter as ctk
from tkinter import messagebox
import json
import os

ctk.set_appearance_mode("System")  
ctk.set_default_color_theme("blue")  

class AppSistemaAcademico(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("UNIFRANZ - Gestión Académica y Organización Estudiantil")
        self.geometry("1000x800")
        self.resizable(False, False)

        # Archivo local JSON para persistencia completa
        self.archivo_datos = "base_datos_academica.json"
        self.materias = ["Programación", "Cálculo I", "Física General", "Álgebra Lineal", "Estructura de Datos"]
        
        # Variables de control internas
        self.ocultar_entregadas = False
        self.usuario_actual = None 

        # Cargar base de datos local
        self.inicializar_base_datos()
        self.cargar_datos_json()

        self.contenedor = ctk.CTkFrame(self)
        self.contenedor.pack(fill="both", expand=True, padx=20, pady=20)

        # Arranca directo en el menú de selección de cuentas
        self.mostrar_menu_principal()

    # =========================================================================
    # PERSISTENCIA Y GESTIÓN DEL ARCHIVO JSON
    # =========================================================================
    def inicializar_base_datos(self):
        """Crea la estructura inicial si el archivo no existe."""
        if not os.path.exists(self.archivo_datos):
            estructura_inicial = {
                "usuarios": [
                    {"nombre": "Cristian", "contrasena": "unifranz123", "rol": "Estudiante"},
                    {"nombre": "Ruben Soria", "contrasena": "docente2026", "rol": "Docente"}
                ],
                "actividades": [
                    {"materia": "Programación", "tipo": "Proyecto", "descripcion": "Avance del software de gestión", "fecha": "2026-06-25", "estado": "Pendiente"},
                    {"materia": "Cálculo I", "tipo": "Examen Parcial", "descripcion": "Segundo Parcial - Integrales", "fecha": "2026-06-22", "estado": "Pendiente"},
                    {"materia": "Física General", "tipo": "Laboratorio", "descripcion": "Informe de cinemática", "fecha": "2026-06-19", "estado": "Entregado"}
                ]
            }
            with open(self.archivo_datos, 'w', encoding='utf-8') as archivo:
                json.dump(estructura_inicial, archivo, indent=4, ensure_ascii=False)

    def cargar_datos_json(self):
        try:
            with open(self.archivo_datos, 'r', encoding='utf-8') as archivo:
                datos = json.load(archivo)
                self.usuarios_registrados = datos.get("usuarios", [])
                self.actividades = datos.get("actividades", [])
        except Exception as e:
            messagebox.showerror("Error de Carga", f"No se pudo leer el archivo: {e}")
            self.usuarios_registrados = []
            self.actividades = []

    def guardar_datos_json(self):
        try:
            todo_el_sistema = {
                "usuarios": self.usuarios_registrados,
                "actividades": self.actividades
            }
            with open(self.archivo_datos, 'w', encoding='utf-8') as archivo:
                json.dump(todo_el_sistema, archivo, indent=4, ensure_ascii=False)
        except Exception as e:
            messagebox.showerror("Error de Guardado", f"No se salvaron los cambios: {e}")

    def limpiar_pantalla(self):
        for widget in self.contenedor.winfo_children():
            widget.destroy()

    # =========================================================================
    # INTERFAZ: MENÚ DE BIENVENIDA
    # =========================================================================
    def mostrar_menu_principal(self):
        self.limpiar_pantalla()
        self.usuario_actual = None

        lbl_uni = ctk.CTkLabel(self.contenedor, text="UNIVERSIDAD PRIVADA FRANZ TAMAYO", font=("Arial", 16, "bold"))
        lbl_uni.pack(pady=(15, 2))
        
        # Corregido: Quitamos el argumento erróneo 'italic=True' de CTkFont
        lbl_facultad = ctk.CTkLabel(self.contenedor, text="Facultad de Ingeniería - Sistema de Organización Académica", font=("Arial", 12, "italic"))
        lbl_facultad.pack(pady=(0, 25))

        card_menu = ctk.CTkFrame(self.contenedor, width=420, height=340, corner_radius=15)
        card_menu.pack(expand=True)
        card_menu.pack_propagate(False)

        lbl_bienvenida = ctk.CTkLabel(card_menu, text="¡Bienvenido a tu\nSalvavidas Académico!", font=("Arial", 20, "bold"))
        lbl_bienvenida.pack(pady=(35, 10))

        lbl_instruccion = ctk.CTkLabel(card_menu, text="Selecciona una opción para continuar:", font=("Arial", 13))
        lbl_instruccion.pack(pady=(0, 25))

        btn_ir_login = ctk.CTkButton(card_menu, text="Acceder con Cuenta Existente", font=("Arial", 14, "bold"),
                                     height=45, fg_color="#2980B9", hover_color="#2471A3", command=self.mostrar_login)
        btn_ir_login.pack(fill="x", padx=40, pady=10)

        btn_ir_registro = ctk.CTkButton(card_menu, text="Registrar Nueva Cuenta", font=("Arial", 14, "bold"),
                                       height=45, fg_color="#E67E22", hover_color="#D35400", command=self.mostrar_registro)
        btn_ir_registro.pack(fill="x", padx=40, pady=10)

        lbl_creditos = ctk.CTkLabel(self.contenedor, text="Desarrollado por: J. Aro | J. Cosme | C. Gutierrez | M. Zenteno", font=("Arial", 11))
        lbl_creditos.pack(side="bottom", pady=5)

    # =========================================================================
    # INTERFAZ: INICIO DE SESIÓN
    # =========================================================================
    def mostrar_login(self):
        self.limpiar_pantalla()

        card_login = ctk.CTkFrame(self.contenedor, width=420, height=400, corner_radius=15)
        card_login.pack(expand=True)
        card_login.pack_propagate(False)

        lbl_titulo = ctk.CTkLabel(card_login, text="Inicio de Sesión", font=("Arial", 20, "bold"))
        lbl_titulo.pack(pady=(25, 20))

        lbl_user = ctk.CTkLabel(card_login, text="Nombre de Usuario:", font=("Arial", 12, "bold"))
        lbl_user.pack(anchor="w", padx=45, pady=2)
        self.entry_login_user = ctk.CTkEntry(card_login, width=330, placeholder_text="Tu usuario")
        self.entry_login_user.pack(padx=45, pady=5)

        lbl_pass = ctk.CTkLabel(card_login, text="Contraseña:", font=("Arial", 12, "bold"))
        lbl_pass.pack(anchor="w", padx=45, pady=2)
        self.entry_login_pass = ctk.CTkEntry(card_login, width=330, placeholder_text="••••••••••••", show="*")
        self.entry_login_pass.pack(padx=45, pady=5)

        btn_ingresar = ctk.CTkButton(card_login, text="Ingresar al Sistema", font=("Arial", 13, "bold"),
                                     height=40, fg_color="#2ECC71", hover_color="#27AE60", command=self.procesar_login)
        btn_ingresar.pack(fill="x", padx=45, pady=20)

        btn_volver = ctk.CTkButton(card_login, text="Volver Atrás", font=("Arial", 12),
                                   height=30, fg_color="#7F8C8D", hover_color="#95A5A6", command=self.mostrar_menu_principal)
        btn_volver.pack(fill="x", padx=45, pady=5)

    def procesar_login(self):
        user = self.entry_login_user.get().strip()
        password = self.entry_login_pass.get().strip()

        if not user or not password:
            messagebox.showwarning("Campos Vacíos", "Por favor completa todos los campos.")
            return

        usuario_encontrado = None
        for u in self.usuarios_registrados:
            if u["nombre"].lower() == user.lower() and u["contrasena"] == password:
                usuario_encontrado = u
                break

        if usuario_encontrado:
            self.usuario_actual = usuario_encontrado
            if usuario_encontrado["rol"] == "Estudiante":
                self.mostrar_estudiante()
            elif usuario_encontrado["rol"] == "Docente":
                self.mostrar_docente()
        else:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos.")

    # =========================================================================
    # INTERFAZ: REGISTRO DE NUEVAS CUENTAS
    # =========================================================================
    def mostrar_registro(self):
        self.limpiar_pantalla()

        card_registro = ctk.CTkFrame(self.contenedor, width=420, height=440, corner_radius=15)
        card_registro.pack(expand=True)
        card_registro.pack_propagate(False)

        lbl_titulo = ctk.CTkLabel(card_registro, text="Registro de Usuario", font=("Arial", 20, "bold"))
        lbl_titulo.pack(pady=(20, 15))

        lbl_rol = ctk.CTkLabel(card_registro, text="Selecciona tu Rol Académico:", font=("Arial", 12, "bold"))
        lbl_rol.pack(anchor="w", padx=45, pady=2)
        self.combo_registro_rol = ctk.CTkComboBox(card_registro, width=330, values=["Estudiante", "Docente"])
        self.combo_registro_rol.pack(padx=45, pady=5)
        self.combo_registro_rol.set("Estudiante")

        lbl_user = ctk.CTkLabel(card_registro, text="Crea un Nombre de Usuario:", font=("Arial", 12, "bold"))
        lbl_user.pack(anchor="w", padx=45, pady=2)
        self.entry_reg_user = ctk.CTkEntry(card_registro, width=330, placeholder_text="Ej: Cristian Gutierrez")
        self.entry_reg_user.pack(padx=45, pady=5)

        lbl_pass = ctk.CTkLabel(card_registro, text="Asigna una Contraseña:", font=("Arial", 12, "bold"))
        lbl_pass.pack(anchor="w", padx=45, pady=2)
        self.entry_reg_pass = ctk.CTkEntry(card_registro, width=330, placeholder_text="Mínimo 4 caracteres", show="*")
        self.entry_reg_pass.pack(padx=45, pady=5)

        btn_guardar = ctk.CTkButton(card_registro, text="Confirmar y Guardar Registro", font=("Arial", 13, "bold"),
                                    height=40, fg_color="#E67E22", hover_color="#D35400", command=self.procesar_registro)
        btn_guardar.pack(fill="x", padx=45, pady=20)

        btn_volver = ctk.CTkButton(card_registro, text="Cancelar y Volver", font=("Arial", 12),
                                   height=30, fg_color="#7F8C8D", hover_color="#95A5A6", command=self.mostrar_menu_principal)
        btn_volver.pack(fill="x", padx=45, pady=5)

    def procesar_registro(self):
        rol = self.combo_registro_rol.get()
        user = self.entry_reg_user.get().strip()
        password = self.entry_reg_pass.get().strip()

        if not user or not password:
            messagebox.showwarning("Incompleto", "Por favor rellena todos los campos.")
            return

        for u in self.usuarios_registrados:
            if u["nombre"].lower() == user.lower():
                messagebox.showerror("Error", "Este nombre de usuario ya se encuentra registrado.")
                return

        nuevo_usuario = {
            "nombre": user,
            "contrasena": password,
            "rol": rol
        }
        
        self.usuarios_registrados.append(nuevo_usuario)
        self.guardar_datos_json()

        messagebox.showinfo("Éxito", f"Cuenta de {rol} creada para '{user}'.")
        self.mostrar_menu_principal()

    # =========================================================================
    # INTERFAZ: PANEL DEL ESTUDIANTE
    # =========================================================================
    def mostrar_estudiante(self):
        self.limpiar_pantalla()

        top_bar = ctk.CTkFrame(self.contenedor, height=50, fg_color="transparent")
        top_bar.pack(fill="x", pady=(0, 15))

        lbl_panel = ctk.CTkLabel(top_bar, text=f"PANEL ESTUDIANTE: {self.usuario_actual['nombre'].upper()}", font=("Arial", 16, "bold"), text_color="#E67E22")
        lbl_panel.pack(side="left", padx=5)

        btn_salir = ctk.CTkButton(top_bar, text="Cerrar Sesión", width=110, fg_color="#7F8C8D", hover_color="#95A5A6", command=self.mostrar_menu_principal)
        btn_salir.pack(side="right", padx=5)

        cuerpo = ctk.CTkFrame(self.contenedor, fg_color="transparent")
        cuerpo.pack(fill="both", expand=True)

        col_izq = ctk.CTkFrame(cuerpo, corner_radius=10)
        col_izq.pack(side="left", fill="both", expand=True, padx=(0, 10))

        fila_control = ctk.CTkFrame(col_izq, fg_color="transparent")
        fila_control.pack(fill="x", padx=10, pady=(10, 5))

        lbl_cronograma = ctk.CTkLabel(fila_control, text="Cronograma de Actividades", font=("Arial", 14, "bold"))
        lbl_cronograma.pack(side="left")

        texto_filtro = "Mostrar Todas" if self.ocultar_entregadas else "Ocultar Entregadas"
        self.btn_filtrar = ctk.CTkButton(fila_control, text=texto_filtro, width=130, height=26, 
                                         fg_color="#34495E", hover_color="#2C3E50", font=("Arial", 11, "bold"),
                                         command=self.conmutar_filtro_tareas)
        self.btn_filtrar.pack(side="right")

        leyenda = ctk.CTkLabel(col_izq, text="Saturación por fecha: 🟢 1 tarea | 🟡 2-3 tareas | 🔴 4+ tareas", font=("Arial", 11, "italic"))
        leyenda.pack(pady=(0, 5))

        self.zona_scroll = ctk.CTkScrollableFrame(col_izq, width=460, height=360)
        self.zona_scroll.pack(fill="both", expand=True, padx=10, pady=(0, 10))

        self.col_der = ctk.CTkFrame(cuerpo, width=280, corner_radius=10)
        self.col_der.pack(side="right", fill="both", padx=(10, 0))
        self.col_der.pack_propagate(False)

        lbl_entrega = ctk.CTkLabel(self.col_der, text="Simular Entrega de Tarea", font=("Arial", 14, "bold"))
        lbl_entrega.pack(pady=15)

        self.combo_entregas = ctk.CTkComboBox(self.col_der, width=240, values=[])
        self.combo_entregas.pack(padx=15, pady=5)

        btn_entregar = ctk.CTkButton(self.col_der, text="Marcar como Entregado", fg_color="#2ECC71", hover_color="#27AE60", font=("Arial", 13, "bold"), command=self.procesar_entrega)
        btn_entregar.pack(padx=15, pady=25, fill="x")

        self.actualizar_interfaz_estudiante()

    def conmutar_filtro_tareas(self):
        self.ocultar_entregadas = not self.ocultar_entregadas
        self.btn_filtrar.configure(text="Mostrar Todas" if self.ocultar_entregadas else "Ocultar Entregadas")
        self.actualizar_interfaz_estudiante()

    def actualizar_interfaz_estudiante(self):
        for widget in self.zona_scroll.winfo_children():
            widget.destroy()

        conteo_fechas = {}
        for act in self.actividades:
            if self.ocultar_entregadas and act["estado"] == "Entregado":
                continue
            fecha = act["fecha"]
            conteo_fechas[fecha] = conteo_fechas.get(fecha, 0) + 1

        for act in self.actividades:
            if self.ocultar_entregadas and act["estado"] == "Entregado":
                continue

            fecha_act = act["fecha"]
            total_del_dia = conteo_fechas.get(fecha_act, 1)

            if total_del_dia >= 4:
                color_borde = "#E74C3C"
                ancho_borde = 2
            elif total_del_dia >= 2:
                color_borde = "#F1C40F"
                ancho_borde = 2
            else:
                color_borde = "#2ECC71"
                ancho_borde = 1.5

            tarjeta = ctk.CTkFrame(
                self.zona_scroll, 
                corner_radius=8, 
                border_width=ancho_borde,
                border_color=color_borde,
                fg_color="#34495E" if ctk.get_appearance_mode() == "Dark" else "#EAEDED"
            )
            tarjeta.pack(fill="x", pady=6, padx=5)

            lbl_m = ctk.CTkLabel(tarjeta, text=f"[{act['materia'].upper()}]", font=("Arial", 11, "bold"), text_color="#3498DB")
            lbl_m.grid(row=0, column=0, padx=10, pady=(5, 2), sticky="w")

            lbl_t = ctk.CTkLabel(tarjeta, text=act['tipo'], font=("Arial", 12, "bold"))
            lbl_t.grid(row=0, column=1, padx=10, pady=(5, 2), sticky="e")

            lbl_d = ctk.CTkLabel(tarjeta, text=act['descripcion'], font=("Arial", 13), wraplength=240, justify="left")
            lbl_d.grid(row=1, column=0, columnspan=2, padx=10, pady=3, sticky="w")

            lbl_f = ctk.CTkLabel(tarjeta, text=f"Vence: {act['fecha']}", font=("Arial", 11, "italic"))
            lbl_f.grid(row=2, column=0, padx=10, pady=(2, 5), sticky="w")

            color_status = "#2ECC71" if act['estado'] == "Entregado" else "#E74C3C"
            lbl_e = ctk.CTkLabel(tarjeta, text=act['estado'], text_color=color_status, font=("Arial", 11, "bold"))
            lbl_e.grid(row=2, column=1, padx=10, pady=(2, 5), sticky="e")

        pendientes = [f"{a['materia']} - {a['tipo']}" for a in self.actividades if a['estado'] == "Pendiente"]
        if pendientes:
            self.combo_entregas.configure(values=pendientes)
            self.combo_entregas.set(pendientes[0])
        else:
            self.combo_entregas.configure(values=["No hay tareas pendientes"])
            self.combo_entregas.set("No hay tareas pendientes")

    def procesar_entrega(self):
        seleccion = self.combo_entregas.get()
        if seleccion == "No hay tareas pendientes" or not seleccion:
            messagebox.showwarning("Aviso", "No hay tarea seleccionada.")
            return

        for act in self.actividades:
            identificador_combo = f"{act['materia']} - {act['tipo']}"
            if identificador_combo == seleccion and act['estado'] == "Pendiente":
                act['estado'] = "Entregado"
                self.guardar_datos_json()
                messagebox.showinfo("¡Éxito!", "Tarea marcada como entregada.")
                break
        self.actualizar_interfaz_estudiante()

    # =========================================================================
    # INTERFAZ: PANEL DEL DOCENTE
    # =========================================================================
    def mostrar_docente(self):
        self.limpiar_pantalla()

        top_bar = ctk.CTkFrame(self.contenedor, height=50, fg_color="transparent")
        top_bar.pack(fill="x", pady=(0, 15))

        lbl_panel = ctk.CTkLabel(top_bar, text=f"PANEL DOCENTE: {self.usuario_actual['nombre'].upper()}", font=("Arial", 18, "bold"), text_color="#2980B9")
        lbl_panel.pack(side="left", padx=5)

        btn_salir = ctk.CTkButton(top_bar, text="Cerrar Sesión", width=110, fg_color="#7F8C8D", hover_color="#95A5A6", command=self.mostrar_menu_principal)
        btn_salir.pack(side="right", padx=5)

        formulario = ctk.CTkFrame(self.contenedor, corner_radius=12)
        formulario.pack(fill="both", expand=True, padx=50, pady=10)

        lbl_titulo_form = ctk.CTkLabel(formulario, text="Crear Nueva Tarea o Evaluación Semanal", font=("Arial", 15, "bold"))
        lbl_titulo_form.pack(pady=20)

        self.input_materia = ctk.CTkComboBox(formulario, width=380, values=self.materias)
        self.input_materia.pack(padx=60, pady=5)

        self.input_tipo = ctk.CTkComboBox(formulario, width=380, values=["Tarea Académica", "Práctica", "Proyecto", "Laboratorio", "Examen Parcial"])
        self.input_tipo.pack(padx=60, pady=5)

        self.input_desc = ctk.CTkEntry(formulario, width=380, placeholder_text="Descripción de la actividad")
        self.input_desc.pack(padx=60, pady=5)

        self.input_fecha = ctk.CTkEntry(formulario, width=380, placeholder_text="Fecha de entrega: AAAA-MM-DD")
        self.input_fecha.pack(padx=60, pady=5)

        btn_crear = ctk.CTkButton(formulario, text="Publicar Actividad", font=("Arial", 13, "bold"),
                                  fg_color="#2980B9", hover_color="#2471A3", height=42, command=self.guardar_nueva_actividad)
        btn_crear.pack(fill="x", padx=60, pady=30)

    def guardar_nueva_actividad(self):
        materia = self.input_materia.get()
        tipo = self.input_tipo.get()
        descripcion = self.input_desc.get().strip()
        fecha = self.input_fecha.get().strip()

        if not descripcion or not fecha:
            messagebox.showerror("Error", "Por favor completa la descripción y la fecha.")
            return

        nueva_actividad = {
            "materia": materia,
            "tipo": tipo,
            "descripcion": descripcion,
            "fecha": fecha,
            "estado": "Pendiente"
        }
        self.actividades.append(nueva_actividad)
        self.guardar_datos_json()

        messagebox.showinfo("Publicado", f"Actividad de {materia} agregada.")
        self.input_desc.delete(0, 'end')
        self.input_fecha.delete(0, 'end')


if __name__ == "__main__":
    app = AppSistemaAcademico()
    app.mainloop()