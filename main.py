"""
Sistema de Gestión de Construcción y Remodelación
Aplicación completa con ttkbootstrap
"""

import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from ttkbootstrap.toast import ToastNotification
from ttkbootstrap.dialogs import Messagebox
from PIL import Image, ImageDraw, ImageFont
import json
import os
from datetime import datetime
from modules.login import LoginWindow
from modules.welcome import WelcomeWindow
from modules.dashboard import Dashboard

class ConstructionApp:
    def __init__(self):
        self.root = ttk.Window(
            title="Remodelaciones La Roca",
            themename="superhero",
            size=(1400, 900),
            resizable=(True, True)
        )
        
        # Quitar bordes de ventana
        self.root.overrideredirect(True)
        
        # Centrar ventana
        self.center_window()
        
        # Variables globales
        self.current_user = None
        self.current_module = None
        
        # Iniciar con login
        self.show_login()
        
        # Bind para arrastrar ventana
        self.setup_drag_window()
        
    def center_window(self):
        """Centrar ventana en la pantalla"""
        self.root.update_idletasks()
        width = 1400
        height = 900
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def setup_drag_window(self):
        """Configurar arrastre de ventana"""
        self.root.bind('<Button-1>', self.start_drag)
        self.root.bind('<B1-Motion>', self.on_drag)
        
    def start_drag(self, event):
        self.x = event.x
        self.y = event.y
        
    def on_drag(self, event):
        deltax = event.x - self.x
        deltay = event.y - self.y
        x = self.root.winfo_x() + deltax
        y = self.root.winfo_y() + deltay
        self.root.geometry(f"+{x}+{y}")
    
    def show_login(self):
        """Mostrar ventana de login"""
        login = LoginWindow(self.root, self.on_login_success)
        
    def on_login_success(self, username):
        """Callback cuando login es exitoso"""
        self.current_user = username
        self.show_welcome()
        
    def show_welcome(self):
        """Mostrar ventana de bienvenida"""
        welcome = WelcomeWindow(self.root, self.current_user, self.show_dashboard)
        
    def show_dashboard(self):
        """Mostrar dashboard principal"""
        dashboard = Dashboard(self.root, self.current_user, self.close_app)
        
    def close_app(self):
        """Cerrar aplicación"""
        if Messagebox.yesno("Confirmar", "¿Desea salir de la aplicación?"):
            self.root.quit()
        
    def run(self):
        """Ejecutar aplicación"""
        self.root.mainloop()

if __name__ == "__main__":
    # Crear directorios necesarios
    os.makedirs("data", exist_ok=True)
    os.makedirs("assets", exist_ok=True)
    
    app = ConstructionApp()
    app.run()
