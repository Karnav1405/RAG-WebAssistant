

# ☕ ChaiDocs AI — Intelligent Documentation Assistant

\<p align="center">
&#x20; \<strong>Ask questions. Understand documentation. Learn faster.\</strong>
\</p>

\<p align="center">   An AI-powered RAG chatbot that helps users explore and understand ChaiCode documentation through natural language conversations. \</p>

\<p align="center">   \<a href="[https://github.com/Karnav1405/RAG-WebAssistant/stargazers](https://github.com/Karnav1405/RAG-WebAssistant/stargazers)">     \<img src="[https://img.shields.io/github/stars/Karnav1405/RAG-WebAssistant?style=social](https://img.shields.io/github/stars/Karnav1405/RAG-WebAssistant?style=social)" alt="GitHub stars">   \</a>   \<a href="[https://github.com/Karnav1405/RAG-WebAssistant/network/members](https://github.com/Karnav1405/RAG-WebAssistant/network/members)">     \<img src="[https://img.shields.io/github/forks/Karnav1405/RAG-WebAssistant?style=social](https://img.shields.io/github/forks/Karnav1405/RAG-WebAssistant?style=social)" alt="GitHub forks">   \</a>   \<img src="[https://img.shields.io/badge/Python-3.10%2B-blue](https://img.shields.io/badge/Python-3.10%2B-blue)" alt="Python">   \<img src="[https://img.shields.io/badge/AI-RAG-orange](https://img.shields.io/badge/AI-RAG-orange)" alt="RAG">   \<img src="[https://img.shields.io/badge/Status-Working-success](https://img.shields.io/badge/Status-Working-success)" alt="Project status"> \</p>

---

## 📸 Project Preview

\<p align="center">
&#x20; \<img src="Screenshort/Screenshot 2026-12-28 234436.png" width="850" alt="ChaiDocs AI Chrome Extension showing a Docker question and answer">
\</p>

\<p align="center">
&#x20; \<em>Chat with ChaiDocs directly from the documentation website.\</em>
\</p>

---

## ✨ Features

- **Retrieval-Augmented Generation (RAG):** Retrieves relevant documentation before generating answers.
- **Semantic Search:** Finds relevant information using vector embeddings.
- **AI-Powered Answers:** Uses OpenAI GPT-4.1 to generate contextual responses.
- **Chrome Extension:** Access the chatbot directly from ChaiDocs.
- **FastAPI Backend:** Exposes the chatbot through a REST API.
- **Conversation History:** Supports follow-up questions.
- **Vector Database:** Uses Qdrant to store and retrieve document embeddings.
- **Streamlit Prototype:** Includes a standalone chatbot interface.

## 🧠 How It Works

1. Extract documentation pages from the ChaiDocs sitemap.
2. Split extracted content into smaller chunks.
3. Generate embeddings using OpenAI.
4. Store embeddings in Qdrant.
5. Convert user questions into embeddings.
6. Retrieve the most relevant documentation chunks.
7. Pass the retrieved context to GPT-4.1.
8. Return an answer through the API and Chrome extension.

## 🏗️ Architecture

```text
                 INDEXING PIPELINE

             ChaiDocs Website
                    |
                    v
               Sitemap Loader
                    |
                    v
             Document Processing
                    |
                    v
               Text Chunking
                    |
                    v
             OpenAI Embeddings
                    |
                    v
                  Qdrant
                    ^
                    |
                    |
                 QUERY PIPELINE

                User Question
                    |
                    v
              Chrome Extension
                    |
                    v
                  FastAPI
                    |
                    v
              Similarity Search
                    |
                    v
             Retrieved Context
                    |
                    v
                OpenAI GPT-4.1
                    |
                    v
                AI Response
                    |
                    v
              Chrome Extension
```

## 🛠️ Tech Stack

| Technology             | Purpose                           |
| ---------------------- | --------------------------------- |
| Python                 | Core development                  |
| LangChain              | Document processing and retrieval |
| OpenAI                 | Embeddings and LLM                |
| GPT-4.1                | Answer generation                 |
| text-embedding-3-large | Vector embeddings                 |
| Qdrant                 | Vector database                   |
| FastAPI                | Backend API                       |
| Streamlit              | Chatbot prototype                 |
| JavaScript             | Chrome extension                  |
| HTML & CSS             | Extension interface               |
| Docker                 | Running Qdrant                    |

## 📂 Project Structure

```text
Web_ChatBot-RAG/
│
├── assets/
│   └── chaidocs_robot.png
│
├── Screenshort/
│   └── Screenshot 2026-12-28 234436.png
│
├── chrome-extension/
│   ├── manifest.json
│   ├── content.js
│   ├── style.css
│   └── robot.png
│
├── app.py
├── api.py
├── chat.py
├── indexing.py
├── docker-compose.yml
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Karnav1405/RAG-WebAssistant.git
cd RAG-WebAssistant
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key
```

Never commit your actual `.env` file or API key.

### 5. Start Qdrant

Make sure Docker Desktop is running.

```bash
docker compose up -d
```

### 6. Index the documentation

```bash
python indexing.py
```

This extracts, processes, embeds, and stores documentation in Qdrant.

### 7. Start the FastAPI backend

```bash
uvicorn api:app --reload --host 127.0.0.1 --port 8000
```

API documentation:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### 8. Load the Chrome Extension

1. Open `chrome://extensions/`.
2. Enable Developer Mode.
3. Click **Load unpacked**.
4. Select the `chrome-extension` folder.
5. Open the ChaiDocs website and refresh the page.

The chatbot will appear as a floating robot assistant.

## 🔗 Important Links

- [ChaiCode — Official Website](https://chaicode.com/)
- [ChaiDocs — Official Documentation](https://docs.chaicode.com/)

## 🎯 Project Objective

This project explores how Retrieval-Augmented Generation (RAG), vector databases, embeddings, and large language models can make technical documentation easier to search and understand.

It was built as a hands-on learning project focused on developing an AI-powered documentation assistant.

## ⚠️ Disclaimer

ChaiDocs AI is an independent educational project. It is not affiliated with, endorsed by, or an official product of ChaiCode.

The original documentation belongs to ChaiCode. This project uses the publicly accessible documentation as its knowledge source.

## 👨‍💻 Author

**Kumar Arnav**

If you find this project interesting, consider giving the repository a ⭐!

---

\<p align="center">   Built with ☕ and ❤️ \</p>

