# Resume_Reader_Chatbot

# Resume Reader Chatbot (LLM-Powered Document Assistant)

An interactive, lightweight web application built with **FastAPI** and **Groq API (Llama 3)** that allows users to upload a PDF resume and chat with it in real-time. The application parses the document text dynamically and utilizes contextual prompt engineering to deliver precise, document-based answers.

---

## 🚀 Features

* **PDF Document Parsing:** Extracts raw text from uploaded PDF resumes seamlessly using `pypdf`.
* **Context-Aware Chat:** Injects resume content directly into the LLM system prompt to ensure accurate, restricted Q&A based solely on the provided document.
* **Conversational Memory:** Maintains multi-turn chat history for a smooth, natural conversational experience.
* **FastAPI Backend:** High-performance async backend with CORS support enabled.
* **Clean Web Interface:** Simple HTML/CSS frontend for document upload and instant chatting.

---

## 🛠️ Tech Stack

* **Backend:** Python, FastAPI, Uvicorn
* **AI / LLM:** Groq API (`llama-3.3-70b-versatile`)
* **Document Processing:** pypdf
* **Environment Management:** python-dotenv
* **Frontend:** HTML5, CSS3, JavaScript (Fetch API)

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally on your machine:

### 1. Clone the Repository
```bash
git clone [https://github.com/aashu1208/Resume_Reader_Chatbot.git](https://github.com/aashu1208/Resume_Reader_Chatbot.git)
cd Resume_Reader_Chatbot


python -m venv venv
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

pip install fastapi uvicorn groq pypdf python-dotenv

GROQ_API_KEY=your_actual_groq_api_key_here

uvicorn app:app --reload

[http://127.0.0.1:8000](http://127.0.0.1:8000)
