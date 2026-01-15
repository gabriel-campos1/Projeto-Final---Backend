from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from core.config import settings

# Cria o engine do SQLAlchemy
engine = create_engine(
    settings.DATABASE_URL,
    echo=True,  # Mostra SQL no console (desabilite em produção)
    pool_pre_ping=True,  # Verifica conexões antes de usar
    pool_size=5,  # Número de conexões no pool
    max_overflow=10  # Conexões extras permitidas
)

# Cria SessionLocal para gerenciar transações
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base para os modelos ORM
Base = declarative_base()

# Dependency para usar nas rotas
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()