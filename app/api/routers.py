"""
API Routes
Rotas da API REST usando FastAPI
"""

from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_
from app.db.database import get_db
from app.db.models import DadosOperacao
from app.db.schemas import DadosOperacaoResponse, DadosOperacaoFilter

router = APIRouter(prefix="/api/v1", tags=["dados"])


@router.get("/", response_model=dict)
async def root():
    """Endpoint raiz da API"""
    return {
        "message": "MQTT Data Collection API",
        "version": "1.0.0",
        "status": "online"
    }


@router.get("/health", response_model=dict)
async def health_check(db: Session = Depends(get_db)):
    """Verifica a saúde da API e conexão com banco de dados"""
    try:
        # Testar conexão com banco
        db.execute("SELECT 1")
        return {
            "status": "healthy",
            "database": "connected",
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Database connection failed: {str(e)}")


@router.get("/dados", response_model=List[DadosOperacaoResponse])
async def get_dados(
    variavel: Optional[str] = Query(None, description="Filtrar por nome da variável"),
    data_inicio: Optional[datetime] = Query(None, description="Data inicial (ISO format)"),
    data_fim: Optional[datetime] = Query(None, description="Data final (ISO format)"),
    limit: int = Query(100, ge=1, le=1000, description="Limite de registros"),
    offset: int = Query(0, ge=0, description="Offset para paginação"),
    db: Session = Depends(get_db)
):
    """
    Retorna lista de dados de operação com filtros opcionais
    
    - **variavel**: Filtrar por nome da variável (busca parcial)
    - **data_inicio**: Filtrar registros a partir desta data
    - **data_fim**: Filtrar registros até esta data
    - **limit**: Número máximo de registros (1-1000)
    - **offset**: Número de registros para pular (paginação)
    """
    query = db.query(DadosOperacao)
    
    # Aplicar filtros
    if variavel:
        query = query.filter(DadosOperacao.variavel.contains(variavel))
    
    if data_inicio:
        query = query.filter(DadosOperacao.data_hora >= data_inicio)
    
    if data_fim:
        query = query.filter(DadosOperacao.data_hora <= data_fim)
    
    # Ordenar por data mais recente
    query = query.order_by(DadosOperacao.data_hora.desc())
    
    # Aplicar paginação
    dados = query.offset(offset).limit(limit).all()
    
    return dados


@router.get("/dados/{dado_id}", response_model=DadosOperacaoResponse)
async def get_dado_by_id(dado_id: int, db: Session = Depends(get_db)):
    """Retorna um dado específico pelo ID"""
    dado = db.query(DadosOperacao).filter(DadosOperacao.id == dado_id).first()
    
    if not dado:
        raise HTTPException(status_code=404, detail="Dado não encontrado")
    
    return dado


@router.get("/dados/variavel/{variavel}", response_model=List[DadosOperacaoResponse])
async def get_dados_by_variavel(
    variavel: str,
    limit: int = Query(100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    """Retorna todos os dados de uma variável específica"""
    dados = db.query(DadosOperacao)\
        .filter(DadosOperacao.variavel == variavel)\
        .order_by(DadosOperacao.data_hora.desc())\
        .limit(limit)\
        .all()
    
    if not dados:
        raise HTTPException(
            status_code=404,
            detail=f"Nenhum dado encontrado para a variável '{variavel}'"
        )
    
    return dados


@router.get("/variaveis", response_model=List[str])
async def get_variaveis(db: Session = Depends(get_db)):
    """Retorna lista de todas as variáveis únicas"""
    variaveis = db.query(DadosOperacao.variavel)\
        .distinct()\
        .all()
    
    return [v[0] for v in variaveis]


@router.get("/stats", response_model=dict)
async def get_stats(db: Session = Depends(get_db)):
    """Retorna estatísticas dos dados"""
    total_registros = db.query(DadosOperacao).count()
    total_variaveis = db.query(DadosOperacao.variavel).distinct().count()
    
    # Último registro
    ultimo_registro = db.query(DadosOperacao)\
        .order_by(DadosOperacao.data_hora.desc())\
        .first()
    
    # Primeiro registro
    primeiro_registro = db.query(DadosOperacao)\
        .order_by(DadosOperacao.data_hora.asc())\
        .first()
    
    return {
        "total_registros": total_registros,
        "total_variaveis": total_variaveis,
        "primeiro_registro": primeiro_registro.data_hora.isoformat() if primeiro_registro else None,
        "ultimo_registro": ultimo_registro.data_hora.isoformat() if ultimo_registro else None
    }

