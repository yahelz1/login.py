from kivy.lang import Builder
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.core.window import Window
from kivymd.app import MDApp
from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton
from kivymd.uix.snackbar import Snackbar

Window.size = (350, 580)

KV = '''
ScreenManager:
    LoginScreen:
    HomeScreen:

<LoginScreen>:
    name: 'login'
    
    MDCard:
        orientation: "vertical"
        padding: "20dp"
        spacing: "20dp"
        size_hint: (0.9, 0.7)
        pos_hint: {"center_x": 0.5, "center_y": 0.5}
        elevation: 10
        radius: [20, 20, 20, 20]
        
        MDLabel:
            text: "Iniciar Sesión"
            halign: "center"
            font_style: "H5"
            size_hint_y: None
            height: self.texture_size[1]
        
        MDTextField:
            id: user_field
            hint_text: "Usuario"
            mode: "rectangle"
            icon_left: "account"
        
        MDTextField:
            id: pass_field
            hint_text: "Contraseña"
            mode: "rectangle"
            icon_left: "lock"
            password: True
        
        MDRaisedButton:
            text: "INGRESAR"
            size_hint: (0.7, None)
            height: "40dp"
            pos_hint: {"center_x": 0.5}
            on_release: root.validar_login()
        
        MDRectangleFlatButton:
            text: "REGISTRARSE"
            size_hint: (0.7, None)
            height: "40dp"
            pos_hint: {"center_x": 0.5}
            on_release: root.mostrar_dialogo_registro()

<HomeScreen>:
    name: 'home'
    
    MDBoxLayout:
        orientation: "vertical"
        
        MDTopAppBar:
            title: "Bienvenido"
            elevation: 4
            left_action_items: [["logout", lambda x: app.logout()]]
        
        MDBoxLayout:
            orientation: "vertical"
            spacing: "20dp"
            padding: "20dp"
            
            MDLabel:
                id: welcome_label
                text: ""
                halign: "center"
                font_style: "H5"
                size_hint_y: None
                height: self.texture_size[1]
            
            MDRectangleFlatButton:
                text: "CERRAR SESIÓN"
                size_hint: (0.6, None)
                height: "40dp"
                pos_hint: {"center_x": 0.5}
                on_release: app.logout()
'''

class LoginScreen(Screen):
    def validar_login(self):
        usuario = self.ids.user_field.text.strip()
        contrasena = self.ids.pass_field.text.strip()
        
        if usuario == "admin" and contrasena == "1234":
            app = MDApp.get_running_app()
            app.usuario_actual = usuario
            self.manager.current = 'home'
            self.ids.user_field.text = ""
            self.ids.pass_field.text = ""
            snack = Snackbar()
            snack.text = f"¡Bienvenido {usuario}!"
            snack.open()
        else:
            self.mostrar_dialogo_error()
    
    def mostrar_dialogo_error(self):
        dialogo = MDDialog(
            title="Error de inicio",
            text="Usuario o contraseña incorrectos",
            buttons=[
                MDFlatButton(
                    text="ACEPTAR",
                    on_release=lambda x: dialogo.dismiss()
                )
            ]
        )
        dialogo.open()
    
    def mostrar_dialogo_registro(self):
        dialogo = MDDialog(
            title="Registro",
            text="Función de registro en desarrollo",
            buttons=[
                MDFlatButton(
                    text="ACEPTAR",
                    on_release=lambda x: dialogo.dismiss()
                )
            ]
        )
        dialogo.open()

class HomeScreen(Screen):
    def on_enter(self):
        app = MDApp.get_running_app()
        self.ids.welcome_label.text = f"¡Bienvenido {app.usuario_actual}!"

class LoginApp(MDApp):
    def _init_(self, **kwargs):
        super()._init_(**kwargs)
        self.usuario_actual = ""
    
    def build(self):
        self.theme_cls.primary_palette = "Blue"
        self.theme_cls.theme_style = "Light"
        self.title = "Sistema de Login"
        return Builder.load_string(KV)
    
    def logout(self):
        self.usuario_actual = ""
        self.root.current = 'login'
        snack = Snackbar()
        snack.text = "Sesión cerrada"
        snack.open()

if __name__ == '__main__':
    LoginApp().run()