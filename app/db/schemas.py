"""
Pydantic Schemas
Schemas para validação e serialização de dados
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class DadosOperacaoBase(BaseModel):
    """Schema base para dados de operação"""
    variavel: str = Field(..., max_length=100, description="Nome da variável")
    valor: str = Field(..., max_length=100, description="Valor da variável")


class DadosOperacaoCreate(DadosOperacaoBase):
    """Schema para criação de dados de operação"""
    pass


class DadosOperacaoResponse(DadosOperacaoBase):
    """Schema de resposta para dados de operação"""
    id: int
    data_hora: datetime
    
    class Config:
        from_attributes = True


class DadosOperacaoFilter(BaseModel):
    """Schema para filtros de consulta"""
    variavel: Optional[str] = None
    data_inicio: Optional[datetime] = None
    data_fim: Optional[datetime] = None
    limit: int = Field(default=100, ge=1, le=1000)
    offset: int = Field(default=0, ge=0)

