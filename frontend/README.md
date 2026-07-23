# One Piece Album — East Blue Edition 🏴‍☠️

Este projeto é um **Álbum de Figurinhas Interativo** digital e tridimensional desenvolvido em HTML, CSS e JavaScript Vanilla. Ele é um tributo aos personagens que marcam o início da jornada de Monkey D. Luffy: a saga do **East Blue**, do primeiro encontro com Shanks até a partida rumo à Grand Line.

---

## 🎯 Objetivo do Projeto

O objetivo é proporcionar uma experiência imersiva e lúdica de colecionar figurinhas no navegador, unindo uma interface moderna e responsiva de virada de páginas física à integração de dados dinâmicos com uma API backend. O álbum está organizado em quatro categorias: a Tripulação do Chapéu de Palha, seus Aliados e Mentores, os Vilões do East Blue, e a Marinha & Lendas do mundo de One Piece.

---

## 🛠️ Funcionalidades dos Arquivos Envolvidos

O frontend é composto por três arquivos principais estruturados de forma limpa e modular:

### 1. 📄 [index.html](./index.html)
* **Função:** Fornece a estrutura de marcação semântica das páginas do álbum.
* **Detalhes:**
  * Define o invólucro do livro (`#book`) e cada uma de suas páginas (`.page`), incluindo a capa, contracapa e as 4 páginas de personagens.
  * Estrutura a grade de slots (`.sticker-slot`) onde as figurinhas serão inseridas.
  * Importa as fontes (*Inter*, *Outfit* e *Pirata One* do Google Fonts) e gerencia a importação de scripts da biblioteca de animação e de lógica do app.

### 2. 🎨 [style.css](./style.css)
* **Função:** Implementa a identidade visual em estilo "Pirata / Dark-Mode", com paleta vermelho e dourado inspirada em One Piece.
* **Detalhes:**
  * Utiliza variáveis customizadas de cores (`:root`), incluindo variantes RGB para uso em transparências, garantindo que capa, contracapa, botões e slots respondam de forma consistente à troca de tema.
  * Aplica um brilho dourado (efeito "tesouro") na esfera central da capa e animações suaves nos cartões flutuantes.
  * Adiciona sombreamentos dinâmicos que simulam a dobra das páginas internas na lombada (`::after`).
  * Estiliza as figurinhas coladas com animação suave de surgimento (`@keyframes sticker-aparecer`) e sobreposição de gradientes para os nomes.
  * Inclui um tema claro alternativo (`body.light-theme`) em tons de ciano/turquesa, evocando o oceano da Grand Line.

### 3. ⚡ [app.js](./app.js)
* **Função:** Controla o comportamento interativo, navegação e integração com API.
* **Detalhes:**
  * **Interatividade 3D:** Inicializa e customiza a biblioteca `St.PageFlip` para virar as páginas do álbum, fornecendo controle por cliques nas setas, atalhos do teclado (setas direcionais) e gestos intuitivos de arrastar (mouse e touch).
  * **Efeitos Sonoros:** Utiliza a **Web Audio API** nativa do navegador para sintetizar ruídos de fricção em tempo real e simular de forma fiel o som de papel sendo folheado.
  * **Integração Backend:** Consome dados dinamicamente da API local (`http://localhost:8000/figurinhas`) para baixar as fotos correspondentes aos IDs de cada slot e "colar" automaticamente as figurinhas no álbum de forma assíncrona.

---

## 📖 Personagens do Álbum (East Blue)

| Categoria | Figurinhas |
|---|---|
| 🏴‍☠️ Tripulação | #01 Luffy · #02 Zoro · #03 Nami · #04 Usopp · #05 Sanji |
| 🤝 Aliados & Mentores | #06 Shanks · #07 Coby · #08 Zeff · #09 Genzo · #10 Nojiko |
| ⚔️ Vilões do East Blue | #11 Alvida · #12 Cap. Morgan · #13 Buggy · #14 Cap. Kuro · #15 Don Krieg |
| ⚓ Marinha & Lendas | #16 Arlong · #17 Smoker · #18 Mihawk · #19 Gaimon · #20 Gol D. Roger |

---

## 🚀 Como Executar o Frontend

1. **Abrir Localmente:**
   Basta abrir o arquivo `index.html` em qualquer navegador web moderno de sua preferência.

2. **Integração com o Backend (API):**
   Para carregar as imagens das figurinhas nos slots vazios:
   * Certifique-se de que o servidor da API esteja rodando no endereço `http://localhost:8000`.
   * Se o backend estiver rodando, o script do JavaScript irá detectar a conexão e preencherá automaticamente as fotos no álbum.
