# Importa a classe FastAPI e HTTPException (para erros como o 404)
from fastapi import FastAPI, HTTPException
# Importa FileResponse, usada para devolver um arquivo (a imagem) como resposta
from fastapi.responses import FileResponse
# Importa o middleware de CORS, que libera o acesso do frontend à API
from fastapi.middleware.cors import CORSMiddleware
# Importa os, usado para montar caminhos de pasta/arquivo
import os
# Importa glob, usado para procurar arquivos por um padrão de nome
import glob

# Cria a instância da aplicação FastAPI
# É essa variável "app" que o uvicorn procura para rodar o servidor
app = FastAPI()

# Configura o CORS (Cross-Origin Resource Sharing)
# Isso libera o frontend (que roda em outro endereço/porta) para acessar essa API
# allow_origins=["*"] significa "aceitar requisições de qualquer origem"
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Descobre o caminho absoluto da pasta onde este arquivo (main.py) está localizado
# Isso garante que o servidor encontre a pasta de imagens não importa de onde for executado
PASTA_BASE = os.path.dirname(os.path.abspath(__file__))

# Monta o caminho absoluto da pasta "figurinhas", onde ficam os arquivos de imagem
PASTA_IMAGENS = os.path.join(PASTA_BASE, "figurinhas")


# Lista de figurinhas do álbum (East Blue)
# Cada figurinha tem id, nome, categoria e imagem_url apontando para o endpoint de imagem
figurinhas = [
    # Página 1 — Tripulação
    {"id": 1, "nome": "Monkey D. Luffy", "categoria": "Tripulação", "imagem_url": "/figurinhas/1/imagem"},
    {"id": 2, "nome": "Roronoa Zoro", "categoria": "Tripulação", "imagem_url": "/figurinhas/2/imagem"},
    {"id": 3, "nome": "Nami", "categoria": "Tripulação", "imagem_url": "/figurinhas/3/imagem"},
    {"id": 4, "nome": "Usopp", "categoria": "Tripulação", "imagem_url": "/figurinhas/4/imagem"},
    {"id": 5, "nome": "Sanji", "categoria": "Tripulação", "imagem_url": "/figurinhas/5/imagem"},

    # Página 2 — Aliados & Mentores
    {"id": 6, "nome": "Shanks", "categoria": "Aliados & Mentores", "imagem_url": "/figurinhas/6/imagem"},
    {"id": 7, "nome": "Coby", "categoria": "Aliados & Mentores", "imagem_url": "/figurinhas/7/imagem"},
    {"id": 8, "nome": "Zeff", "categoria": "Aliados & Mentores", "imagem_url": "/figurinhas/8/imagem"},
    {"id": 9, "nome": "Genzo", "categoria": "Aliados & Mentores", "imagem_url": "/figurinhas/9/imagem"},
    {"id": 10, "nome": "Nojiko", "categoria": "Aliados & Mentores", "imagem_url": "/figurinhas/10/imagem"},

    # Página 3 — Vilões do East Blue
    {"id": 11, "nome": "Alvida", "categoria": "Vilões do East Blue", "imagem_url": "/figurinhas/11/imagem"},
    {"id": 12, "nome": "Capitão Morgan", "categoria": "Vilões do East Blue", "imagem_url": "/figurinhas/12/imagem"},
    {"id": 13, "nome": "Buggy", "categoria": "Vilões do East Blue", "imagem_url": "/figurinhas/13/imagem"},
    {"id": 14, "nome": "Capitão Kuro", "categoria": "Vilões do East Blue", "imagem_url": "/figurinhas/14/imagem"},
    {"id": 15, "nome": "Don Krieg", "categoria": "Vilões do East Blue", "imagem_url": "/figurinhas/15/imagem"},

    # Página 4 — Marinha & Lendas
    {"id": 16, "nome": "Arlong", "categoria": "Marinha & Lendas", "imagem_url": "/figurinhas/16/imagem"},
    {"id": 17, "nome": "Smoker", "categoria": "Marinha & Lendas", "imagem_url": "/figurinhas/17/imagem"},
    {"id": 18, "nome": "Dracule Mihawk", "categoria": "Marinha & Lendas", "imagem_url": "/figurinhas/18/imagem"},
    {"id": 19, "nome": "Gaimon", "categoria": "Marinha & Lendas", "imagem_url": "/figurinhas/19/imagem"},
    {"id": 20, "nome": "Gol D. Roger", "categoria": "Marinha & Lendas", "imagem_url": "/figurinhas/20/imagem"},
]


# Quantidade total de espaços no álbum (constante, não muda)
TOTAL_ALBUM = 20


# Define uma rota GET que devolve a lista completa de figurinhas
# Acessada em http://localhost:8000/figurinhas
@app.get("/figurinhas")
def listar_figurinhas():
    # Retorna a lista inteira; o FastAPI converte automaticamente para JSON
    return figurinhas


# Define uma rota GET que devolve estatísticas do álbum, calculadas a partir da lista
# Acessada em http://localhost:8000/figurinhas/total
@app.get("/figurinhas/total")
def estatisticas_album():
    # "coladas" é a quantidade de figurinhas que já estão cadastradas na lista
    coladas = len(figurinhas)

    # "faltam" é o que sobra do total do álbum menos as que já foram cadastradas
    faltam = TOTAL_ALBUM - coladas

    # Como coladas e faltam vêm de cálculos em cima da lista (não são valores fixos),
    # se alguém adicionar ou remover uma figurinha da lista, esses números se atualizam sozinhos
    return {
        "total_album": TOTAL_ALBUM,
        "coladas": coladas,
        "faltam": faltam,
    }


# Define uma rota GET que devolve a IMAGEM de uma figurinha específica
# Acessada em http://localhost:8000/figurinhas/1/imagem, /figurinhas/2/imagem, etc.
@app.get("/figurinhas/{id}/imagem")
def imagem_figurinha(id: int):
    # Monta o padrão de busca: dois dígitos do id (ex: "01") seguidos de
    # qualquer caractere que NÃO seja número (o "[!0-9]"), e depois qualquer coisa.
    # Isso garante que o id 1 encontre "01-luffy.png" mas não confunda com "10-...".
    padrao_busca = os.path.join(PASTA_IMAGENS, f"{id:02d}[!0-9]*")

    # glob.glob devolve uma lista com todos os arquivos que combinam com o padrão
    arquivos_encontrados = glob.glob(padrao_busca)

    # Se a lista estiver vazia, nenhum arquivo de imagem foi encontrado para esse id
    if not arquivos_encontrados:
        raise HTTPException(
            status_code=404,
            detail=f"Imagem da figurinha com id {id} não encontrada."
        )

    # Pega o primeiro arquivo encontrado e devolve como resposta (a imagem em si)
    return FileResponse(arquivos_encontrados[0])
