# 🤖 Universal Data Analyst (AI Agent)

**An intelligent analytical assistant combining structured data analysis (SQL) and unstructured data analysis (RAG) in a single interface.**

![Application View](assets/demo.png)

## 💡 About the Project

This project is a **Hybrid AI** system designed to solve real business problems related to knowledge access. The application can autonomously query an SQL database to extract hard numerical data and analyze technical documentation (PDF) to answer content-related questions.

The project uses an autonomous SQL Agent built on the **ReAct** architecture and **RAG (Retrieval-Augmented Generation)** pipelines.

## 🚀 Key Features

### 1. 📊 SQL Agent (Structured Data)

* **Autonomy:** The agent inspects the database schema, decides which tables to join, and writes SQL queries on its own.
* **Self-Correction:** If the agent generates an SQL syntax error, it analyzes it, fixes it, and retries the query without user intervention.
* **Technology:** LangChain SQL Toolkit + Google Gemma 3 (27B).

### 2. 📄 RAG Engine (Unstructured Data)

* **Knowledge Base:** Ability to upload PDF files (e.g., documentation, reports).
* **Semantic Search:** Uses `ChromaDB` and embeddings to locate text fragments based on meaning rather than keywords.
* **Management:** A panel for adding and removing documents from the vector database.

## 🛠️ Tech Stack

* **Language:** Python 3.13
* **LLM (Brain):** Google Gemma 3 27B-IT (via Google AI Studio)
* **AI Framework:** LangChain (Community & Core)
* **Databases:**

  * **SQL:** SQLite (via SQLAlchemy ORM)
  * **Vector:** ChromaDB
* **Backend & Frontend:** Streamlit

## ⚙️ Installation & Run Instructions

1. **Clone the repository:**

   ```bash
   git clone https://github.com/Astmi1/universal-data-analyst.git
   cd universal-data-analyst
   ```

2. **Set up the environment:**

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Linux/Mac
   # .venv\Scripts\activate   # Windows
   pip install -r requirements.txt
   ```

3. **API Configuration:**

   * Create a `.env` file in the root directory.
   * Paste your Google API key:

     ```ini
     GOOGLE_API_KEY="Your_Key_Here"
     ```

4. **Generate test data:**
   Run the script that creates the SQLite database and fills it with sample sales data:

   ```bash
   python create_database.py
   ```

5. **Run the application:**

   ```bash
   streamlit run main.py
   ```

## 📂 Project Structure

```text
.
├── data/                   # SQL database and temporary PDF files
├── src/
│   ├── rag_engine.py       # RAG logic, embeddings, ChromaDB
│   └── sql_engine.py       # SQL Agent logic, LangChain Toolkit
├── create_database.py      # Database seeding script (SQLAlchemy)
├── main.py                 # User interface (Streamlit)
└── requirements.txt        # Dependencies
```

## 🧠 Engineering Challenges

Several key issues were solved during development:

* **SQL Hallucinations:** Prevented by using precise system prompts and temperature = 0.
* **API Limits:** Adoption of the `gemma-3-27b-it` model ensures high RPM limits while maintaining strong reasoning abilities.
* **Data Consistency:** Implemented cleanup mechanisms in the vector store when removing files.

---

*Project created for educational and recruitment purposes.*
