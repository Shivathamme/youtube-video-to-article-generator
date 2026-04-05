# 🎬 YouTube → Article & Website Generator

## 🚀 Overview

This project is an end-to-end **Generative AI application** that converts YouTube videos into structured technical articles and production-ready websites.

It extracts transcripts from YouTube videos, summarizes them using an LLM, and generates a complete webpage (HTML, CSS, JavaScript). The system includes an interactive **Streamlit UI** for easy usage.

---

## 🎯 Features

* 📥 Extract transcript from YouTube videos
* ✍️ Generate professional article-style content
* 🧠 Smart summarization (short + long videos)
* 🔁 Recursive summarization for long transcripts
* 🌐 Convert articles into full HTML webpages
* 👀 Live preview of generated website
* 📦 Download website as ZIP
* 📝 Download article as Markdown

---

## 🏗️ System Architecture

```text
YouTube URL
     ↓
Transcript Extraction (transcript.py)
     ↓
Smart Summarization (chains.py)
     ↓
Recursive Summarization (agent.py)
     ↓
Article Generation (LLM + prompts)
     ↓
Webpage Generation (HTML/CSS/JS)
     ↓
Streamlit UI (app.py)
     ↓
Download & Preview
```

---

## 🛠️ Tech Stack

* Python
* LangChain
* Google Gemini API
* Streamlit
* HTML, CSS, JavaScript

---

## 📂 Project Structure

```text
project/
│
├── app.py              # Streamlit UI
├── main.py             # CLI version
├── chains.py           # Pipeline logic
├── agent.py            # Long transcript handling
├── transcript.py       # YouTube transcript extraction
├── prompts.py          # Prompt engineering
├── llm.py              # LLM configuration (Gemini)
├── save_files.py       # Save HTML/CSS/JS files
├── requirements.txt
└── output/             # Generated files (ignored in Git)
```

---

## ▶️ How to Run

### 1. Clone Repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Add API Key

Create a `.env` file:

```env
GOOGLE_API_KEY=your_api_key_here
```

---

### 4. Run Streamlit App

```bash
streamlit run app.py
```

---

## 📸 Output

* 📝 Generated article
* 🌐 Website preview inside Streamlit
* 📦 Downloadable ZIP (HTML, CSS, JS)

---

## 💡 Use Cases

* Content repurposing
* Blog generation
* Learning summarization
* AI-powered writing tools

---

## 🔥 Highlights

* Adaptive summarization for long and short videos
* Modular architecture (clean and scalable design)
* End-to-end GenAI pipeline
* Interactive UI with live preview

---

## 📌 Future Improvements

* Markdown / PDF export
* Multi-language support
* Deployment (Streamlit Cloud / Hugging Face)
* Enhanced UI/UX
