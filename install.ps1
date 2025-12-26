
]# Script de Instalação para Windows
# Execute: .\install.ps1

Write-Host "🚀 Instalador do MQTT Data Collection System" -ForegroundColor Cyan
Write-Host "============================================`n" -ForegroundColor Cyan

# Verificar Python
Write-Host "📋 Verificando Python..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✅ Python encontrado: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Python não encontrado!" -ForegroundColor Red
    Write-Host "`nPor favor, instale o Python primeiro:" -ForegroundColor Yellow
    Write-Host "1. Acesse: https://www.python.org/downloads/" -ForegroundColor White
    Write-Host "2. Baixe e instale o Python 3.8 ou superior" -ForegroundColor White
    Write-Host "3. IMPORTANTE: Marque 'Add Python to PATH' durante a instalação" -ForegroundColor White
    Write-Host "4. Reinicie o PowerShell e execute este script novamente`n" -ForegroundColor White
    exit 1
}

# Verificar pip
Write-Host "`n📦 Verificando pip..." -ForegroundColor Yellow
try {
    $pipVersion = python -m pip --version 2>&1
    Write-Host "✅ pip encontrado: $pipVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ pip não encontrado!" -ForegroundColor Red
    exit 1
}

# Criar ambiente virtual
Write-Host "`n🔧 Criando ambiente virtual..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "⚠️  Ambiente virtual já existe. Pulando criação..." -ForegroundColor Yellow
} else {
    python -m venv venv
    if ($LASTEXITCODE -eq 0) {
        Write-Host "✅ Ambiente virtual criado com sucesso!" -ForegroundColor Green
    } else {
        Write-Host "❌ Erro ao criar ambiente virtual!" -ForegroundColor Red
        exit 1
    }
}

# Ativar ambiente virtual
Write-Host "`n🔌 Ativando ambiente virtual..." -ForegroundColor Yellow
if (Test-Path "venv\Scripts\Activate.ps1") {
    & .\venv\Scripts\Activate.ps1
    Write-Host "✅ Ambiente virtual ativado!" -ForegroundColor Green
} else {
    Write-Host "❌ Erro ao ativar ambiente virtual!" -ForegroundColor Red
    exit 1
}

# Atualizar pip
Write-Host "`n⬆️  Atualizando pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip --quiet
Write-Host "✅ pip atualizado!" -ForegroundColor Green

# Instalar dependências
Write-Host "`n📥 Instalando dependências..." -ForegroundColor Yellow
Write-Host "Isso pode levar alguns minutos...`n" -ForegroundColor Gray
python -m pip install -r requirements.txt

if ($LASTEXITCODE -eq 0) {
    Write-Host "`n✅ Dependências instaladas com sucesso!" -ForegroundColor Green
} else {
    Write-Host "`n❌ Erro ao instalar dependências!" -ForegroundColor Red
    exit 1
}

# Criar arquivo .env se não existir
Write-Host "`n⚙️  Configurando variáveis de ambiente..." -ForegroundColor Yellow
if (Test-Path ".env") {
    Write-Host "⚠️  Arquivo .env já existe. Pulando criação..." -ForegroundColor Yellow
} else {
    if (Test-Path ".env.example") {
        Copy-Item .env.example .env
        Write-Host "✅ Arquivo .env criado a partir do .env.example" -ForegroundColor Green
        Write-Host "⚠️  IMPORTANTE: Edite o arquivo .env com suas configurações!" -ForegroundColor Yellow
    } else {
        Write-Host "⚠️  Arquivo .env.example não encontrado. Crie o .env manualmente." -ForegroundColor Yellow
    }
}

# Resumo
Write-Host "`n" -NoNewline
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "✅ Instalação concluída com sucesso!" -ForegroundColor Green
Write-Host "============================================`n" -ForegroundColor Cyan

Write-Host "📝 Próximos passos:" -ForegroundColor Yellow
Write-Host "1. Configure o arquivo .env com suas credenciais" -ForegroundColor White
Write-Host "2. Certifique-se de que o MySQL está rodando" -ForegroundColor White
Write-Host "3. Execute: python create_tables.py" -ForegroundColor White
Write-Host "4. Execute: python run.py`n" -ForegroundColor White

Write-Host "📚 Documentação:" -ForegroundColor Yellow
Write-Host "- Guia completo: INSTALL_WINDOWS.md" -ForegroundColor White
Write-Host "- Início rápido: QUICK_START.md" -ForegroundColor White
Write-Host "- README: README.md`n" -ForegroundColor White

Write-Host "🎉 Pronto para começar!" -ForegroundColor Green

