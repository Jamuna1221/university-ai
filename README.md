# 🎓 University AI Chatbot

An intelligent, conversational AI chatbot designed to assist students, faculty, and administrators by answering university-related queries using institutional data and student feedback.

This project leverages Large Language Models (LLMs), semantic search, and a clean chat-based UI to provide accurate, context-aware responses without relying on cloud services.

---

## 🚀 Features

- 📄 Answers questions based on university information and student feedback
- 🤖 LLM-powered conversational interface
- 📊 Uses CSV-based structured datasets
- 🔍 Semantic search using embeddings and vector database
- 💬 Real-time chat UI built with React
- 🖥️ Fully local deployment (no cloud required)

---

## 🛠️ Tech Stack

### Frontend
- React (Vite)
- JavaScript (JSX)
- CSS

### Backend
- Python
- Flask
- Pandas
- Sentence Transformers
- LangChain
- ChromaDB (Vector Database)

### Data
- `university_info.csv`
- `student_feedback.csv`

---

## 🧠 How It Works

1. University-related data is loaded from CSV files
2. Text data is converted into embeddings using Sentence Transformers
3. Embeddings are stored in a vector database (ChromaDB)
4. User queries are matched semantically against stored data
5. Relevant context is passed to the LLM
6. AI-generated responses are returned through a chat interface

---

## 📂 Project Structure

