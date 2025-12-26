"""
Configuration Settings
Configurações do sistema usando variáveis de ambiente
"""

"""
Configuration Settings
Configurações do sistema usando variáveis de ambiente
"""

import os
from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Configurações da aplicação"""
    
    # MQTT Settings
    MQTT_BROKER: str = "1ce4694cef1a4e389f05e446b6a52cc6.s1.eu.hivemq.cloud"
    MQTT_PORT: int = 8883
    MQTT_USERNAME: str = "smart40n1"
    MQTT_PASSWORD: str = "iOTC39Mc1dLg"
    MQTT_TOPIC: str = "#"
    MQTT_USE_TLS: bool = True
    
    # Database Settings
    DB_HOST: str = "localhost"
    DB_PORT: int = 3306
    DB_USER: str = "root"
    DB_PASSWORD: str = "admin"
    DB_NAME: str = "producao"
    
    # API Settings
    API_TITLE: str = "MQTT Data Collection API"
    API_VERSION: str = "1.0.0"
    API_DESCRIPTION: str = "API REST para consulta de dados coletados via MQTT"
    DEBUG: bool = False
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# Instância global das configurações
settings = Settings()

