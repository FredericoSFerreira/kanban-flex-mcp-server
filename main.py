#!/usr/bin/env python3
import os

import httpx
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("KanbanFlex MCP")

# URL Base da API
API_BASE_URL = "https://api.kanbanflex.com"

token = os.getenv("KANBANFLEX_TOKEN")

@mcp.tool()
async def create_board(name: str) -> str:
    """
    Cria um novo board no KanbanFlex.
    :param name: O título/nome do novo board.
    """
    payload = {
        "template": {
            "name": name,
            "owner": "Frederico Ferreira",
            "visibility": True,
            "owner_id": "snGAHpmCBF",
            "owner_email": "frederico.dida1@gmail.com",
            "config": {
                "showLike": False,
                "showVisibility": False,
                "showAuthorCard": True,
                "showTitle": True,
                "showDescription": True,
                "showTags": True
            },
            "columns": []
        },
        "_context": {
            "Authorization": f"Bearer {token}"
        },
        "_ApplicationId": "open-sprint-retro",
        "_ClientVersion": "js5.3.0",
        "_InstallationId": "1f9ac666-618c-4035-9990-be1adc7843eb"  # ID fixo da instalação
    }

    headers = {
        "Content-Type": "text/plain",  # A API espera text/plain conforme o CURL
        "Accept": "*/*",
        "Origin": "https://kanbanflex.com",
        "Referer": "https://kanbanflex.com/"
    }

    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                f"{API_BASE_URL}/parse/functions/createBoard",
                json=payload,
                headers=headers,
                timeout=15.0
            )
            response.raise_for_status()

            result = response.json()
            board_id = result.get("result", {}).get("board",{}).get("objectId", "N/A")
            return f"Sucesso! Board '{name}' criado com ID: {board_id}"

        except httpx.HTTPStatusError as e:
            return f"Erro ao criar board na API: {e.response.text}"
        except Exception as e:
            return f"Erro inesperado: {str(e)}"

@mcp.tool()
async def search_boards(search: str = None) -> str:
    """
    Busca quadros no KanbanFlex usando autenticação.
    :param search: Opcional - termo para filtrar quadros pelo nome.
    """

    if not token:
        return "Erro: Token de autenticação não configurado (KANBANFLEX_TOKEN)."

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    params = {}
    if search:
        params["search"] = search

    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(
                f"{API_BASE_URL}/boards",
                headers=headers,
                params=params,
                timeout=10.0
            )
            response.raise_for_status()

            data = response.json()
            return f"Dados encontrados: {data}"

        except httpx.HTTPStatusError as e:
            return f"Erro na API ({e.response.status_code}): {e.response.text}"
        except Exception as e:
            return f"Falha na conexão: {str(e)}"

@mcp.tool()
async def remove_board(board_id: str) -> str:
    """
    Remove (deleta) permanentemente um board do KanbanFlex pelo ID.
    ATENÇÃO: Esta ação é irreversível.
    :param board_id: O ID único do board (ex: 'x2iFVqlOJb').
    """
    if not token:
        return "Erro: Token não configurado."

    # Payload exato conforme o CURL
    payload = {
        "boardId": board_id,
        "_context": {
            "Authorization": f"Bearer {token}"
        },
        "_ApplicationId": "open-sprint-retro",
        "_ClientVersion": "js5.3.0",
        "_InstallationId": "1f9ac666-618c-4035-9990-be1adc7843eb"
    }

    headers = {
        "Content-Type": "text/plain",  # A API exige text/plain mesmo sendo JSON
        "Accept": "*/*",
        "Origin": "https://kanbanflex.com",
        "Referer": "https://kanbanflex.com/"
    }

    async with httpx.AsyncClient() as client:
        try:
            # Enviamos json=payload, mas o header força text/plain para o Parse Server aceitar
            response = await client.post(
                f"{API_BASE_URL}/parse/functions/removeBoard",
                json=payload,
                headers=headers,
                timeout=15.0
            )
            response.raise_for_status()

            # O Parse geralmente retorna um JSON com "result": {} ou true
            return f"Board {board_id} removido com sucesso. Resposta da API: {response.text}"

        except httpx.HTTPStatusError as e:
            return f"Falha ao remover board: {e.response.text}"
        except Exception as e:
            return f"Erro inesperado: {str(e)}"

@mcp.resource("info://about-kanbanflex")
def get_kanbanflex_info() -> str:
    """
    Retorna a descrição oficial, funcionalidades e visão técnica do KanbanFlex.
    Útil para contextualizar o assistente sobre as capacidades da plataforma.
    """
    return """
    DESCRIÇÃO GERAL:
    O KanbanFlex é uma ferramenta web para gestão de tarefas e projetos baseada no método visual Kanban (colunas e cartões).

    FUNCIONALIDADES PRINCIPAIS:
    - Quadros personalizáveis (A fazer, Fazendo, Feito).
    - Colaboração em equipe em tempo real.
    - Recursos de votação, priorização e gestão de retrospectivas.
    - Análises de progresso dos quadros.
    - Integração com IA para produtividade.

    MODELO DE NEGÓCIO:
    - Planos transparentes com opção gratuita (quadros e membros ilimitados).

    DETALHES TÉCNICOS:
    - Frontend: Vue.js.
    - Backend: Node.js.
    - Estilo: Inspirado no Trello, porém focado em ser leve e personalizável.
    - Ideal para: Times pequenos, projetos pessoais e fluxos ágeis.
    """


@mcp.prompt("listar-tabela")
def list_boards_table_prompt() -> str:
    """
    Comando para listar boards formatados obrigatoriamente como tabela.
    """
    return """
    Por favor, execute a tool 'search_boards' para buscar todos os projetos.

    DIRETRIZES DE VISUALIZAÇÃO (OBRIGATÓRIO):
    Ao receber o JSON de resposta, ignore qualquer outro formato e gere uma TABELA MARKDOWN.

    A tabela deve ter exatamente estas colunas:
    | ID do Board | Nome |

    Não faça resumos antes. Mostre a tabela direto.
    """

if __name__ == "__main__":
    mcp.run()