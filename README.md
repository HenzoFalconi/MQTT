# 🚀 MQTT Data Collection System

Sistema profissional de coleta de dados via MQTT com armazenamento em banco de dados MySQL/MariaDB e API REST para consulta.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104-green.svg)
![MQTT](https://img.shields.io/badge/MQTT-Paho-orange.svg)
![MySQL](https://img.shields.io/badge/MySQL-8.0+-blue.svg)

## 📋 Índice

- [Características](#-características)
- [Tecnologias](#-tecnologias)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Pré-requisitos](#-pré-requisitos)
- [Instalação](#-instalação)
- [Configuração](#-configuração)
- [Uso](#-uso)
- [API Endpoints](#-api-endpoints)
- [Documentação da API](#-documentação-da-api)
- [Exemplos de Uso](#-exemplos-de-uso)
- [Guias Adicionais](#-guias-adicionais)
- [Contribuindo](#-contribuindo)
- [Licença](#-licença)

## ✨ Características

- ✅ Consumidor MQTT assíncrono em background
- ✅ Armazenamento automático em banco de dados MySQL/MariaDB
- ✅ API REST completa com FastAPI
- ✅ Documentação interativa (Swagger/OpenAPI)
- ✅ Suporte a TLS/SSL para MQTT
- ✅ Filtros e paginação na API
- ✅ Estrutura modular e escalável
- ✅ Logging completo
- ✅ Configuração via variáveis de ambiente
- ✅ Pronto para produção

## 🛠 Tecnologias

- **Python 3.8+**
- **FastAPI** - Framework web moderno e rápido
- **SQLAlchemy** - ORM para banco de dados
- **Paho MQTT** - Cliente MQTT
- **Pydantic** - Validação de dados
- **MySQL/MariaDB** - Banco de dados relacional
- **Uvicorn** - Servidor ASGI

## 📁 Estrutura do Projeto

```
MQTT/
├── app/
│   ├── __init__.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── routers.py          # Rotas da API REST
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py           # Configurações
│   ├── db/
│   │   ├── __init__.py
│   │   ├── database.py         # Conexão com banco
│   │   ├── models.py           # Modelos SQLAlchemy
│   │   └── schemas.py          # Schemas Pydantic
│   └── mqtt/
│       ├── __init__.py
│       └── consumer.py         # Consumidor MQTT
├── main.py                     # Aplicação principal
├── create_tables.py            # Script para criar tabelas
├── requirements.txt            # Dependências Python
├── .env.example               # Exemplo de variáveis de ambiente
├── .gitignore
└── README.md
```

## 📦 Pré-requisitos

- Python 3.8 ou superior
- MySQL 8.0+ ou MariaDB 10.3+
- Conta em um broker MQTT (HiveMQ Cloud, Mosquitto, etc.)

## 🔧 Instalação

### Instalação Rápida

**Windows (PowerShell):**
```powershell
# Execute o script de instalação automática
.\install.ps1
```

**Linux/Mac:**
```bash
git clone https://github.com/seu-usuario/MQTT.git
cd MQTT
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Instalação Manual

#### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/MQTT.git
cd MQTT
```

#### 2. Crie um ambiente virtual

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

> 💡 **Nota para Windows**: 
> - Se tiver problemas, use `python -m pip` em vez de `pip`
> - Consulte o guia detalhado: [INSTALL_WINDOWS.md](INSTALL_WINDOWS.md)
> - Ou use o script automático: `.\install.ps1`

#### 3. Instale as dependências

**Linux/Mac:**
```bash
pip install -r requirements.txt
```

**Windows:**
```powershell
python -m pip install -r requirements.txt
```

### 4. Configure o banco de dados

Crie o banco de dados MySQL/MariaDB:

```sql
CREATE DATABASE IF NOT EXISTS producao;
USE producao;
```

### 5. Configure as variáveis de ambiente

Copie o arquivo `.env.example` para `.env`:

```bash
cp .env.example .env
```

Edite o arquivo `.env` com suas configurações:

```env
# MQTT Configuration
MQTT_BROKER=seu-broker.mqtt.com
MQTT_PORT=8883
MQTT_USERNAME=seu-usuario
MQTT_PASSWORD=sua-senha
MQTT_TOPIC=#
MQTT_USE_TLS=true

# Database Configuration
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=sua-senha
DB_NAME=producao

# Application Configuration
DEBUG=false
```

### 6. Crie as tabelas no banco de dados

```bash
python create_tables.py
```

## 🚀 Uso

### Iniciar a aplicação

```bash
python main.py
```

Ou usando uvicorn diretamente:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

A aplicação estará disponível em:
- **API**: http://localhost:8000
- **Documentação Interativa**: http://localhost:8000/docs
- **Documentação Alternativa**: http://localhost:8000/redoc

### Verificar logs

O consumidor MQTT iniciará automaticamente em background e começará a receber mensagens. Os logs aparecerão no console.

## 📡 API Endpoints

### Endpoints Principais

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| GET | `/` | Informações da API |
| GET | `/api/v1/health` | Status da API e banco de dados |
| GET | `/api/v1/dados` | Lista todos os dados (com filtros) |
| GET | `/api/v1/dados/{id}` | Busca dado por ID |
| GET | `/api/v1/dados/variavel/{variavel}` | Busca dados por variável |
| GET | `/api/v1/variaveis` | Lista todas as variáveis únicas |
| GET | `/api/v1/stats` | Estatísticas dos dados |

### Exemplos de Uso

#### Buscar todos os dados
```bash
curl http://localhost:8000/api/v1/dados
```

#### Buscar dados com filtros
```bash
curl "http://localhost:8000/api/v1/dados?variavel=temperature&limit=10"
```

#### Buscar dados por período
```bash
curl "http://localhost:8000/api/v1/dados?data_inicio=2024-01-01T00:00:00&data_fim=2024-12-31T23:59:59"
```

#### Buscar estatísticas
```bash
curl http://localhost:8000/api/v1/stats
```

## 📚 Documentação da API

A documentação interativa está disponível em:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 💡 Exemplos de Uso

Para exemplos práticos de uso da API, consulte o arquivo [EXAMPLES.md](EXAMPLES.md) que contém:
- Exemplos de consultas básicas e avançadas
- Código em Python e JavaScript
- Exemplos de visualização de dados
- Testes com Postman

## 📚 Guias Adicionais

- **[QUICK_START.md](QUICK_START.md)** - Guia de início rápido (5 minutos)
- **[INSTALL_WINDOWS.md](INSTALL_WINDOWS.md)** - Guia completo de instalação para Windows
- **[EXAMPLES.md](EXAMPLES.md)** - Exemplos práticos de uso da API
- **[install.ps1](install.ps1)** - Script de instalação automática para Windows

## 🔒 Segurança

⚠️ **Importante**: Antes de colocar em produção:

1. Altere todas as senhas padrão
2. Configure CORS adequadamente no `main.py`
3. Use HTTPS em produção
4. Mantenha as credenciais seguras (não commite o `.env`)
5. Configure firewall adequadamente

## 🐛 Troubleshooting

### Erro de conexão com banco de dados
- Verifique se o MySQL/MariaDB está rodando
- Confirme as credenciais no `.env`
- Certifique-se de que o banco de dados existe

### Erro de conexão MQTT
- Verifique as credenciais do broker MQTT
- Confirme se o broker está acessível
- Verifique se a porta está correta (8883 para TLS, 1883 para não-TLS)

### Tabelas não criadas
- Execute `python create_tables.py`
- Verifique permissões do usuário do banco de dados

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:

1. Fazer fork do projeto
2. Criar uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abrir um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 👤 Autor

**Seu Nome**
- GitHub: [HenzoFalconi](https://github.com/HenzoFalconi)
- Email: henzofalconi@gmail.com

## 🙏 Agradecimentos

- FastAPI pela excelente documentação
- Comunidade Python
- Todos os contribuidores

---

⭐ Se este projeto foi útil para você, considere dar uma estrela!

