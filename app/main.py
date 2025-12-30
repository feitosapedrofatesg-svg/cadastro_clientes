from fastapi import FastAPI
from app.routes import router
from app.database import Base, engine
from app import models

app = FastAPI(
    title="Cadastro de Clientes",
    description="API simples para cadastro de clientes",
    version="1.0"
)

app.include_router(router)

# @app.on_event("startup")
# def testar_conexao():
#     try:
#         engine.connect()
#         print("✅ Conectado ao PostgreSQL com sucesso!")
#     except Exception as e:
#        print("❌ Erro ao conectar no banco:", e)

Base.metadata.create_all(bind=engine)
