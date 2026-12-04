from typing import Any

import httpx
from mcp.server.fastmcp import FastMCP

API_TAREFAS = "http://localhost:8000/tarefas"
mcp = FastMCP("tarefas-mcp", log_level="WARNING")


@mcp.tool()
def criar_tarefa(titulo: str) -> dict[str, Any]:
    """Cria uma tarefa com o título informado e retorna a tarefa criada."""
    resposta = httpx.post(API_TAREFAS, json={"titulo": titulo}, timeout=10)
    resposta.raise_for_status()
    return resposta.json()


@mcp.tool()
def listar_tarefas() -> list[dict[str, Any]]:
    """Lista as tarefas cadastradas na API, com o estado de conclusão de cada uma."""
    resposta = httpx.get(API_TAREFAS, timeout=10)
    resposta.raise_for_status()
    return resposta.json()


if __name__ == "__main__":
    mcp.run(transport="stdio")
