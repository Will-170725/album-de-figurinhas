# One Piece Album — Edição East Blue 🏴‍☠️

**[🇺🇸 Read in English](./README.md)**

Um álbum de figurinhas digital, interativo e tridimensional, feito com HTML/CSS/JS puro no frontend e FastAPI no backend. Um tributo aos personagens que marcam o início da jornada de Monkey D. Luffy: a **Saga East Blue**, do primeiro encontro com Shanks até a partida rumo à Grand Line.

Feito como parte de um desafio de imersão da Alura.

---

## 📁 Estrutura do Projeto

```
one-piece-album/
├── frontend/
│   ├── index.html
│   ├── style.css
│   ├── app.js
│   └── one-piece-logo.png
└── backend/
    ├── main.py
    ├── requirements.txt
    └── figurinhas/
        ├── 01-luffy.png
        ├── 02-zoro.png
        └── ... (20 imagens de personagens)
```

---

## 🎯 Sobre o Projeto

O álbum está organizado em quatro categorias, que correspondem às quatro páginas de conteúdo do livro:

| Categoria | Personagens |
|---|---|
| 🏴‍☠️ Tripulação | #01 Luffy · #02 Zoro · #03 Nami · #04 Usopp · #05 Sanji |
| 🤝 Aliados & Mentores | #06 Shanks · #07 Coby · #08 Zeff · #09 Genzo · #10 Nojiko |
| ⚔️ Vilões do East Blue | #11 Alvida · #12 Cap. Morgan · #13 Buggy · #14 Cap. Kuro · #15 Don Krieg |
| ⚓ Marinha & Lendas | #16 Arlong · #17 Smoker · #18 Mihawk · #19 Gaimon · #20 Gol D. Roger |

---

## 🖥️ Frontend

Construído com HTML, CSS e JavaScript puro.

- A biblioteca **`St.PageFlip`** cuida da animação 3D realista de virar páginas (botões de seta, setas do teclado, arrastar com mouse/toque).
- A **Web Audio API** sintetiza em tempo real o som de folhear papel — sem precisar de nenhum arquivo de áudio.
- Um **botão de troca de tema** (claro/escuro) muda o álbum inteiro (capa, contracapa, fundo) entre uma paleta vermelho e dourado (piratas) e uma paleta ciano (oceano), ambas usando exatamente o mesmo degradê do fundo da página.
- O `app.js` busca os dados das figurinhas no backend (`GET /figurinhas`) e insere dinamicamente a imagem de cada personagem no seu respectivo slot.

### Como rodar o frontend

Basta abrir o arquivo `frontend/index.html` em qualquer navegador moderno. Para as figurinhas aparecerem, o backend precisa estar rodando (veja abaixo).

---

## ⚙️ Backend

Construído com **FastAPI**.

### Endpoints

| Método | Caminho | Descrição |
|---|---|---|
| `GET` | `/figurinhas` | Retorna a lista completa de figurinhas (id, nome, categoria, URL da imagem) |
| `GET` | `/figurinhas/{id}/imagem` | Retorna o arquivo de imagem da figurinha pelo id (404 se não existir) |

O CORS está liberado para qualquer origem, então o frontend pode ser aberto de qualquer endereço/porta local.

### Como rodar o backend

```bash
cd backend

# Criar e ativar um ambiente virtual
python -m venv venv

# Windows
venv\Scripts\Activate.ps1
# macOS/Linux
source venv/bin/activate

# Instalar as dependências
pip install -r requirements.txt

# Rodar o servidor
uvicorn main:app --reload
```

A API vai estar disponível em `http://localhost:8000`. Documentação interativa em `http://localhost:8000/docs`.

---

## 🙏 Créditos

- Personagens e história © Eiichiro Oda / Shueisha / Toei Animation. Este é um projeto de fã sem fins comerciais, feito para fins educacionais (imersão Alura).
- Biblioteca de animação de virar páginas: [St.PageFlip](https://github.com/Nodlik/StPageFlip)
