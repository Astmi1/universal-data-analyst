import os
import time
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import create_sql_agent, SQLDatabaseToolkit

class SQLEngine:
    def __init__(self, db_path="sqlite:///data/database.db"):
        # Znalezienie API
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("Brak GOOGLE_API_KEY w pliku .env")
        
        # Inicjalizacja modelu
        self.llm = ChatGoogleGenerativeAI(
            model="gemma-3-27b-it",
            google_api_key = api_key,
            temperature=0
        )

        # Łączenie z bazą danych
        print(f"Łączenie z bazą: {db_path}")
        self.db = SQLDatabase.from_uri(db_path)

        # Przydzielenie narzędzi - toolkit
        self.toolkit = SQLDatabaseToolkit(db=self.db, llm=self.llm)

        # Stworzenie agenta
        self.agent_exec = create_sql_agent(
            llm = self.llm,
            toolkit = self.toolkit,
            verbose = True,
            agent_type="zero-shot-react-description",
            handle_parsing_errors = ("Twoja odpowiedź nie zachowała odpowiedniego formatu! -> Upewnij sie, że końcowa odpowiedź zaczyna się od frazy dokładnie 'Final Answer:'"),
            max_iterations=8
        )

    def ask(self, question):
        try:
            system_instruction = """
            Jesteś ekspertem SQL. Masz dostęp do bazy danych firmy.
            1. Pobierz schemat tabel i szczegółowo się z nim zapoznaj 
            2. Nie zakładaj, że kolumna, tabela lub relacja istnieje -> Najpierw sprawdź, czy istnieje 
            3. Jeśli pytanie dotyczy kwot dodaj 'PLN' na końcu 
            4. Odpowiadaj zawsze po polsku w prostym ale profesjonalnym języku. 
            5. Zwracaj samą odpowiedź końcową, bez kodu SQL w wyniku chyba, że zostaniesz o to poproszony 
            6. Nie masz uprawnień do edytowania tabeli -> meśli potrzebujesz tymczasowych danych, używaj podzapytań (subqueries) lub CTE (WITH clause), nie twórz nowych tabel.
            7. FORMATOWANIE KOŃCOWE: Twoja ostateczna odpowiedź MUSI zaczynać się od frazy "Final Answer:" -> "Final Answer: Średnia cena to 10 PLN."
            """

            full_prompt = f"{system_instruction}\n\nPYTANIE UŻYTKOWNIKA: {question}"

            response = self.agent_exec.invoke(full_prompt)
            return response['output']
        
        except Exception as e:
            return f"Błąd agenta SQL: {str(e)}"

if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()

    print("Uruchamianie agenta SQL ... ")
    engine = SQLEngine()

    # Test:1
    q1 = "Ile mamy produktów w bazie?"
    print(f"\n Pytanie 1: {q1}")
    print(f"Odpowiedź {engine.ask(q1)}")  

    print(f"\n10 sekund przerwy na kawę ;)")
    time.sleep(10)

    # Test:2
    q2 = "Który pracownik sprzedał najwięcej (wartościowo) i ile to było?"
    print(f"\n Pytanie 2: {q2}")
    print(f"Odpowiedź {engine.ask(q2)}")  