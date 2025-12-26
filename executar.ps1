# Script para executar o projeto MQTT
# Execute: .\executar.ps1

Write-Host "🚀 MQTT Data Collection System" -ForegroundColor Cyan
Write-Host "==============================`n" -ForegroundColor Cyan

# Verificar se o ambiente virtual existe
if (-not (Test-Path "venv")) {
    Write-Host "❌ Ambiente virtual não encontrado!" -ForegroundColor Red
    Write-Host "Execute primeiro: .\install.ps1" -ForegroundColor Yellow
    exit 1
}

# Ativar ambiente virtual
Write-Host "🔌 Ativando ambiente virtual..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

# Verificar dependências
Write-Host "📦 Verificando dependências..." -ForegroundColor Yellow
try {
    python -c "import fastapi, uvicorn, sqlalchemy, paho.mqtt.client" 2>&1 | Out-Null
    Write-Host "✅ Dependências OK`n" -ForegroundColor Green
} catch {
    Write-Host "❌ Dependências não instaladas!" -ForegroundColor Red
    Write-Host "Execute: python -m pip install -r requirements.txt" -ForegroundColor Yellow
    exit 1
}

# Verificar arquivo .env
if (-not (Test-Path ".env")) {
    Write-Host "⚠️  Arquivo .env não encontrado!" -ForegroundColor Yellow
    if (Test-Path ".env.example") {
        Copy-Item .env.example .env
        Write-Host "✅ Arquivo .env criado a partir do .env.example" -ForegroundColor Green
        Write-Host "⚠️  IMPORTANTE: Edite o .env com suas configurações!" -ForegroundColor Yellow
        Write-Host "   Pressione qualquer tecla para continuar ou Ctrl+C para cancelar..." -ForegroundColor Gray
        $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    }
}

Write-Host ""
Write-Host "🚀 Iniciando aplicação...`n" -ForegroundColor Green
Write-Host "📝 A aplicação estará disponível em:" -ForegroundColor Cyan
Write-Host "   - API: http://localhost:8000" -ForegroundColor White
Write-Host "   - Documentação: http://localhost:8000/docs" -ForegroundColor White
Write-Host "   - ReDoc: http://localhost:8000/redoc`n" -ForegroundColor White
Write-Host "⚠️  Para parar, pressione Ctrl+C`n" -ForegroundColor Yellow
Write-Host "-" * 50 -ForegroundColor Gray
Write-Host ""

# Executar aplicação
python run.py

