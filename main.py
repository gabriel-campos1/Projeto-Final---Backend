import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from core.database import Base, engine
from routers import auth, travels, buses, routes, users, attendances

# Cria as tabelas no banco
Base.metadata.create_all(bind=engine)

# Cria a aplicação FastAPI
app = FastAPI(
    title="Sistema de Transporte Escolar",
    description="API para gerenciamento de transporte escolar",
    version="1.0.0"
)

# URLs permitidas para CORS
# Em produção, adicione a URL da Vercel aqui
origins = [
    "http://localhost:3000",
    "http://192.168.0.4:3000",
    # Adicione a URL da Vercel quando tiver (exemplo: "https://seu-app.vercel.app")
    os.getenv("FRONTEND_URL", ""),  # Pode ser configurado via variável de ambiente
]

# Remove strings vazias da lista
origins = [origin for origin in origins if origin]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================
# ROTAS DA API
# ============================================

# Rota de health check
@app.get("/health")
def health_check():
    return {"status": "healthy"}

# Inclui os routers (DEPOIS do CORS)
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(buses.router)
app.include_router(routes.router)
app.include_router(travels.router)
app.include_router(attendances.router)
