# Transformação Digital

Repositório de exercícios da disciplina de Transformação Digital.

As atividades praticam versionamento com Git, colaboração pelo GitHub,
uso do GitHub CLI (`gh`) e automação com um agente de codificação.

## Sobre

Atividades de Maycon Douglas, da turma TD-2026-03.

Este mesmo repositório reúne as atividades. O agente auxilia na
preparação dos arquivos, no clone adicional, na colaboração por pull requests
e na avaliação pelo autograder.

No Git, `git add` prepara as alterações, `git commit` registra uma versão no
histórico local e `git push` envia os commits para o repositório no GitHub.

## Atividades

| Exercício | Prática |
| --- | --- |
| 1.1 | README, dois commits e publicação no GitHub |
| 1.2 | Autenticação no `gh`, branch, pull request e merge |
| 1.3 | Consulta e clone deste repositório com auxílio do agente |
| 1.4 | Criação de `CONTRIBUINDO.md` em uma branch e integração por PR |
| 2.1 | Mapa de atores da jornada de atendimento do Seguro-Desemprego pela URA CAIXA |
| 3.1 | Service Blueprint AS-IS do mesmo atendimento, com cinco camadas e diagrama |
| 4.1 | API REST de uma lista de tarefas com POST, GET e PUT |
| 4.2 | Servidor MCP local que cria e lista tarefas pela API do 4.1 |
| 5.1 | Consultas SQL geradas a partir de prompts em português |

## Exercício 2.1 — Mapa de atores

**Aluno:** Maycon Douglas — TD-2026-03.

**Serviço:** Atendimento ao Seguro-Desemprego pela URA da Caixa Econômica
Federal, CAIXA Cidadão 0800 726 0207.

O trabalho reúne pesquisa, duas auditorias, revisões, autoentrevista técnica
e mapa com inventário, RACI e diagrama de relações. A produção e as decisões
foram delegadas ao agente, conforme o plano de execução.

- [A_meta_prompt.md](exercicios/2.1/A_meta_prompt.md) — meta-prompt da pesquisa.
- [B_relatorio_assistente_v1.md](exercicios/2.1/B_relatorio_assistente_v1.md) — pesquisa inicial.
- [B_relatorio_auditoria_v1.md](exercicios/2.1/B_relatorio_auditoria_v1.md) — primeira auditoria.
- [B_relatorio_assistente_v2.md](exercicios/2.1/B_relatorio_assistente_v2.md) — revisão após a primeira auditoria.
- [B_relatorio_auditoria_v2.md](exercicios/2.1/B_relatorio_auditoria_v2.md) — segunda auditoria.
- [B_relatorio_assistente_v3.md](exercicios/2.1/B_relatorio_assistente_v3.md) — pesquisa final com deltas rastreados.
- [C_grill_transcript.md](exercicios/2.1/C_grill_transcript.md) — treze rodadas de autoentrevista e decisões.
- [C_mapa_atores.md](exercicios/2.1/C_mapa_atores.md) — mapa final de treze atores, relações e responsabilidades.

O 2.1 está arquivado em [exercicios/2.1](exercicios/2.1/README.md), com seu
próprio marcador. Para nova avaliação, execute `autograde validar 2.1` nessa
pasta.

## Exercício 3.1 — Service Blueprint AS-IS

**Aluno:** Maycon Douglas — TD-2026-03.

**Serviço:** Atendimento ao Seguro-Desemprego pela URA da Caixa Econômica
Federal, CAIXA Cidadão 0800 726 0207.

A operação documental do caso é organizada em oito etapas, cinco camadas,
três linhas divisórias e sete fail points. A pesquisa contém duas auditorias
e revisões rastreadas; a autoentrevista técnica tem doze rodadas.

- [A_meta_prompt.md](exercicios/3.1/A_meta_prompt.md) — meta-prompt para a pesquisa de operação.
- [B_relatorio_assistente_v1.md](exercicios/3.1/B_relatorio_assistente_v1.md) — pesquisa inicial.
- [B_relatorio_auditoria_v1.md](exercicios/3.1/B_relatorio_auditoria_v1.md) — primeira auditoria.
- [B_relatorio_assistente_v2.md](exercicios/3.1/B_relatorio_assistente_v2.md) — revisão após auditoria 1.
- [B_relatorio_auditoria_v2.md](exercicios/3.1/B_relatorio_auditoria_v2.md) — segunda auditoria.
- [B_relatorio_assistente_v3.md](exercicios/3.1/B_relatorio_assistente_v3.md) — pesquisa final.
- [C_grill_transcript.md](exercicios/3.1/C_grill_transcript.md) — autoentrevista e decisões.
- [C_blueprint_asis.md](exercicios/3.1/C_blueprint_asis.md) — matriz AS-IS com camadas, linhas e falhas.
- [D_diagrama_asis.md](exercicios/3.1/D_diagrama_asis.md) — relações e alternativas da jornada.

**Nota oficial: 100/100 na primeira submissão.** A avaliação foi executada
com os nove arquivos na raiz, na entrega do [PR #4](https://github.com/contatomaycon/transformacao-digital/pull/4).
Somente depois da confirmação no histórico oficial, os arquivos e o marcador
foram movidos, sem alterações de conteúdo, para
[exercicios/3.1](exercicios/3.1/README.md), conforme a organização solicitada.

## Exercício 4.1 — API REST de tarefas

- **Aluno** — Maycon Douglas, turma TD-2026-03.
- **Disciplina** — Transformação Digital (IDP-TD 2026).
- **Framework e servidor** — FastAPI e Uvicorn.

A API gerencia tarefas em memória. Cada tarefa tem um `id` inteiro, um
`titulo` e o indicador booleano `concluida`.

### Estrutura

- [app/main.py](app/main.py) — rotas e modelos da API.
- [app/index.html](app/index.html) — interface web que consome a API.
- [requirements.txt](requirements.txt) — dependências de execução.

### Como rodar

Na raiz do repositório, com Python 3.10 ou superior, crie e ative um ambiente
virtual e inicie o servidor.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
uvicorn app.main:app --port 8000
```

Abra `http://localhost:8000` para criar, consultar, editar e concluir tarefas pela
interface web. A documentação interativa da API está em `http://localhost:8000/docs`.

### Endpoints

| Método | Rota | Corpo da requisição | Resposta |
| --- | --- | --- | --- |
| GET | `/health` | — | `200` com `{"status":"ok"}` |
| POST | `/tarefas` | `{"titulo":"estudar APIs"}` | `201` com a tarefa criada e `concluida: false` |
| GET | `/tarefas` | — | `200` com a lista de tarefas |
| GET | `/tarefas/{id}` | — | `200` com a tarefa ou `404` |
| PUT | `/tarefas/{id}` | `{"titulo":"estudar APIs REST","concluida":true}` | `200` com a tarefa atualizada ou `404` |

### Como validar

Reinicie o servidor antes de cada avaliação para esvaziar a lista e permitir
que o primeiro POST receba o ID `1`. Com a API no ar, execute na raiz, em outro
terminal com o autograde atualizado e autenticado.

```bash
autograde validar 4.1
```

Confira o boletim, confirme o envio quando solicitado e consulte `autograde notas`
para verificar o registro da avaliação.

### Decisões de implementação

FastAPI valida os dados de entrada e gera a documentação OpenAPI a partir
dos modelos. Um dicionário indexado por ID mantém as tarefas no processo do
servidor, e um contador sequencial começa em `1` a cada inicialização. O PUT
substitui os dois campos editáveis e conserva o ID. A consulta e a atualização
de um ID inexistente retornam HTTP `404`.

[Tutorial oficial do exercício 4.1](https://github.com/alexlopespereira/idp_governodigital/blob/main/exercicios/tutorial_4.1.md)

## Exercício 4.2 — Servidor MCP de tarefas

- **Aluno** — Maycon Douglas, turma TD-2026-03.
- **Disciplina** — Transformação Digital (IDP-TD 2026).

Um agente pode criar e listar tarefas chamando as ferramentas do servidor MCP
local. O servidor conversa com o cliente MCP por stdio e chama a API REST do 4.1
em `http://localhost:8000` para executar cada operação.

### Estrutura

- [servidor_mcp.py](servidor_mcp.py) — expõe as ferramentas com FastMCP e chama a API com HTTPX.
- [cliente_teste.py](cliente_teste.py) — inicia o servidor MCP por stdio, exercita as ferramentas e imprime um único objeto JSON no stdout.
- [requirements.txt](requirements.txt) — inclui o SDK `mcp` 1.x e `httpx`, além das dependências da API.

### Ferramentas

| Assinatura | Chamada HTTP | Resultado |
| --- | --- | --- |
| `criar_tarefa(titulo: str) -> dict` | `POST /tarefas` | Objeto da tarefa criada |
| `listar_tarefas() -> list` | `GET /tarefas` | Lista de tarefas da API |

### Como rodar

Na raiz do repositório, crie o ambiente virtual se necessário. No primeiro
terminal, ative o ambiente, instale as dependências e mantenha a API rodando.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --port 8000
```

No segundo terminal, também na raiz, ative o mesmo ambiente e execute o
cliente. Ele inicia o servidor MCP automaticamente.

```bash
source .venv/bin/activate
python cliente_teste.py
```

Reinicie a API e mantenha a lista vazia antes de rodar o cliente para reproduzir
o exemplo abaixo. Cada execução cria uma tarefa nova.

```json
{
  "tools": ["criar_tarefa", "listar_tarefas"],
  "criar_resultado": {"id": 1, "titulo": "tarefa via mcp", "concluida": false},
  "listar_resultado": [
    {"id": 1, "titulo": "tarefa via mcp", "concluida": false}
  ]
}
```

### Como validar

Reinicie a API após o teste manual e mantenha-a no ar. No segundo terminal,
ative a `.venv` para que o `python` chamado pelo autograde encontre o SDK do MCP.
Use o autograde atualizado e autenticado.

```bash
source .venv/bin/activate
autograde validar 4.2
```

Confira o boletim, confirme o envio quando solicitado e consulte `autograde notas`
para verificar a nota registrada.

O YAML oficial disponível na entrega lista o comando sem `extract: mcp_test`.
Esse rótulo permite ao autograde associar o JSON às verificações de execução e
já consta na definição do comando incorporada ao CLI.
[YAML do exercício 4.2](https://github.com/alexlopespereira/idp_governodigital/blob/main/exercicios/4.2.yaml)

### Reflexão

A ferramenta `criar_tarefa(titulo)` encapsula o envio de um JSON por HTTP
`POST /tarefas` e expõe ao agente apenas o parâmetro `titulo`.

[Tutorial oficial do exercício 4.2](https://github.com/alexlopespereira/idp_governodigital/blob/main/exercicios/tutorial_4.2.md)

## Exercício 5.1 — SQL por prompt

O autograde apresenta cinco tarefas sobre as tabelas `Products` e `Customers`.
Para cada tarefa, descreva em português quais dados consultar e quais filtros
ou agregações aplicar. O avaliador gera e executa a consulta a partir do prompt.

O marcador [`.autograde-exercise`](.autograde-exercise) aponta para `5.1` neste
mesmo repositório. Para reavaliar exercícios anteriores, informe o ID explícito,
como `autograde validar 4.2`.

```bash
autograde validar 5.1
```

Confira o boletim, confirme a submissão e consulte `autograde notas` para verificar
o resultado registrado.
[Tutorial oficial do exercício 5.1](https://github.com/alexlopespereira/idp_governodigital/blob/main/exercicios/tutorial_5.1.md)

## Colaboração pelo GitHub CLI

Uma branch separa uma alteração do histórico principal até sua integração.
Depois de editar um arquivo nessa branch, é necessário registrar o commit
e fazer push antes de abrir o pull request.

```bash
gh auth status
gh repo view contatomaycon/transformacao-digital
git switch -c docs/minha-melhoria
# Edite os arquivos e confira as alterações antes de continuar.
git add README.md
git commit -m "docs: descreve a melhoria realizada"
git push -u origin docs/minha-melhoria
gh pr create --base main --title "docs: explica a melhoria no README" --body "Descreve a mudança e como ela foi conferida."
gh pr merge --squash --delete-branch
```

O PR apresenta a mudança para revisão. O merge integra seu conteúdo à `main`;
fechar um PR sem merge não inclui a alteração no histórico principal.

As orientações para novas alterações estão em [CONTRIBUINDO.md](CONTRIBUINDO.md).

## Avaliação

Após o setup e o login com a conta cadastrada na turma, execute o autograder
dentro deste repositório, sempre informando o ID do exercício:

```bash
autograde doctor
autograde validar 1.1
autograde validar 1.2
autograde validar 1.3
autograde validar 1.4
autograde notas
```

Nos exercícios 1.x, `validar` solicita uma reflexão e verifica o repositório
no GitHub. Os exercícios de artefatos coletam os arquivos no diretório em
que o comando é executado. As entregas concluídas do 2.1 e 3.1 estão
arquivadas em suas pastas; a submissão do 3.1 foi feita na raiz antes do
arquivamento. `autograde notas` consulta os resultados oficiais dos envios.

## Referência

[Tutorial do aluno — Autograder IDP-TD](https://github.com/alexlopespereira/idp_governodigital/blob/main/exercicios/tutorial_aluno.md)
