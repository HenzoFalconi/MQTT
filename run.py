"""
Script de inicialização simplificado
Execute este arquivo para iniciar a aplicação
"""

import uvicorn
from app.core.config import settings

if __name__ == "__main__":
    print("🚀 Iniciando MQTT Data Collection System...")
    print(f"📡 Broker MQTT: {settings.MQTT_BROKER}")
    print(f"💾 Banco de dados: {settings.DB_NAME}")
    print(f"🌐 API disponível em: http://localhost:8000")
    print(f"📚 Documentação em: http://localhost:8000/docs")
    print("-" * 50)
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level="info"
    )

