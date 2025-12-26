# Verificar se a aplicacao esta rodando
Write-Host "Verificando status da aplicacao...`n" -ForegroundColor Cyan

try {
    $response = Invoke-WebRequest -Uri "http://localhost:8000/api/v1/" -UseBasicParsing -TimeoutSec 3
    Write-Host "SUCESSO! A aplicacao esta rodando!`n" -ForegroundColor Green
    Write-Host "Acesse no navegador:" -ForegroundColor Cyan
    Write-Host "   http://localhost:8000/docs" -ForegroundColor White
    Write-Host "   http://localhost:8000/redoc`n" -ForegroundColor White
} catch {
    Write-Host "A aplicacao ainda nao esta respondendo ou ha um erro.`n" -ForegroundColor Yellow
    Write-Host "Verifique:" -ForegroundColor Cyan
    Write-Host "   1. Se executou: python run.py" -ForegroundColor White
    Write-Host "   2. Se ha erros no console" -ForegroundColor White
    Write-Host "   3. Se o MySQL esta configurado (opcional para testar a API)`n" -ForegroundColor White
}

