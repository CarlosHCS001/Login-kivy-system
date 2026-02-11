from kivy.app import App
from kivy.uix.screenmanager import ScreenManager
from login_screen import LoginScreen
from signup_screen import SignUpScreen
from home_screen import HomeScreen
from database import DataBase


class LoginApp(App):
    def build(self):
        # Inicializa o database
        self.db = DataBase("users.txt")
        
        # Cria o gerenciador de telas
        sm = ScreenManager()
        
        # Adiciona as telas
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(SignUpScreen(name='signup'))
        sm.add_widget(HomeScreen(name='home'))
        
        return sm


if __name__ == '__main__':
    LoginApp().run()
