# 🐍 Como Instalar Python no Windows

## Método 1: Microsoft Store (Mais Fácil) ⭐

1. Abra a **Microsoft Store** no Windows
2. Procure por **"Python 3.11"** ou **"Python 3.12"**
3. Clique em **"Obter"** ou **"Instalar"**
4. Aguarde a instalação
5. **Reinicie o PowerShell** após a instalação
6. Teste: `python --version`

## Método 2: Site Oficial (Recomendado para Desenvolvimento)

1. Acesse: **https://www.python.org/downloads/**
2. Clique em **"Download Python 3.x.x"** (versão mais recente)
3. Execute o instalador baixado
4. **⚠️ IMPORTANTE**: Marque a opção **"Add Python to PATH"** ✅
5. Clique em **"Install Now"**
6. Aguarde a instalação
7. **Reinicie o PowerShell** após a instalação
8. Teste: `python --version`

## Verificar Instalação

Abra um **novo PowerShell** e execute:

```powershell
python --version
# Deve mostrar: Python 3.x.x

python -m pip --version
# Deve mostrar a versão do pip
```

## Depois de Instalar

Volte para a pasta do projeto e execute:

```powershell
cd C:\Users\Falconi\Documents\MQTT
.\install.ps1
```

Ou manualmente:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## ⚠️ Problemas Comuns

### "Python não é reconhecido" mesmo após instalar

**Solução:**
1. Feche e abra um **novo PowerShell** (não apenas reinicie)
2. Verifique se marcou "Add Python to PATH" durante a instalação
3. Se não marcou, reinstale o Python marcando essa opção

### Erro de política de execução

Se ao executar `.\install.ps1` der erro de política:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Depois execute novamente:
```powershell
.\install.ps1
```

