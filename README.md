# One Piece Album — East Blue Edition 🏴‍☠️

**[🇧🇷 Ler em português](./README.pt-br.md)**

An interactive, 3D digital sticker album built with vanilla HTML/CSS/JS on the frontend and FastAPI on the backend. A tribute to the characters who mark the beginning of Monkey D. Luffy's journey: the **East Blue Saga**, from the first meeting with Shanks to the departure toward the Grand Line.

Built as part of an Alura immersion challenge.

---

## 📁 Project Structure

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
        └── ... (20 character images)
```

---

## 🎯 About

The album is organized into four categories, matching the four content pages of the flip-book:

| Category | Characters |
|---|---|
| 🏴‍☠️ Crew | #01 Luffy · #02 Zoro · #03 Nami · #04 Usopp · #05 Sanji |
| 🤝 Allies & Mentors | #06 Shanks · #07 Coby · #08 Zeff · #09 Genzo · #10 Nojiko |
| ⚔️ East Blue Villains | #11 Alvida · #12 Capt. Morgan · #13 Buggy · #14 Capt. Kuro · #15 Don Krieg |
| ⚓ Navy & Legends | #16 Arlong · #17 Smoker · #18 Mihawk · #19 Gaimon · #20 Gol D. Roger |

---

## 🖥️ Frontend

Built with vanilla HTML, CSS and JavaScript.

- **`St.PageFlip`** powers the realistic 3D page-turning animation (arrow buttons, keyboard arrows, mouse/touch drag).
- The **Web Audio API** synthesizes a paper-flip sound effect in real time — no audio file needed.
- A **dark/light theme toggle** switches the whole album (cover, back cover, background) between a red-and-gold pirate palette and a cyan ocean palette, both sharing the exact same gradient as the page background.
- `app.js` fetches the sticker data from the backend (`GET /figurinhas`) and dynamically inserts each character's image into its slot.

### Running the frontend

Just open `frontend/index.html` in any modern browser. For the stickers to appear, the backend must be running (see below).

---

## ⚙️ Backend

Built with **FastAPI**.

### Endpoints

| Method | Path | Description |
|---|---|---|
| `GET` | `/figurinhas` | Returns the full list of stickers (id, name, category, image URL) |
| `GET` | `/figurinhas/{id}/imagem` | Returns the image file for a given sticker id (404 if not found) |

CORS is enabled for all origins, so the frontend can be opened from any local address/port.

### Running the backend

```bash
cd backend

# Create and activate a virtual environment
python -m venv venv

# Windows
venv\Scripts\Activate.ps1
# macOS/Linux
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`. Interactive docs at `http://localhost:8000/docs`.

---

## 🙏 Credits

- Characters and story © Eiichiro Oda / Shueisha / Toei Animation. This is a non-commercial fan project made for educational purposes (Alura immersion).
- Page-flip animation library: [St.PageFlip](https://github.com/Nodlik/StPageFlip)
