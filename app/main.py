from itertools import count

from fastapi import FastAPI, status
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


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/tarefas", status_code=status.HTTP_201_CREATED)
async def criar_tarefa(dados: TarefaCriacao) -> Tarefa:
    tarefa = Tarefa(id=next(_ids), titulo=dados.titulo, concluida=False)
    _tarefas[tarefa.id] = tarefa
    return tarefa
