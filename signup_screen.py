from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.graphics import Color, Rectangle
from kivy.app import App
import re


class SignUpScreen(Screen):
    def __init__(self, **kwargs):
        super(SignUpScreen, self).__init__(**kwargs)
        
        # Layout principal
        main_layout = BoxLayout(orientation='vertical', padding=50, spacing=20)
        
        # Adiciona cor de fundo
        with main_layout.canvas.before:
            Color(0.95, 0.95, 0.97, 1)  # Cinza claro
            self.rect = Rectangle(size=main_layout.size, pos=main_layout.pos)
        
        main_layout.bind(size=self._update_rect, pos=self._update_rect)
        
        # Título
        title = Label(
            text='Criar Conta',
            font_size='32sp',
            size_hint=(1, 0.15),
            color=(0.2, 0.2, 0.2, 1),
            bold=True
        )
        main_layout.add_widget(title)
        
        # Container para os campos de input
        input_layout = BoxLayout(orientation='vertical', spacing=15, size_hint=(1, 0.6))
        
        # Campo de nome
        name_label = Label(
            text='Nome completo:',
            size_hint=(1, None),
            height=30,
            color=(0.3, 0.3, 0.3, 1),
            halign='left'
        )
        name_label.bind(size=name_label.setter('text_size'))
        
        self.name = TextInput(
            hint_text='Digite seu nome completo',
            multiline=False,
            size_hint=(1, None),
            height=40,
            background_color=(1, 1, 1, 1),
            foreground_color=(0.2, 0.2, 0.2, 1),
            padding=[10, 10]
        )
        
        # Campo de email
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
        
        # Campo de senha
        password_label = Label(
            text='Senha:',
            size_hint=(1, None),
            height=30,
            color=(0.3, 0.3, 0.3, 1),
            halign='left'
        )
        password_label.bind(size=password_label.setter('text_size'))
        
        self.password = TextInput(
            hint_text='Digite sua senha (mín. 6 caracteres)',
            password=True,
            multiline=False,
            size_hint=(1, None),
            height=40,
            background_color=(1, 1, 1, 1),
            foreground_color=(0.2, 0.2, 0.2, 1),
            padding=[10, 10]
        )
        
        # Campo de confirmação de senha
        confirm_label = Label(
            text='Confirme a senha:',
            size_hint=(1, None),
            height=30,
            color=(0.3, 0.3, 0.3, 1),
            halign='left'
        )
        confirm_label.bind(size=confirm_label.setter('text_size'))
        
        self.confirm_password = TextInput(
            hint_text='Confirme sua senha',
            password=True,
            multiline=False,
            size_hint=(1, None),
            height=40,
            background_color=(1, 1, 1, 1),
            foreground_color=(0.2, 0.2, 0.2, 1),
            padding=[10, 10]
        )
        
        input_layout.add_widget(name_label)
        input_layout.add_widget(self.name)
        input_layout.add_widget(email_label)
        input_layout.add_widget(self.email)
        input_layout.add_widget(password_label)
        input_layout.add_widget(self.password)
        input_layout.add_widget(confirm_label)
        input_layout.add_widget(self.confirm_password)
        
        main_layout.add_widget(input_layout)
        
        # Botões
        button_layout = BoxLayout(orientation='vertical', spacing=10, size_hint=(1, 0.25))
        
        signup_btn = Button(
            text='Cadastrar',
            size_hint=(1, None),
            height=50,
            background_color=(0.3, 0.7, 0.4, 1),
            background_normal=''
        )
        signup_btn.bind(on_press=self.signup)
        
        back_btn = Button(
            text='Voltar para Login',
            size_hint=(1, None),
            height=50,
            background_color=(0.6, 0.6, 0.6, 1),
            background_normal=''
        )
        back_btn.bind(on_press=self.go_to_login)
        
        button_layout.add_widget(signup_btn)
        button_layout.add_widget(back_btn)
        
        main_layout.add_widget(button_layout)
        
        self.add_widget(main_layout)
    
    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size
    
    def validate_email(self, email):
        """Valida o formato do email"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def signup(self, instance):
        """Cadastra um novo usuário"""
        name = self.name.text.strip()
        email = self.email.text.strip()
        password = self.password.text
        confirm = self.confirm_password.text
        
        # Validações
        if not name or not email or not password or not confirm:
            self.show_popup('Erro', 'Por favor, preencha todos os campos')
            return
        
        if len(name) < 3:
            self.show_popup('Erro', 'Nome deve ter pelo menos 3 caracteres')
            return
        
        if not self.validate_email(email):
            self.show_popup('Erro', 'Email inválido')
            return
        
        if len(password) < 6:
            self.show_popup('Erro', 'Senha deve ter pelo menos 6 caracteres')
            return
        
        if password != confirm:
            self.show_popup('Erro', 'As senhas não coincidem')
            return
        
        # Tenta adicionar o usuário
        app = App.get_running_app()
        result = app.db.add_user(email, password, name)
        
        if result == 1:
            self.show_popup('Sucesso', 'Conta criada com sucesso!', success=True)
            # Limpa os campos
            self.name.text = ''
            self.email.text = ''
            self.password.text = ''
            self.confirm_password.text = ''
        else:
            self.show_popup('Erro', 'Este email já está cadastrado')
    
    def go_to_login(self, instance):
        """Navega para a tela de login"""
        self.manager.current = 'login'
    
    def show_popup(self, title, message, success=False):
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
        
        if success:
            close_btn.bind(on_press=lambda x: [popup.dismiss(), self.go_to_login(None)])
        else:
            close_btn.bind(on_press=popup.dismiss)
        
        popup.open()
