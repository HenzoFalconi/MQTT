"""
Create Database Tables
Script para criar as tabelas no banco de dados
"""

from app.db.database import init_db
from app.core.config import settings

if __name__ == "__main__":
    print(f"📊 Criando tabelas no banco de dados '{settings.DB_NAME}'...")
    try:
        init_db()
        print("✅ Tabelas criadas com sucesso!")
    except Exception as e:
        print(f"❌ Erro ao criar tabelas: {str(e)}")
        print("\n💡 Certifique-se de que:")
        print("   1. O banco de dados existe")
        print("   2. As credenciais no .env estão corretas")
        print("   3. O servidor MySQL/MariaDB está rodando")

