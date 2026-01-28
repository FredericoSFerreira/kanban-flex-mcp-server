# KanbanFlex MCP

Este projeto é um servidor FastMCP que fornece ferramentas para interagir com a API do KanbanFlex, permitindo criar, buscar e remover quadros (boards) de forma programática.

## Funcionalidades

- Criar Board: Cria um novo quadro no KanbanFlex com configurações padrão.
- Buscar Boards: Lista quadros existentes, com opção de filtro por nome.
- Remover Board: Deleta permanentemente um quadro pelo ID.
- Informações sobre KanbanFlex: Recurso com descrição da plataforma.
- Prompts para Setup: Templates para iniciar novos projetos.

## Requisitos

- Python 3.8+
- Dependências listadas em `requirements.txt`

## Instalação

1. Clone o repositório:

   ```bash
   git clone <url-do-repositorio>
   cd kanban-flex-mcp-server
   ```

2. (Opcional) Crie um ambiente virtual e ative-o:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Instale as dependências:

   ```bash
   pip install -r requirements.txt
   ```

## Configuração

O projeto espera um token do KanbanFlex disponível na variável de ambiente `KANBANFLEX_TOKEN`.

No Linux/macOS:

```bash
export KANBANFLEX_TOKEN="seu-token-aqui"
```

No Windows (PowerShell):

```powershell
$env:KANBANFLEX_TOKEN = "seu-token-aqui"
```

Você também pode criar um arquivo `.env` com a linha abaixo (se estiver usando `python-dotenv`):

```
KANBANFLEX_TOKEN=seu-token-aqui
```

> Observação: não versione arquivos com segredos (como `.env`) — este repositório já ignora `.env` via `.gitignore`.

## Exemplo de arquivo `.gemini/settings.json`

A seguir um exemplo do arquivo de configuração usado por ferramentas locais para iniciar o servidor MCP. NÃO inclua o token real no repositório — troque por um placeholder ou leia a variável de ambiente.

```json
{
  "mcpServers": {
    "kanbanflex": {
      "command": "python3",
      "args": [
        "caminho-no-computador/kanban-flex-mcp-server/main.py"
      ],
      "env": {
        "KANBANFLEX_TOKEN": "<seu-token-aqui>"
      }
    }
  }
}
```

Se você precisar iniciar localmente com um token temporário, prefira definir a variável de ambiente em tempo de execução (não salvar no arquivo). Exemplos:

```bash
# export temporário no shell
export KANBANFLEX_TOKEN="seu-token-aqui" && python main.py

# ou com .env (não versionar)
# crie um .env com: KANBANFLEX_TOKEN=seu-token-aqui
```

## Uso

Execute o servidor:

```bash
python main.py
```

Isso iniciará o servidor FastMCP para integração com assistentes compatíveis. Verifique os logs no terminal para ver a URL e porta (padrão: 127.0.0.1:PORT).

## Exemplos de chamadas

- Criar board: endpoint que cria um board com configurações padrão (consulte o código em `main.py` para os detalhes do payload).
- Listar boards: lista todos os boards ou filtra por nome.
- Remover board: deleta por ID.

> Consulte `main.py` para a interface exata dos endpoints expostos pelo MCP.

## Desenvolvimento

- Recomenda-se usar um ambiente virtual (`.venv`).
- Ative o ambiente e instale as dependências com `pip install -r requirements.txt`.
- Para rodar localmente, defina `KANBANFLEX_TOKEN` e execute `python main.py`.

## Testes

Este projeto não inclui testes automatizados por enquanto. Contribuições com testes são bem-vindas.

## Contribuição

Sinta-se à vontade para abrir issues ou pull requests. Para mudanças maiores, abra uma issue antes de implementar.

## Licença

Adicione a licença apropriada se desejar tornar este projeto público.
