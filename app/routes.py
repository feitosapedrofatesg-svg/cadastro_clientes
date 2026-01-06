from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models, schemas

router = APIRouter()

# Função para pegar o banco de dados
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/clientes")
def criar_cliente(cliente: schemas.ClienteCreate, db: Session = Depends(get_db)):
    # Verifica se é CPF ou CNPJ pelo tamanho
    if len(cliente.documento) == 11:
        tipo = "PF"
    elif len(cliente.documento) == 14:
        tipo = "PJ"
    else:
        raise HTTPException(status_code=400, detail="Documento inválido")

    # Cria o objeto do cliente
    novo_cliente = models.Cliente(
        nome=cliente.nome,
        documento=cliente.documento,
        tipo_pessoa=tipo,
        email=cliente.email
    )
    
    db.add(novo_cliente)
    db.commit() # Salva o cliente primeiro para gerar o ID
    db.refresh(novo_cliente)

    # Salva os telefones
    for t in cliente.telefones:
        novo_tel = models.Telefone(
            tipo=t.tipo,
            numero=t.numero,
            cliente_id=novo_cliente.id
        )
        db.add(novo_tel)

    # Salva os endereços
    for e in cliente.enderecos:
        novo_end = models.Endereco(
            tipo=e.tipo,
            tipo_logradouro=e.tipo_logradouro,
            logradouro=e.logradouro,
            numero=e.numero,
            bairro=e.bairro,
            cidade=e.cidade,
            estado=e.estado,
            cep=e.cep,
            cliente_id=novo_cliente.id
        )
        db.add(novo_end)

    db.commit() # Salva tudo no final
    return novo_cliente

@router.get("/clientes")
def listar_clientes(db: Session = Depends(get_db)):
    return db.query(models.Cliente).all()

@router.delete("/clientes/{cliente_id}")
def deletar_cliente(cliente_id: int, db: Session = Depends(get_db)):
    cliente = db.query(models.Cliente).filter(models.Cliente.id == cliente_id).first()
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    
    db.delete(cliente)
    db.commit()
    return {"mensagem": "Cliente deletado com sucesso"}