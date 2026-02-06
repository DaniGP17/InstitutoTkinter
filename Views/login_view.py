import customtkinter as ctk
from tkinter import messagebox

from Controllers.database_controller import DatabaseController


class LoginView(ctk.CTk):
    def __init__(self):
        super().__init__()
        self._configurar_ventana()
        self._crear_interfaz()
        self._database = DatabaseController()

    def _configurar_ventana(self):
        """Configura la ventana principal"""
        self.title("Instituto DGP - Login")
        self.resizable(False, False)
        
        # Establecer geometría después de que la ventana se actualice
        def set_geometry():
            width = 500
            height = 400
            x = (self.winfo_screenwidth() // 2) - (width // 2)
            y = (self.winfo_screenheight() // 2) - (height // 2)
            self.geometry(f'{width}x{height}+{x}+{y}')
        
        self.after(100, set_geometry)

    def login(self, username, password):
        """Valida las credenciales e inicia sesión"""
        if not username or not password:
            messagebox.showwarning("Campos vacíos", "Por favor, complete todos los campos")
            return
        
        if self._database.login_admin(username, password):
            # Importar aquí para evitar referencias circulares
            from Views.menu_principal_view import MenuPrincipalView
            
            # Ocultar ventana de login
            self.withdraw()
            
            # Abrir menú principal
            menu = MenuPrincipalView(self)
            menu.focus()
        else:
            messagebox.showerror("Error de autenticación", "Usuario o contraseña incorrectos")

    def _crear_interfaz(self):
        """Crea la interfaz de login"""
        # Frame principal
        main_frame = ctk.CTkFrame(self)
        main_frame.pack(fill='both', expand=True, padx=40, pady=40)
        
        # Título
        ctk.CTkLabel(
            main_frame, 
            text="Instituto DGP",
            font=("Arial", 32, "bold")
        ).pack(pady=(20, 10))
        
        ctk.CTkLabel(
            main_frame,
            text="Sistema de Gestión",
            font=("Arial", 16)
        ).pack(pady=(0, 30))

        # Frame para campos de entrada
        campos_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        campos_frame.pack(pady=20)

        s_nombre = ctk.StringVar()
        s_password = ctk.StringVar()

        # Usuario
        ctk.CTkLabel(
            campos_frame, 
            text="Usuario:",
            font=("Arial", 14)
        ).grid(row=0, column=0, sticky='e', padx=10, pady=10)
        
        entry_usuario = ctk.CTkEntry(
            campos_frame, 
            textvariable=s_nombre,
            width=200,
            font=("Arial", 12)
        )
        entry_usuario.grid(row=0, column=1, padx=10, pady=10)
        
        # Contraseña
        ctk.CTkLabel(
            campos_frame, 
            text="Contraseña:",
            font=("Arial", 14)
        ).grid(row=1, column=0, sticky='e', padx=10, pady=10)
        
        entry_password = ctk.CTkEntry(
            campos_frame, 
            textvariable=s_password, 
            show='●',
            width=200,
            font=("Arial", 12)
        )
        entry_password.grid(row=1, column=1, padx=10, pady=10)

        # Botón de login
        ctk.CTkButton(
            main_frame, 
            text="Iniciar Sesión",
            command=lambda: self.login(s_nombre.get(), s_password.get()),
            font=("Arial", 14, "bold"),
            height=40,
            width=200
        ).pack(pady=20)
        
        # Bind Enter key para hacer login
        entry_password.bind('<Return>', lambda e: self.login(s_nombre.get(), s_password.get()))
        entry_usuario.bind('<Return>', lambda e: entry_password.focus())
