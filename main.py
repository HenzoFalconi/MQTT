"""
Main Application
Aplicação principal FastAPI com consumidor MQTT em background
"""

import asyncio
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.routers import router
from app.mqtt.consumer import MQTTConsumer
import threading

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Instância global do consumidor MQTT
mqtt_consumer = None
mqtt_thread = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Gerencia o ciclo de vida da aplicação"""
    global mqtt_consumer, mqtt_thread
    
    # Startup: Iniciar consumidor MQTT em thread separada
    logger.info("🚀 Iniciando aplicação...")
    mqtt_consumer = MQTTConsumer()
    
    def run_mqtt_consumer():
        mqtt_consumer.start()
    
    mqtt_thread = threading.Thread(target=run_mqtt_consumer, daemon=True)
    mqtt_thread.start()
    logger.info("✅ Consumidor MQTT iniciado em background")
    
    yield
    
    # Shutdown: Parar consumidor MQTT
    logger.info("⏹️ Parando aplicação...")
    if mqtt_consumer:
        mqtt_consumer.stop()
    logger.info("✅ Aplicação finalizada")


# Criar aplicação FastAPI
app = FastAPI(
    title=settings.API_TITLE,
    version=settings.API_VERSION,
    description=settings.API_DESCRIPTION,
    lifespan=lifespan
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, especificar origens permitidas
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir rotas
app.include_router(router)


@app.get("/")
async def root():
    """Endpoint raiz"""
    return {
        "message": "MQTT Data Collection System",
        "version": settings.API_VERSION,
        "docs": "/docs",
        "status": "online"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level="info"
    )

