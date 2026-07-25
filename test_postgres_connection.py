import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# Carregar variáveis do .env
load_dotenv()

# Ler URL do .env
database_url = os.getenv('DATABASE_URL')
print(f"Conectando em: {database_url}")

# Criar engine
engine = create_engine(database_url)

# Testar conexão
try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print("✅ Conexão bem-sucedida!")
        print(f"Resultado: {result.fetchone()}")
except Exception as e:
    print(f"❌ Erro: {e}")
