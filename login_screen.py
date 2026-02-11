from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.graphics import Color, Rectangle
from kivy.app import App


class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super(LoginScreen, self).__init__(**kwargs)
        
        # Layout principal
        main_layout = BoxLayout(orientation='vertical', padding=50, spacing=20)
        
        # Adiciona cor de fundo
        with main_layout.canvas.before:
            Color(0.95, 0.95, 0.97, 1)  # Cinza claro
            self.rect = Rectangle(size=main_layout.size, pos=main_layout.pos)
        
        main_layout.bind(size=self._update_rect, pos=self._update_rect)
        
        # Título
        title = Label(
            text='Login',
            font_size='32sp',
            size_hint=(1, 0.2),
            color=(0.2, 0.2, 0.2, 1),
            bold=True
        )
        main_layout.add_widget(title)
        
        # Container para os campos de input
        input_layout = BoxLayout(orientation='vertical', spacing=15, size_hint=(1, 0.5))
        
        # Label e campo de email
        email_label = Label(
            text='Email:',
            size_hint=(1, None),
            height=30,
            color=(0.3, 0.3, 0.3, 1),
            halign='left'
        )
        email_label.bind(size=email_label.setter('text_size'))
        
        self.email = TextInput(
            hint_text='Digite seu email',
            multiline=False,
            size_hint=(1, None),
            height=40,
            background_color=(1, 1, 1, 1),
            foreground_color=(0.2, 0.2, 0.2, 1),
            padding=[10, 10]
        )
        
        # Label e campo de senha
        password_label = Label(
            text='Senha:',
            size_hint=(1, None),
            height=30,
            color=(0.3, 0.3, 0.3, 1),
            halign='left'
        )
        password_label.bind(size=password_label.setter('text_size'))
        
        self.password = TextInput(
            hint_text='Digite sua senha',
            password=True,
            multiline=False,
            size_hint=(1, None),
            height=40,
            background_color=(1, 1, 1, 1),
            foreground_color=(0.2, 0.2, 0.2, 1),
            padding=[10, 10]
        )
        
        input_layout.add_widget(email_label)
        input_layout.add_widget(self.email)
        input_layout.add_widget(password_label)
        input_layout.add_widget(self.password)
        
        main_layout.add_widget(input_layout)
        
        # Botões
        button_layout = BoxLayout(orientation='vertical', spacing=10, size_hint=(1, 0.3))
        
        login_btn = Button(
            text='Entrar',
            size_hint=(1, None),
            height=50,
            background_color=(0.2, 0.6, 0.86, 1),
            background_normal=''
        )
        login_btn.bind(on_press=self.login)
        
        signup_btn = Button(
            text='Criar Conta',
            size_hint=(1, None),
            height=50,
            background_color=(0.3, 0.7, 0.4, 1),
            background_normal=''
        )
        signup_btn.bind(on_press=self.go_to_signup)
        
        button_layout.add_widget(login_btn)
        button_layout.add_widget(signup_btn)
        
        main_layout.add_widget(button_layout)
        
        self.add_widget(main_layout)
    
    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size
    
    def login(self, instance):
        """Valida o login do usuário"""
        email = self.email.text.strip()
        password = self.password.text
        
        # Validações básicas
        if not email or not password:
            self.show_popup('Erro', 'Por favor, preencha todos os campos')
            return
        
        # Valida com o database
        app = App.get_running_app()
        if app.db.validate(email, password):
            user_data = app.db.get_user(email)
            # Armazena o nome do usuário para usar na tela home
            app.current_user = user_data[1]
            
            # Limpa os campos
            self.email.text = ''
            self.password.text = ''
            
            # Vai para a tela home
            self.manager.current = 'home'
        else:
            self.show_popup('Erro', 'Email ou senha incorretos')
    
    def go_to_signup(self, instance):
        """Navega para a tela de cadastro"""
        self.manager.current = 'signup'
    
    def show_popup(self, title, message):
        """Exibe um popup com mensagem"""
        popup_layout = BoxLayout(orientation='vertical', padding=10)
        popup_layout.add_widget(Label(text=message))
        
        close_btn = Button(text='Fechar', size_hint=(1, 0.3))
        popup_layout.add_widget(close_btn)
        
        popup = Popup(
            title=title,
            content=popup_layout,
            size_hint=(0.7, 0.4)
        )
        close_btn.bind(on_press=popup.dismiss)
        popup.open()
