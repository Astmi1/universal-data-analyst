# 🤖 Universal Data Analyst (AI Agent)

**Inteligentny asystent analityczny łączący analizę danych strukturalnych (SQL) i niestrukturalnych (RAG) w jednym interfejsie.**

![Widok Aplikacji](assets/demo.png)

## 💡 O Projekcie

Ten projekt to system **Hybrid AI**, który rozwiązuje rzeczywiste problemy biznesowe związane z dostępem do wiedzy. Aplikacja potrafi samodzielnie odpytywać bazę danych SQL, aby wyciągnąć twarde liczby, oraz analizować dokumentację techniczną (PDF), aby odpowiedzieć na pytania merytoryczne.

Projekt wykorzystuje autonomicznego Agenta SQL opartego na architekturze **ReAct** oraz łańcuchy **RAG (Retrieval-Augmented Generation)**.

## 🚀 Kluczowe Funkcjonalności

### 1. 📊 SQL Agent (Dane Strukturalne)
* **Autonomia:** Agent sam bada schemat bazy danych, decyduje jakie tabele połączyć (JOIN) i pisze zapytanie SQL.
* **Self-Correction:** Jeśli Agent popełni błąd składniowy SQL, sam go analizuje, poprawia i ponawia zapytanie bez udziału użytkownika.
* **Technologia:** LangChain SQL Toolkit + Google Gemma 3 (27B).

### 2. 📄 RAG Engine (Dane Niestrukturalne)
* **Baza Wiedzy:** Możliwość wgrywania plików PDF (np. regulaminy, raporty).
* **Wyszukiwanie Semantyczne:** Wykorzystuje `ChromaDB` i embeddingi do znajdowania fragmentów tekstu na podstawie znaczenia, a nie tylko słów kluczowych.
* **Zarządzanie:** Panel do dodawania i usuwania dokumentów z bazy wektorowej.

## 🛠️ Tech Stack

* **Język:** Python 3.13
* **LLM (Mózg):** Google Gemma 3 27B-IT (via Google AI Studio)
* **Framework AI:** LangChain (Community & Core)
* **Bazy Danych:**
    * **SQL:** SQLite (z użyciem SQLAlchemy ORM)
    * **Vector:** ChromaDB
* **Backend & Frontend:** Streamlit

## ⚙️ Instalacja i Uruchomienie

1. **Sklonuj repozytorium:**
   ```bash
   git clone https://github.com/Astmi1/universal-data-analyst.git
   cd universal-data-analyst
   ```

2. **Przygotuj środowisko:**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Linux/Mac
   # .venv\Scripts\activate   # Windows
   pip install -r requirements.txt
   ```

3. **Konfiguracja API:**
   * Utwórz plik `.env` w głównym katalogu.
   * Wklej swój klucz API Google:
     ```ini
     GOOGLE_API_KEY="Twój_Klucz_Tutaj"
     ```

4. **Wygeneruj dane testowe:**
   Uruchom skrypt, który stworzy bazę SQLite i wypełni ją przykładowymi danymi sprzedażowymi:
   ```bash
   python create_database.py
   ```

5. **Uruchom aplikację:**
   ```bash
   streamlit run main.py
   ```

## 📂 Struktura Projektu

```text
.
├── data/                   # Baza danych SQL i tymczasowe pliki PDF
├── src/
│   ├── rag_engine.py       # Logika RAG, Embeddings, ChromaDB
│   └── sql_engine.py       # Logika Agenta SQL, LangChain Toolkit
├── create_database.py      # Skrypt seedujący bazę danych (SQLAlchemy)
├── main.py                 # Interfejs użytkownika (Streamlit)
└── requirements.txt        # Zależności
```

## 🧠 Wyzwania Inżynierskie

Podczas budowy projektu rozwiązano kluczowe problemy:

* **Halucynacje SQL:** Zastosowanie precyzyjnych instrukcji systemowych (System Prompts) oraz temperatury 0 dla modelu.
* **Limity API:** Implementacja modelu `gemma-3-27b-it` zapewniającego wysokie limity zapytań (RPM) przy zachowaniu wysokiej inteligencji.
* **Spójność danych:** Implementacja mechanizmów czyszczenia bazy wektorowej przy usuwaniu plików.

-----

*Projekt wykonany w celach edukacyjnych i rekrutacyjnych.*
