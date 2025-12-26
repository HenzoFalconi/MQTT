"""
Database Models
Modelos de banco de dados usando SQLAlchemy
"""

from sqlalchemy import Column, Integer, String, DateTime, TIMESTAMP
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.sql import func

Base = declarative_base()


class DadosOperacao(Base):
    """Modelo da tabela dados_operacao"""
    
    __tablename__ = "dados_operacao"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    variavel = Column(String(100), nullable=False, index=True)
    valor = Column(String(100), nullable=False)
    data_hora = Column(TIMESTAMP, server_default=func.now(), nullable=False, index=True)
    
    def __repr__(self):
        return f"<DadosOperacao(id={self.id}, variavel='{self.variavel}', valor='{self.valor}')>"

