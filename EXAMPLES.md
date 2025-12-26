# 📖 Exemplos de Uso

Este documento contém exemplos práticos de como usar a API MQTT Data Collection System.

## 🔍 Consultas Básicas

### 1. Listar todos os dados (últimos 100 registros)

```bash
curl http://localhost:8000/api/v1/dados
```

**Resposta:**
```json
[
  {
    "id": 1,
    "variavel": "sensor/temperature",
    "valor": "25.5",
    "data_hora": "2024-01-15T10:30:00"
  },
  {
    "id": 2,
    "variavel": "sensor/humidity",
    "valor": "60.2",
    "data_hora": "2024-01-15T10:31:00"
  }
]
```

### 2. Filtrar por variável

```bash
curl "http://localhost:8000/api/v1/dados?variavel=temperature"
```

### 3. Filtrar por período

```bash
curl "http://localhost:8000/api/v1/dados?data_inicio=2024-01-01T00:00:00&data_fim=2024-01-31T23:59:59"
```

### 4. Paginação

```bash
# Primeira página (10 registros)
curl "http://localhost:8000/api/v1/dados?limit=10&offset=0"

# Segunda página
curl "http://localhost:8000/api/v1/dados?limit=10&offset=10"
```

## 📊 Consultas Avançadas

### 5. Buscar dados de uma variável específica

```bash
curl http://localhost:8000/api/v1/dados/variavel/sensor/temperature
```

### 6. Obter estatísticas

```bash
curl http://localhost:8000/api/v1/stats
```

**Resposta:**
```json
{
  "total_registros": 1500,
  "total_variaveis": 5,
  "primeiro_registro": "2024-01-01T00:00:00",
  "ultimo_registro": "2024-01-15T23:59:59"
}
```

### 7. Listar todas as variáveis

```bash
curl http://localhost:8000/api/v1/variaveis
```

**Resposta:**
```json
[
  "sensor/temperature",
  "sensor/humidity",
  "sensor/pressure",
  "actuator/status"
]
```

### 8. Buscar dado por ID

```bash
curl http://localhost:8000/api/v1/dados/123
```

## 🐍 Exemplos em Python

### Consultar dados usando requests

```python
import requests
from datetime import datetime

# Base URL
BASE_URL = "http://localhost:8000/api/v1"

# Listar todos os dados
response = requests.get(f"{BASE_URL}/dados")
dados = response.json()
print(f"Total de registros: {len(dados)}")

# Filtrar por variável
response = requests.get(
    f"{BASE_URL}/dados",
    params={"variavel": "temperature", "limit": 10}
)
temperaturas = response.json()

# Filtrar por período
data_inicio = datetime(2024, 1, 1).isoformat()
data_fim = datetime(2024, 1, 31).isoformat()
response = requests.get(
    f"{BASE_URL}/dados",
    params={
        "data_inicio": data_inicio,
        "data_fim": data_fim
    }
)
dados_periodo = response.json()

# Obter estatísticas
response = requests.get(f"{BASE_URL}/stats")
stats = response.json()
print(f"Total de registros: {stats['total_registros']}")
print(f"Total de variáveis: {stats['total_variaveis']}")
```

## 🌐 Exemplos em JavaScript

### Consultar dados usando fetch

```javascript
const BASE_URL = 'http://localhost:8000/api/v1';

// Listar todos os dados
async function listarDados() {
  const response = await fetch(`${BASE_URL}/dados`);
  const dados = await response.json();
  console.log('Dados:', dados);
}

// Filtrar por variável
async function filtrarPorVariavel(variavel) {
  const response = await fetch(
    `${BASE_URL}/dados?variavel=${variavel}&limit=10`
  );
  const dados = await response.json();
  return dados;
}

// Obter estatísticas
async function obterEstatisticas() {
  const response = await fetch(`${BASE_URL}/stats`);
  const stats = await response.json();
  console.log('Estatísticas:', stats);
  return stats;
}

// Usar
listarDados();
filtrarPorVariavel('temperature');
obterEstatisticas();
```

## 📡 Publicar Mensagens MQTT (Teste)

Para testar o sistema, você pode publicar mensagens MQTT usando o mosquitto_pub:

```bash
# Instalar mosquitto-clients (Linux)
sudo apt install mosquitto-clients

# Publicar mensagem simples
mosquitto_pub -h seu-broker.com -p 8883 -u usuario -P senha \
  -t "sensor/temperature" -m "25.5"

# Publicar JSON
mosquitto_pub -h seu-broker.com -p 8883 -u usuario -P senha \
  -t "sensor/data" -m '{"temperature": 25.5, "humidity": 60.2}'
```

## 🔄 Monitoramento em Tempo Real

### Usando Python com polling

```python
import requests
import time
from datetime import datetime

BASE_URL = "http://localhost:8000/api/v1"

def monitorar_dados(intervalo=5):
    """Monitora novos dados a cada X segundos"""
    ultimo_id = 0
    
    while True:
        response = requests.get(
            f"{BASE_URL}/dados",
            params={"limit": 10}
        )
        dados = response.json()
        
        # Filtrar apenas novos dados
        novos_dados = [d for d in dados if d['id'] > ultimo_id]
        
        if novos_dados:
            ultimo_id = novos_dados[0]['id']
            for dado in novos_dados:
                print(f"[{dado['data_hora']}] {dado['variavel']}: {dado['valor']}")
        
        time.sleep(intervalo)

# Executar
monitorar_dados(intervalo=5)
```

## 📈 Visualização de Dados

### Exemplo com matplotlib

```python
import requests
import matplotlib.pyplot as plt
from datetime import datetime
import json

BASE_URL = "http://localhost:8000/api/v1"

# Buscar dados de temperatura
response = requests.get(
    f"{BASE_URL}/dados/variavel/sensor/temperature",
    params={"limit": 100}
)
dados = response.json()

# Extrair valores e timestamps
valores = [float(d['valor']) for d in dados]
timestamps = [datetime.fromisoformat(d['data_hora'].replace('Z', '+00:00')) 
              for d in dados]

# Plotar gráfico
plt.figure(figsize=(12, 6))
plt.plot(timestamps, valores, marker='o')
plt.title('Temperatura ao Longo do Tempo')
plt.xlabel('Data/Hora')
plt.ylabel('Temperatura (°C)')
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
```

## 🧪 Testes com Postman

1. Importe a coleção do Postman usando a URL: `http://localhost:8000/openapi.json`
2. Ou crie requisições manualmente:
   - GET `http://localhost:8000/api/v1/dados`
   - GET `http://localhost:8000/api/v1/stats`
   - GET `http://localhost:8000/api/v1/variaveis`

## 📝 Notas

- Todos os timestamps estão no formato ISO 8601
- A paginação padrão é 100 registros por página
- O limite máximo é 1000 registros por requisição
- Use filtros para melhorar a performance em grandes volumes de dados

