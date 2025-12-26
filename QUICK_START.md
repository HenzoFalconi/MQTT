# ⚡ Início Rápido

Guia rápido para começar a usar o projeto em 5 minutos.

## 🪟 Windows

### 1. Instalar Python (se não tiver)

```powershell
# Abra a Microsoft Store e instale "Python 3.11" ou "Python 3.12"
# OU baixe de: https://www.python.org/downloads/
# IMPORTANTE: Marque "Add Python to PATH" durante a instalação
```

### 2. Configurar o projeto

```powershell
# Navegue até a pasta do projeto
cd C:\Users\Falconi\Documents\MQTT

# Crie e ative ambiente virtual
python -m venv venv
.\venv\Scripts\Activate.ps1

# Se der erro de política, execute primeiro:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Instale dependências
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 3. Configurar banco de dados

**Opção A: Usar MySQL local**
- Instale MySQL ou XAMPP
- Crie o banco: `CREATE DATABASE producao;`

**Opção B: Usar Docker (mais fácil)**
```powershell
docker run --name mysql-mqtt -e MYSQL_ROOT_PASSWORD=admin -e MYSQL_DATABASE=producao -p 3306:3306 -d mysql:8.0
```

### 4. Configurar variáveis de ambiente

```powershell
# Copie o arquivo de exemplo
Copy-Item .env.example .env

# Edite o .env com suas configurações (use Notepad ou VS Code)
notepad .env
```

### 5. Criar tabelas

```powershell
python create_tables.py
```

### 6. Executar

```powershell
python run.py
```

Acesse: http://localhost:8000/docs

## 🐧 Linux/Mac

### 1. Configurar o projeto

```bash
# Crie e ative ambiente virtual
python3 -m venv venv
source venv/bin/activate

# Instale dependências
pip install -r requirements.txt
```

### 2. Configurar banco de dados

```bash
# Instalar MySQL/MariaDB
sudo apt install mariadb-server mariadb-client  # Ubuntu/Debian
# ou
brew install mariadb  # macOS

# Criar banco
sudo mysql -u root -p
CREATE DATABASE producao;
```

### 3. Configurar variáveis de ambiente

```bash
cp .env.example .env
nano .env  # ou use seu editor preferido
```

### 4. Criar tabelas e executar

```bash
python create_tables.py
python run.py
```

## ✅ Verificação

Se tudo estiver funcionando, você verá:

```
🚀 Iniciando MQTT Data Collection System...
📡 Broker MQTT: seu-broker.com
💾 Banco de dados: producao
🌐 API disponível em: http://localhost:8000
📚 Documentação em: http://localhost:8000/docs
✅ Conectado ao broker MQTT
✅ Consumidor MQTT iniciado em background
```

## 🆘 Problemas?

- **Python não encontrado**: Veja [INSTALL_WINDOWS.md](INSTALL_WINDOWS.md)
- **Erro de conexão**: Verifique o `.env` e se o MySQL está rodando
- **Dependências não instaladas**: Use `python -m pip` em vez de `pip`

