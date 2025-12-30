from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app import models, schemas

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def identificar_tipo_pessoa(documento: str) -> str:
    if len(documento) == 11:
        return "PF"
    elif len(documento) == 14:
        return "PJ"
    else:
        return ""

@router.post(
    "/clientes",
    response_model=schemas.ClienteResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Cadastrar cliente",
    description="Endpoint para cadastro de clientes (PF ou PJ)"
)
def criar_cliente(
    cliente: schemas.ClienteCreate,
    db: Session = Depends(get_db)
):
   
    tipo_pessoa = identificar_tipo_pessoa(cliente.documento)
    if not tipo_pessoa:
        raise HTTPException(
            status_code=400,
            detail="Documento inválido"
        )

   
    cliente_existente = (
        db.query(models.Cliente)
        .filter(models.Cliente.documento == cliente.documento)
        .first()
    )

    if cliente_existente:
        raise HTTPException(
            status_code=409,
            detail="Cliente já existe"
        )

  
    novo_cliente = models.Cliente(
        nome=cliente.nome,
        documento=cliente.documento,
        tipo_pessoa=tipo_pessoa,
        email=cliente.email
    )

    db.add(novo_cliente)
    db.commit()
    db.refresh(novo_cliente)

    
    for tel in cliente.telefones:
        telefone = models.Telefone(
            tipo=tel.tipo,
            numero=tel.numero,
            cliente_id=novo_cliente.id
        )
        db.add(telefone)

    
    for end in cliente.enderecos:
        endereco = models.Endereco(
            tipo=end.tipo,
            tipo_logradouro=end.tipo_logradouro,
            logradouro=end.logradouro,
            numero=end.numero,
            bairro=end.bairro,
            cidade=end.cidade,
            estado=end.estado,
            cep=end.cep,
            cliente_id=novo_cliente.id
        )
        db.add(endereco)

    db.commit()

    return novo_cliente

@router.get("/clientes", response_model=list[schemas.ClienteResponse])
def listar_clientes(db: Session = Depends(get_db)):
    clientes = db.query(models.Cliente).all()
    return clientes

@router.delete(
    "/clientes/{cliente_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Excluir cliente",
    description="Endpoint para excluir um cliente pelo ID"
)
def deletar_cliente(
    cliente_id: int,
    db: Session = Depends(get_db)
):
    cliente = (
        db.query(models.Cliente)
        .filter(models.Cliente.id == cliente_id)
        .first()
    )

    if not cliente:
        raise HTTPException(
            status_code=404,
            detail="Cliente não encontrado"
        )

    db.delete(cliente)
    db.commit()

    return
