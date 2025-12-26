# 🪟 Guia de Instalação para Windows

Este guia vai te ajudar a instalar e configurar o projeto MQTT no Windows.

## 📋 Pré-requisitos

1. **Python 3.8 ou superior**
2. **MySQL ou MariaDB** (ou usar Docker)
3. **Git** (opcional, para clonar o repositório)

## 🔧 Passo 1: Instalar Python

### Opção A: Instalar via Microsoft Store (Recomendado)

1. Abra a **Microsoft Store**
2. Procure por **"Python 3.11"** ou **"Python 3.12"**
3. Clique em **Instalar**
4. Após a instalação, reinicie o PowerShell

### Opção B: Instalar via python.org (Recomendado para desenvolvimento)

1. Acesse: https://www.python.org/downloads/
2. Baixe a versão mais recente do Python (3.11 ou 3.12)
3. **IMPORTANTE**: Durante a instalação, marque a opção **"Add Python to PATH"**
4. Clique em **"Install Now"**
5. Após a instalação, reinicie o PowerShell

### Verificar instalação

Abra um novo PowerShell e execute:

```powershell
python --version
# Deve mostrar: Python 3.x.x

python -m pip --version
# Deve mostrar a versão do pip
```

## 🔧 Passo 2: Instalar MySQL/MariaDB

### Opção A: Instalar MySQL

1. Baixe o MySQL Installer: https://dev.mysql.com/downloads/installer/
2. Escolha a versão **MySQL Community Server**
3. Durante a instalação:
   - Escolha **"Developer Default"**
   - Configure uma senha para o usuário `root`
   - Anote a senha para usar no `.env`

### Opção B: Usar Docker (Mais fácil)

Se você tem Docker instalado:

```powershell
docker run --name mysql-mqtt -e MYSQL_ROOT_PASSWORD=admin -e MYSQL_DATABASE=producao -p 3306:3306 -d mysql:8.0
```

### Opção C: Usar XAMPP (Mais simples)

1. Baixe o XAMPP: https://www.apachefriends.org/
2. Instale e inicie o MySQL pelo painel de controle do XAMPP
3. A senha padrão do root geralmente é vazia (deixe em branco no `.env`)

## 🔧 Passo 3: Configurar o Projeto

### 1. Navegue até a pasta do projeto

```powershell
cd C:\Users\Falconi\Documents\MQTT
```

### 2. Crie um ambiente virtual

```powershell
python -m venv venv
```

### 3. Ative o ambiente virtual

```powershell
.\venv\Scripts\Activate.ps1
```

**Se der erro de política de execução**, execute primeiro:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Depois tente ativar novamente:

```powershell
.\venv\Scripts\Activate.ps1
```

Você deve ver `(venv)` no início da linha do PowerShell.

### 4. Instale as dependências

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Configure as variáveis de ambiente

Copie o arquivo de exemplo:

```powershell
Copy-Item .env.example .env
```

Edite o arquivo `.env` com um editor de texto (Notepad, VS Code, etc.) e configure:

```env
# MQTT Configuration
MQTT_BROKER=1ce4694cef1a4e389f05e446b6a52cc6.s1.eu.hivemq.cloud
MQTT_PORT=8883
MQTT_USERNAME=smart40n1
MQTT_PASSWORD=iOTC39Mc1dLg
MQTT_TOPIC=#
MQTT_USE_TLS=true

# Database Configuration
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=admin  # Altere para a senha do seu MySQL
DB_NAME=producao

# Application Configuration
DEBUG=false
```

### 6. Crie o banco de dados

Conecte-se ao MySQL e crie o banco:

```powershell
# Se usar MySQL do XAMPP ou instalado localmente
mysql -u root -p
```

No MySQL, execute:

```sql
CREATE DATABASE IF NOT EXISTS producao;
USE producao;
EXIT;
```

Ou use o script Python:

```powershell
python create_tables.py
```

## 🚀 Passo 4: Executar o Projeto

### Iniciar a aplicação

```powershell
# Certifique-se de que o ambiente virtual está ativado
.\venv\Scripts\Activate.ps1

# Execute o projeto
python run.py
```

Ou:

```powershell
python main.py
```

### Acessar a aplicação

- **API**: http://localhost:8000
- **Documentação**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 🐛 Solução de Problemas

### Erro: "pip não é reconhecido"

**Solução**: Use `python -m pip` em vez de apenas `pip`

```powershell
python -m pip install -r requirements.txt
```

### Erro: "Python não é reconhecido"

**Solução**: 
1. Reinstale o Python marcando "Add Python to PATH"
2. Ou adicione manualmente ao PATH:
   - Procure por "Variáveis de Ambiente" no Windows
   - Adicione `C:\Users\SeuUsuario\AppData\Local\Programs\Python\Python3x` ao PATH
   - Adicione `C:\Users\SeuUsuario\AppData\Local\Programs\Python\Python3x\Scripts` ao PATH

### Erro: "Cannot activate virtual environment"

**Solução**: Execute no PowerShell como Administrador:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Erro de conexão com banco de dados

**Solução**:
1. Verifique se o MySQL está rodando
2. Confirme as credenciais no `.env`
3. Teste a conexão:

```powershell
mysql -u root -p -h localhost
```

### Erro: "ModuleNotFoundError"

**Solução**: Certifique-se de que o ambiente virtual está ativado e as dependências foram instaladas:

```powershell
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## 📝 Comandos Úteis

### Ativar ambiente virtual
```powershell
.\venv\Scripts\Activate.ps1
```

### Desativar ambiente virtual
```powershell
deactivate
```

### Verificar dependências instaladas
```powershell
python -m pip list
```

### Atualizar pip
```powershell
python -m pip install --upgrade pip
```

### Instalar uma dependência específica
```powershell
python -m pip install nome-do-pacote
```

## ✅ Verificação Final

Execute estes comandos para verificar se está tudo OK:

```powershell
# 1. Verificar Python
python --version

# 2. Verificar pip
python -m pip --version

# 3. Verificar ambiente virtual
.\venv\Scripts\Activate.ps1
python --version  # Deve mostrar a versão do Python

# 4. Verificar dependências
python -m pip list

# 5. Testar importação
python -c "import fastapi; print('FastAPI OK')"
python -c "import paho.mqtt.client; print('MQTT OK')"
python -c "import sqlalchemy; print('SQLAlchemy OK')"
```

Se todos os comandos funcionarem, você está pronto! 🎉

## 🆘 Precisa de Ajuda?

- Verifique os logs da aplicação
- Consulte o arquivo `README.md` para mais informações
- Verifique o arquivo `EXAMPLES.md` para exemplos de uso

