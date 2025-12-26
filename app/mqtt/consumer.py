"""
MQTT Consumer
Consumidor MQTT para receber e processar mensagens
"""

import json
import logging
from typing import Callable, Optional
import paho.mqtt.client as mqtt
from app.core.config import settings
from app.db.database import SessionLocal
from app.db.models import DadosOperacao

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class MQTTConsumer:
    """Classe para consumir mensagens MQTT e salvar no banco de dados"""
    
    def __init__(self):
        self.client = mqtt.Client(client_id="mqtt_consumer_python")
        self.setup_client()
        self.db = None
    
    def setup_client(self):
        """Configura o cliente MQTT"""
        # Configurar TLS se necessário
        if settings.MQTT_USE_TLS:
            self.client.tls_set()
        
        # Configurar credenciais
        self.client.username_pw_set(
            username=settings.MQTT_USERNAME,
            password=settings.MQTT_PASSWORD
        )
        
        # Configurar callbacks
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message
        self.client.on_disconnect = self.on_disconnect
        self.client.on_subscribe = self.on_subscribe
    
    def on_connect(self, client, userdata, flags, rc):
        """Callback quando conecta ao broker"""
        if rc == 0:
            logger.info(f"✅ Conectado ao broker MQTT: {settings.MQTT_BROKER}")
            logger.info(f"📡 Inscrevendo-se no tópico: {settings.MQTT_TOPIC}")
            client.subscribe(settings.MQTT_TOPIC, qos=1)
        else:
            logger.error(f"❌ Falha na conexão. Código: {rc}")
    
    def on_subscribe(self, client, userdata, mid, granted_qos):
        """Callback quando se inscreve em um tópico"""
        logger.info(f"✅ Inscrito no tópico com QoS: {granted_qos}")
    
    def on_message(self, client, userdata, msg):
        """Callback quando recebe uma mensagem"""
        try:
            topic = msg.topic
            payload = msg.payload.decode('utf-8')
            
            logger.info(f"📨 Mensagem recebida - Tópico: {topic}")
            logger.debug(f"📦 Payload: {payload}")
            
            # Tentar parsear como JSON
            try:
                data = json.loads(payload)
                self.save_to_database(topic, data)
            except json.JSONDecodeError:
                # Se não for JSON, salvar como string simples
                self.save_to_database(topic, {"valor": payload})
                
        except Exception as e:
            logger.error(f"❌ Erro ao processar mensagem: {str(e)}")
    
    def on_disconnect(self, client, userdata, rc):
        """Callback quando desconecta do broker"""
        if rc != 0:
            logger.warning(f"⚠️ Desconexão inesperada do broker. Código: {rc}")
        else:
            logger.info("🔌 Desconectado do broker MQTT")
    
    def save_to_database(self, topic: str, data: dict):
        """Salva os dados recebidos no banco de dados"""
        db = SessionLocal()
        try:
            # Se data é um dicionário, salvar cada chave-valor
            if isinstance(data, dict):
                for variavel, valor in data.items():
                    # Ignorar campos especiais
                    if variavel.lower() in ['timestamp', 'time', 'date']:
                        continue
                    
                    registro = DadosOperacao(
                        variavel=f"{topic}/{variavel}" if variavel != "valor" else topic,
                        valor=str(valor)
                    )
                    db.add(registro)
            else:
                # Se não for dicionário, salvar como único registro
                registro = DadosOperacao(
                    variavel=topic,
                    valor=str(data)
                )
                db.add(registro)
            
            db.commit()
            logger.info(f"💾 Dados salvos no banco de dados")
            
        except Exception as e:
            logger.error(f"❌ Erro ao salvar no banco de dados: {str(e)}")
            db.rollback()
        finally:
            db.close()
    
    def connect(self):
        """Conecta ao broker MQTT"""
        try:
            logger.info(f"🔌 Conectando ao broker MQTT: {settings.MQTT_BROKER}:{settings.MQTT_PORT}")
            self.client.connect(
                host=settings.MQTT_BROKER,
                port=settings.MQTT_PORT,
                keepalive=60
            )
            return True
        except Exception as e:
            logger.error(f"❌ Erro ao conectar: {str(e)}")
            return False
    
    def start(self):
        """Inicia o loop do consumidor MQTT"""
        if self.connect():
            logger.info("🚀 Consumidor MQTT iniciado")
            try:
                self.client.loop_forever()
            except KeyboardInterrupt:
                logger.info("⏹️ Parando consumidor MQTT...")
                self.stop()
    
    def stop(self):
        """Para o consumidor MQTT"""
        self.client.disconnect()
        logger.info("✅ Consumidor MQTT parado")

