"""
Testes unitários para a classe DataBase
Execute com: python test_database.py
"""

import unittest
import os
from database import DataBase


class TestDataBase(unittest.TestCase):
    def setUp(self):
        """Configuração executada antes de cada teste"""
        self.test_file = "test_users.txt"
        self.db = DataBase(self.test_file)
    
    def tearDown(self):
        """Limpeza executada após cada teste"""
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
    
    def test_create_database_file(self):
        """Testa se o arquivo de banco de dados é criado"""
        self.assertTrue(os.path.exists(self.test_file))
    
    def test_add_user(self):
        """Testa adição de novo usuário"""
        result = self.db.add_user("teste@email.com", "senha123", "Teste Usuario")
        self.assertEqual(result, 1)
        self.assertIn("teste@email.com", self.db.users)
    
    def test_add_duplicate_user(self):
        """Testa tentativa de adicionar usuário duplicado"""
        self.db.add_user("teste@email.com", "senha123", "Teste Usuario")
        result = self.db.add_user("teste@email.com", "senha456", "Outro Nome")
        self.assertEqual(result, -1)
    
    def test_get_user(self):
        """Testa busca de usuário existente"""
        self.db.add_user("teste@email.com", "senha123", "Teste Usuario")
        user_data = self.db.get_user("teste@email.com")
        self.assertNotEqual(user_data, -1)
        self.assertEqual(user_data[1], "Teste Usuario")
    
    def test_get_nonexistent_user(self):
        """Testa busca de usuário inexistente"""
        result = self.db.get_user("naoexiste@email.com")
        self.assertEqual(result, -1)
    
    def test_validate_correct_credentials(self):
        """Testa validação com credenciais corretas"""
        self.db.add_user("teste@email.com", "senha123", "Teste Usuario")
        is_valid = self.db.validate("teste@email.com", "senha123")
        self.assertTrue(is_valid)
    
    def test_validate_wrong_password(self):
        """Testa validação com senha incorreta"""
        self.db.add_user("teste@email.com", "senha123", "Teste Usuario")
        is_valid = self.db.validate("teste@email.com", "senhaerrada")
        self.assertFalse(is_valid)
    
    def test_validate_nonexistent_user(self):
        """Testa validação de usuário inexistente"""
        is_valid = self.db.validate("naoexiste@email.com", "senha123")
        self.assertFalse(is_valid)
    
    def test_save_and_load(self):
        """Testa se dados são salvos e carregados corretamente"""
        # Adiciona usuário e salva
        self.db.add_user("teste@email.com", "senha123", "Teste Usuario")
        
        # Cria nova instância para carregar do arquivo
        new_db = DataBase(self.test_file)
        
        # Verifica se o usuário foi carregado
        self.assertIn("teste@email.com", new_db.users)
        self.assertEqual(new_db.users["teste@email.com"][1], "Teste Usuario")
    
    def test_multiple_users(self):
        """Testa adição de múltiplos usuários"""
        self.db.add_user("user1@email.com", "senha1", "Usuario 1")
        self.db.add_user("user2@email.com", "senha2", "Usuario 2")
        self.db.add_user("user3@email.com", "senha3", "Usuario 3")
        
        self.assertEqual(len(self.db.users), 3)
        self.assertTrue(self.db.validate("user1@email.com", "senha1"))
        self.assertTrue(self.db.validate("user2@email.com", "senha2"))
        self.assertTrue(self.db.validate("user3@email.com", "senha3"))
    
    def test_strip_whitespace(self):
        """Testa se espaços em branco são removidos"""
        self.db.add_user("  teste@email.com  ", "  senha123  ", "  Teste Usuario  ")
        
        # Deve ser salvo sem espaços
        self.assertIn("teste@email.com", self.db.users)
        self.assertEqual(self.db.users["teste@email.com"][0], "senha123")
        self.assertEqual(self.db.users["teste@email.com"][1], "Teste Usuario")
    
    def test_special_characters(self):
        """Testa suporte a caracteres especiais"""
        self.db.add_user("teste@email.com", "senha123", "João da Silva")
        user_data = self.db.get_user("teste@email.com")
        self.assertEqual(user_data[1], "João da Silva")
    
    def test_get_date_format(self):
        """Testa formato da data"""
        date = DataBase.get_date()
        # Formato esperado: YYYY-MM-DD
        self.assertEqual(len(date), 10)
        self.assertEqual(date[4], "-")
        self.assertEqual(date[7], "-")


if __name__ == '__main__':
    print("🧪 Executando testes unitários...\n")
    unittest.main(verbosity=2)
