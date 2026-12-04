from itertools import count
from pathlib import Path

from fastapi import FastAPI, HTTPException, status
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI(title="API de tarefas")


class TarefaCriacao(BaseModel):
    titulo: str


class TarefaAtualizacao(TarefaCriacao):
    concluida: bool


class Tarefa(TarefaAtualizacao):
    id: int


_tarefas: dict[int, Tarefa] = {}
_ids = count(1)


@app.get("/", include_in_schema=False)
async def interface_web() -> FileResponse:
    return FileResponse(Path(__file__).with_name("index.html"), media_type="text/html")


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/tarefas", status_code=status.HTTP_201_CREATED)
async def criar_tarefa(dados: TarefaCriacao) -> Tarefa:
    tarefa = Tarefa(id=next(_ids), titulo=dados.titulo, concluida=False)
    _tarefas[tarefa.id] = tarefa
    return tarefa


@app.get("/tarefas")
async def listar_tarefas() -> list[Tarefa]:
    return list(_tarefas.values())


@app.get("/tarefas/{id}")
async def obter_tarefa(id: int) -> Tarefa:
    tarefa = _tarefas.get(id)
    if tarefa is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarefa não encontrada")
    return tarefa


@app.put("/tarefas/{id}")
async def atualizar_tarefa(id: int, dados: TarefaAtualizacao) -> Tarefa:
    if id not in _tarefas:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Tarefa não encontrada")
    tarefa = Tarefa(id=id, titulo=dados.titulo, concluida=dados.concluida)
    _tarefas[id] = tarefa
    return tarefa
