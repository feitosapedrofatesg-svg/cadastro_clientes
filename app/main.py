import time
from fastapi import FastAPI
from app.database import Base, engine
from app.routes import router

app = FastAPI(
    title="Cadastro de Clientes",
    version="1.0"
)

app.include_router(router)

@app.on_event("startup")
def startup():
    tentativas = 0
    while tentativas < 10:
        try:
            engine.connect()
            print("Banco conectado")
            Base.metadata.create_all(bind=engine)
            print("Tabelas criadas")
            break
        except Exception as e:
            tentativas += 1
            print(f"Aguardando banco... ({tentativas})")
            time.sleep(2)
