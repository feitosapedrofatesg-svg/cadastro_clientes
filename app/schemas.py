from pydantic import BaseModel, EmailStr
from typing import List


class TelefoneBase(BaseModel):
    tipo: str
    numero: str


class EnderecoBase(BaseModel):
    tipo: str
    tipo_logradouro: str
    logradouro: str
    numero: str
    bairro: str
    cidade: str
    estado: str
    cep: str

class ClienteCreate(BaseModel):
    nome: str
    documento: str
    email: EmailStr
    telefones: List[TelefoneBase]
    enderecos: List[EnderecoBase]

class ClienteResponse(BaseModel):
    id: int
    nome: str
    documento: str
    tipo_pessoa: str
    email: str

    class Config:
        from_attributes = True
