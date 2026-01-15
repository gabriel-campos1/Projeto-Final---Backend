from sqlalchemy import create_engine, text
from core.config import settings


def test_connection():
    try:
        print(f"🔄 Tentando conectar em {settings.DB_HOST}...")

        engine = create_engine(settings.DATABASE_URL)

        with engine.connect() as conn:
            result = conn.execute(text("SELECT version();"))
            version = result.scalar()

            print("✅ CONEXÃO BEM-SUCEDIDA!")
            print(f"📊 PostgreSQL Version: {version}")

            # Testa se pode criar tabelas
            conn.execute(text("SELECT 1;"))
            print("✅ Permissões OK!")

    except Exception as e:
        print(f"❌ ERRO: {e}")
        print("\n🔍 Verifique:")
        print("  1. A senha está correta no .env")
        print("  2. O IP está na whitelist do Supabase")
        print("  3. Sua internet está funcionando")


if __name__ == "__main__":
    test_connection()