import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.types import TextContent


async def chamar_tool(session: ClientSession, nome: str, argumentos: dict) -> dict:
    resposta = await session.call_tool(nome, argumentos)
    if resposta.isError:
        detalhes = " ".join(
            bloco.text for bloco in resposta.content if isinstance(bloco, TextContent)
        )
        raise RuntimeError(f"Falha em {nome}: {detalhes}")
    if resposta.structuredContent is None:
        raise RuntimeError(f"A tool {nome} não retornou dados estruturados.")
    return resposta.structuredContent


async def main() -> dict:
    servidor = Path(__file__).resolve().with_name("servidor_mcp.py")
    parametros = StdioServerParameters(command=sys.executable, args=[str(servidor)])
    async with stdio_client(parametros) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as session:
            await session.initialize()
            tools = await session.list_tools()
            criada = await chamar_tool(session, "criar_tarefa", {"titulo": "tarefa via mcp"})
            listagem = await chamar_tool(session, "listar_tarefas", {})

    return {
        "tools": [tool.name for tool in tools.tools],
        "criar_resultado": criada,
        "listar_resultado": listagem["result"],
    }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main()), ensure_ascii=False))
