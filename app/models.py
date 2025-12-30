from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base


class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    documento = Column(String, unique=True, nullable=False)
    tipo_pessoa = Column(String, nullable=False)  # PF ou PJ
    email = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    telefones = relationship("Telefone", back_populates="cliente")
    enderecos = relationship("Endereco", back_populates="cliente")


class Telefone(Base):
    __tablename__ = "telefones"

    id = Column(Integer, primary_key=True, index=True)
    tipo = Column(String, nullable=False)
    numero = Column(String, nullable=False)

    cliente_id = Column(Integer, ForeignKey("clientes.id"))
    cliente = relationship("Cliente", back_populates="telefones")


class Endereco(Base):
    __tablename__ = "enderecos"

    id = Column(Integer, primary_key=True, index=True)
    tipo = Column(String, nullable=False)
    tipo_logradouro = Column(String, nullable=False)
    logradouro = Column(String, nullable=False)
    numero = Column(String, nullable=False)
    bairro = Column(String, nullable=False)
    cidade = Column(String, nullable=False)
    estado = Column(String, nullable=False)
    cep = Column(String, nullable=False)

    cliente_id = Column(Integer, ForeignKey("clientes.id"))
    cliente = relationship("Cliente", back_populates="enderecos")
