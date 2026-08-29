# AI Text Summarizer ⚡ (100% Free AI • Multilingual)

> A fast, production-ready, open-source web application designed to transform long text and `.txt` documents into concise, structured summaries with AI-driven key takeaways, keyword extraction, and comparative text metrics. **Supports English, Uzbek, and Russian with 100% Free AI — No paid API keys or billing required!**

![UI Preview Badge](https://img.shields.io/badge/UI-Futuristic%20Neon%20Pink-ff2a85?style=for-the-badge)
![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-009688?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Languages](https://img.shields.io/badge/Languages-EN%20%7C%20UZ%20%7C%20RU-brightgreen?style=for-the-badge)
![Hugging Face](https://img.shields.io/badge/AI-Hugging%20Face%20Free%20Inference-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)
![Vanilla JS](https://img.shields.io/badge/Frontend-HTML5%20%7C%20CSS3%20%7C%20Vanilla%20JS-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)

---

## ✨ Features

- **Multilingual Support (3 Languages)**: Full native support for **English**, **Uzbek (O‘zbekcha)**, and **Russian (Русский)** with automatic language detection.
- **Dynamic UI Localization**: One-click language switcher (`EN` / `O‘Z` / `RU`) with instant UI translation and `localStorage` persistence.
- **100% Free AI Inference**: Uses free Hugging Face Serverless Inference with intelligent deterministic local NLP fallback. Zero credit card or paid billing required.
- **Multi-Depth Summarization**: Choose between `Short` (~50 words), `Medium` (~150 words), and `Detailed` (~300 words).
- **Structured AI Insights**: Automatically extracts bulleted key takeaways and keyword tags in the input language.
- **Comparative Text Analytics**: Real-time word count, character count, estimated reading time, and percentage reduction ($\%$).
- **Browser-Side `.txt` Upload**: Drag-and-drop or select any plain text file with instantaneous client-side reading.
- **One-Click Clipboard Copy**: Effortlessly copy generated summaries with visual confirmation.
- **Futuristic AI Aesthetic**: Dark charcoal surfaces with strategic neon pink accents, refined glow highlights, and a clean Light mode toggle.
- **Zero-Build Vanilla Frontend**: Modern ES6 modules without heavy npm dependencies or complex build pipelines.

---

## 📁 Project Architecture

```
ai-text-summarizer/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py               # FastAPI entry point, CORS, error handling & static mount
│   │   ├── config.py             # Pydantic Settings (Hugging Face / .env loader)
│   │   ├── schemas/              # Pydantic V2 Request and Response models (with language support)
│   │   ├── core/                 # Text analytics & zero-dependency language detector
│   │   └── services/             # Multilingual AI service & pipeline orchestrator
│   └── tests/
│       ├── test_text_utils.py    # Text analytics and language detection unit tests
│       └── test_api.py           # 3-Language pipeline validation test suite
│
├── frontend/
│   ├── index.html                # Semantic HTML5 layout with language switcher
│   ├── css/
│   │   ├── variables.css         # Theme tokens & neon pink design system
│   │   ├── style.css             # Responsive layout & typography
│   │   └── components.css        # Cards, buttons, dropzone, chips & toasts
│   ├── js/
│   │   ├── app.js                # Event orchestrator & shortcuts (Ctrl+Enter)
│   │   ├── api.js                # Fetch client with timeouts and error handling
│   │   ├── i18n.js               # Localization module (EN, UZ, RU translations)
│   │   ├── theme.js              # Dark/Light mode manager with localStorage sync
│   │   ├── ui.js                 # DOM rendering & loading states
│   │   └── utils.js              # Text counting & duration formatters
│   └── assets/
│       └── favicon.svg           # Futuristic vector brand icon
│
├── .env.example                  # Environment configuration template
├── Procfile                      # Cloud hosting start command (Render, Railway, Heroku)
├── Dockerfile                    # Container configuration
├── requirements.txt              # Production dependencies
└── README.md
```

---

## 🚀 Quick Start (Local Development)

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/ai-text-summarizer.git
cd ai-text-summarizer
```

### 2. Configure Environment Variables (Optional)
The application works immediately out-of-the-box with zero configuration! If you have a free Hugging Face account token, you can add it to `.env` for higher rate limits:
```bash
cp .env.example .env
```
```env
# Optional free Hugging Face user token (https://huggingface.co/settings/tokens)
HUGGINGFACE_API_KEY=
HUGGINGFACE_MODEL=facebook/bart-large-cnn
MAX_TEXT_LENGTH=50000
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Start the Application
```bash
py -m uvicorn backend.app.main:app --reload --port 8000
```

Open your browser at **`http://localhost:8000`** to access the complete application!

---

## 🌐 Production Deployment

### Option A: Cloud Web Service (Render / Railway / Heroku)
The repository includes a ready-to-use `Procfile`.
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `uvicorn backend.app.main:app --host 0.0.0.0 --port $PORT --workers 2`

### Option B: Docker Container
```bash
# Build image
docker build -t ai-text-summarizer .

# Run container in background
docker run -d -p 8000:8000 --name ai-summarizer ai-text-summarizer
```

### Option C: Linux Background Daemon (PM2 / Systemd / nohup)
```bash
# Background daemon with nohup
nohup uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --workers 2 > app.log 2>&1 &

# Or with PM2
pm2 start "uvicorn backend.app.main:app --host 0.0.0.0 --port 8000 --workers 2" --name ai-summarizer
```

---

## 🧪 Running Tests

Execute the backend test suite across all 3 languages:
```bash
py -m unittest discover -s backend/tests
```

---

## 📄 License
MIT License. Free for open-source portfolio and educational use.
