# Script para verificar e ajudar a instalar Python
Write-Host "🔍 Verificando instalação do Python..." -ForegroundColor Cyan
Write-Host ""

# Verificar Python
try {
    $pythonVersion = python --version 2>&1
    if ($pythonVersion -match "Python (\d+)\.(\d+)") {
        $majorVersion = [int]$matches[1]
        $minorVersion = [int]$matches[2]
        
        Write-Host "✅ Python encontrado: $pythonVersion" -ForegroundColor Green
        
        if ($majorVersion -ge 3 -and $minorVersion -ge 8) {
            Write-Host "✅ Versão compatível!" -ForegroundColor Green
            Write-Host ""
            Write-Host "🚀 Você pode executar o projeto agora:" -ForegroundColor Yellow
            Write-Host "   .\install.ps1" -ForegroundColor White
            exit 0
        } else {
            Write-Host "⚠️  Versão muito antiga. Recomendado Python 3.8 ou superior" -ForegroundColor Yellow
        }
    } else {
        Write-Host "✅ Python encontrado: $pythonVersion" -ForegroundColor Green
        Write-Host "⚠️  Não foi possível verificar a versão, mas parece estar instalado" -ForegroundColor Yellow
        Write-Host ""
        Write-Host "🚀 Tente executar:" -ForegroundColor Yellow
        Write-Host "   .\install.ps1" -ForegroundColor White
        exit 0
    }
} catch {
    Write-Host "❌ Python não encontrado!" -ForegroundColor Red
    Write-Host ""
}

# Python não encontrado - mostrar opções
Write-Host "📋 Python não está instalado ou não está no PATH" -ForegroundColor Yellow
Write-Host ""
Write-Host "Escolha uma opção para instalar:" -ForegroundColor Cyan
Write-Host ""
Write-Host "1️⃣  Microsoft Store (Mais fácil)" -ForegroundColor White
Write-Host "   - Abra a Microsoft Store" -ForegroundColor Gray
Write-Host "   - Procure por 'Python 3.11' ou 'Python 3.12'" -ForegroundColor Gray
Write-Host "   - Clique em Instalar" -ForegroundColor Gray
Write-Host ""
Write-Host "2️⃣  Site Oficial (Recomendado)" -ForegroundColor White
Write-Host "   - Acesse: https://www.python.org/downloads/" -ForegroundColor Gray
Write-Host "   - Baixe e instale" -ForegroundColor Gray
Write-Host "   - ⚠️  IMPORTANTE: Marque 'Add Python to PATH'" -ForegroundColor Yellow
Write-Host ""

# Tentar abrir Microsoft Store automaticamente
Write-Host "🔗 Tentando abrir Microsoft Store..." -ForegroundColor Cyan
try {
    Start-Process "ms-windows-store://search/?query=python" -ErrorAction SilentlyContinue
    Write-Host "✅ Microsoft Store aberta!" -ForegroundColor Green
} catch {
    Write-Host "⚠️  Não foi possível abrir automaticamente" -ForegroundColor Yellow
    Write-Host "   Abra manualmente e procure por 'Python 3.11'" -ForegroundColor Gray
}

Write-Host ""
Write-Host "📖 Para mais informações, consulte: COMO_INSTALAR_PYTHON.md" -ForegroundColor Cyan

Write-Host ""
Write-Host "💡 Dica: Após instalar o Python, reinicie o PowerShell!" -ForegroundColor Yellow

