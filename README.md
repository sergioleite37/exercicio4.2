# Exercício 4.2 — MCP Server para TODO List

MCP server que expõe ferramentas de IA para interagir com a API REST de tarefas do Exercício 4.1.

## Arquitetura

```
Agente / LLM ──MCP──▶ servidor_mcp.py ── HTTP ──▶ API 4.1 (localhost:8000)
```

## Ferramentas expostas

| Tool | Assinatura | O que faz |
|------|-----------|-----------|
| `criar_tarefa` | `criar_tarefa(titulo: str) -> dict` | POST /tarefas e devolve a tarefa criada |
| `listar_tarefas` | `listar_tarefas() -> list` | GET /tarefas e devolve a lista |

## Pré-requisitos

- Python ≥ 3.10
- API do Exercício 4.1 rodando em `http://localhost:8000`

## Como rodar

**Terminal A** — suba a API do 4.1:
```bash
cd ../ex41
uvicorn app.main:app --port 8000
```

**Terminal B** — instale dependências e execute o teste:
```bash
pip install -r requirements.txt
python cliente_teste.py
```

## Saída esperada

```json
{
  "tools": ["criar_tarefa", "listar_tarefas"],
  "criar_resultado": {"id": 1, "titulo": "tarefa via mcp", "concluida": false},
  "listar_resultado": [{"id": 1, "titulo": "tarefa via mcp", "concluida": false}]
}
```

## Reflexão

O MCP escondeu o protocolo HTTP — o agente não precisa saber que a API usa POST/GET, qual é a URL, o formato do corpo da requisição ou os status codes. Para quem chama, a criação de uma tarefa é apenas `criar_tarefa(titulo)`.
