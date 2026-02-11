from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle
from kivy.app import App


class HomeScreen(Screen):
    def __init__(self, **kwargs):
        super(HomeScreen, self).__init__(**kwargs)
        
        # Layout principal
        main_layout = BoxLayout(orientation='vertical', padding=50, spacing=30)
        
        # Adiciona cor de fundo
        with main_layout.canvas.before:
            Color(0.95, 0.95, 0.97, 1)  # Cinza claro
            self.rect = Rectangle(size=main_layout.size, pos=main_layout.pos)
        
        main_layout.bind(size=self._update_rect, pos=self._update_rect)
        
        # Container superior com boas-vindas
        welcome_layout = BoxLayout(orientation='vertical', spacing=10, size_hint=(1, 0.4))
        
        # Título de boas-vindas
        self.welcome_label = Label(
            text='Bem-vindo!',
            font_size='36sp',
            size_hint=(1, 0.5),
            color=(0.2, 0.2, 0.2, 1),
            bold=True
        )
        
        # Informações do usuário
        self.user_info = Label(
            text='',
            font_size='18sp',
            size_hint=(1, 0.5),
            color=(0.4, 0.4, 0.4, 1)
        )
        
        welcome_layout.add_widget(self.welcome_label)
        welcome_layout.add_widget(self.user_info)
        
        main_layout.add_widget(welcome_layout)
        
        # Área de conteúdo
        content_layout = BoxLayout(orientation='vertical', spacing=15, size_hint=(1, 0.4))
        
        content_title = Label(
            text='Dashboard',
            font_size='24sp',
            size_hint=(1, 0.3),
            color=(0.3, 0.3, 0.3, 1),
            bold=True
        )
        
        content_text = Label(
            text='Esta é a área principal do aplicativo.\nAqui você pode adicionar suas funcionalidades.',
            font_size='16sp',
            size_hint=(1, 0.7),
            color=(0.5, 0.5, 0.5, 1),
            halign='center',
            valign='middle'
        )
        content_text.bind(size=content_text.setter('text_size'))
        
        content_layout.add_widget(content_title)
        content_layout.add_widget(content_text)
        
        main_layout.add_widget(content_layout)
        
        # Botão de logout
        logout_btn = Button(
            text='Sair',
            size_hint=(1, 0.2),
            background_color=(0.9, 0.3, 0.3, 1),
            background_normal='',
            font_size='18sp'
        )
        logout_btn.bind(on_press=self.logout)
        
        main_layout.add_widget(logout_btn)
        
        self.add_widget(main_layout)
    
    def _update_rect(self, instance, value):
        self.rect.pos = instance.pos
        self.rect.size = instance.size
    
    def on_enter(self):
        """Atualiza as informações quando a tela é exibida"""
        app = App.get_running_app()
        if hasattr(app, 'current_user'):
            self.welcome_label.text = f'Bem-vindo, {app.current_user}!'
            
            # Pega informações adicionais do usuário
            for email, data in app.db.users.items():
                if data[1] == app.current_user:
                    self.user_info.text = f'Email: {email}\nConta criada em: {data[2]}'
                    break
    
    def logout(self, instance):
        """Faz logout e volta para a tela de login"""
        app = App.get_running_app()
        if hasattr(app, 'current_user'):
            delattr(app, 'current_user')
        
        self.manager.current = 'login'
