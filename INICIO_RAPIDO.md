# ⚡ Início Rápido - Ver o Projeto Rodando

## 🎯 Passo a Passo Rápido

### 1️⃣ Instalar Python (se não tiver)

**Opção A - Microsoft Store:**
1. Abra a **Microsoft Store**
2. Procure **"Python 3.11"** ou **"Python 3.12"**
3. Clique em **Instalar**
4. **Reinicie o PowerShell**

**Opção B - Site Oficial:**
1. Acesse: https://www.python.org/downloads/
2. Baixe e instale
3. **⚠️ IMPORTANTE**: Marque **"Add Python to PATH"**
4. **Reinicie o PowerShell**

### 2️⃣ Verificar Python

```powershell
python --version
```

Se mostrar a versão, está OK! ✅

### 3️⃣ Instalar Dependências

```powershell
# Na pasta do projeto
cd C:\Users\Falconi\Documents\MQTT

# Execute o script de instalação
.\install.ps1
```

Ou manualmente:

```powershell
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
.\venv\Scripts\Activate.ps1

# Instalar dependências
python -m pip install -r requirements.txt
```

### 4️⃣ Configurar Banco de Dados

**Opção A - Docker (Mais fácil):**
```powershell
docker run --name mysql-mqtt -e MYSQL_ROOT_PASSWORD=admin -e MYSQL_DATABASE=producao -p 3306:3306 -d mysql:8.0
```

**Opção B - MySQL Local:**
- Instale MySQL ou XAMPP
- Crie o banco: `CREATE DATABASE producao;`

### 5️⃣ Configurar .env

```powershell
# Copiar arquivo de exemplo
Copy-Item .env.example .env

# Editar com suas configurações
notepad .env
```

Configure pelo menos:
- `DB_PASSWORD` - senha do MySQL
- `MQTT_BROKER`, `MQTT_USERNAME`, `MQTT_PASSWORD` - credenciais MQTT

### 6️⃣ Criar Tabelas

```powershell
python create_tables.py
```

### 7️⃣ Executar o Projeto 🚀

```powershell
python run.py
```

Ou:

```powershell
python main.py
```

### 8️⃣ Acessar

Abra no navegador:
- **API**: http://localhost:8000
- **Documentação**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## ✅ Verificação Rápida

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

- **Python não encontrado**: Veja `COMO_INSTALAR_PYTHON.md`
- **Erro de dependências**: Use `python -m pip` em vez de `pip`
- **Erro de banco**: Verifique se MySQL está rodando e as credenciais no `.env`

