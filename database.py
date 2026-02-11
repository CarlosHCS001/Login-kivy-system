import datetime
import os


class DataBase:
    def __init__(self, filename):
        self.filename = filename
        self.users = None
        self.file = None
        self.load()

    def load(self):
        """Carrega os usuários do arquivo. Cria o arquivo se não existir."""
        self.users = {}
        
        # Cria o arquivo se não existir
        if not os.path.exists(self.filename):
            with open(self.filename, "w") as f:
                pass  # Cria arquivo vazio
            return
        
        try:
            with open(self.filename, "r", encoding="utf-8") as self.file:
                for line in self.file:
                    if line.strip():  # Ignora linhas vazias
                        try:
                            email, password, name, created = line.strip().split(";")
                            self.users[email] = (password, name, created)
                        except ValueError:
                            # Ignora linhas mal formatadas
                            print(f"Aviso: Linha mal formatada ignorada: {line.strip()}")
        except Exception as e:
            print(f"Erro ao carregar database: {e}")

    def get_user(self, email):
        """Retorna os dados do usuário se existir, caso contrário retorna -1"""
        if email in self.users:
            return self.users[email]
        else:
            return -1

    def add_user(self, email, password, name):
        """Adiciona um novo usuário. Retorna 1 se sucesso, -1 se email já existe"""
        if email.strip() not in self.users:
            self.users[email.strip()] = (
                password.strip(),
                name.strip(),
                DataBase.get_date()
            )
            self.save()
            return 1
        else:
            print("Email já existe")
            return -1

    def validate(self, email, password):
        """Valida se o email e senha correspondem a um usuário registrado"""
        if self.get_user(email) != -1:
            return self.users[email][0] == password
        else:
            return False

    def save(self):
        """Salva todos os usuários no arquivo"""
        try:
            with open(self.filename, "w", encoding="utf-8") as f:
                for user in self.users:
                    f.write(
                        user + ";" +
                        self.users[user][0] + ";" +
                        self.users[user][1] + ";" +
                        self.users[user][2] + "\n"
                    )
        except Exception as e:
            print(f"Erro ao salvar database: {e}")

    @staticmethod
    def get_date():
        """Retorna a data atual no formato YYYY-MM-DD"""
        return str(datetime.datetime.now()).split(" ")[0]
