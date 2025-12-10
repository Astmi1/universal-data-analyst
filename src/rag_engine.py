import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

class RAGEngine:
    def __init__(self):
        # Znalezienie API    
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("Brak GOOGLE_API_KEY w pliku .env")

        # Model dla embeddings -> zamiana tekstu na liczby
        self.embeddings = GoogleGenerativeAIEmbeddings(
            model="models/text-embedding-004",
            google_api_key = api_key
        )

        # Inicjalizacja modelu
        self.llm = ChatGoogleGenerativeAI(
            model="gemma-3-27b-it",
            google_api_key = api_key,
            temperature = 0.3
        )

        # Ścieżka dla plików Chroma
        self.persist_directory = "./chroma_db"

        # Inicjalizacja bazy wektorowej
        self.vector_store = Chroma(
            persist_directory = self.persist_directory,
            embedding_function = self.embeddings
        )

    def process_file(self, file_path):
        print(f"Przetwarzanie pliku: {file_path}")

        # Wczytanie
        loader = PyPDFLoader(file_path)
        docs = loader.load()

        # Dzielenie po 1000 znaków, overlap 300 -> nie utnie zdania w połowie
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=300
        )
        splits = text_splitter.split_documents(docs)

        # Zapis do bazy wektorowej
        self.vector_store.add_documents(documents=splits)
        print(f"Dodano {len(splits)} elementów do bazy wiedzy")

    def list_files(self):
        try:
            data = self.vector_store.get()
            if not data or 'metadatas' not in data:
                return []

            unique_files = set()
            for meta in data['metadatas']:
                if meta and 'source' in meta:
                    unique_files.add(meta['source'])

            return list(unique_files)
        except Exception as e:
            return []
        
    def delete_files(self, file_source):
        try:
            data = self.vector_store.get(where={"source": file_source})
            ids_to_delete = data['ids']

            if ids_to_delete:
                self.vector_store.delete(ids=ids_to_delete)
                return True, len(ids_to_delete)
            return False, 0
        except Exception as e:
            return False, str(e)

    def ask(self, question, selected_file = None):
        try:
            assistent_instruction = """
            Jesteś profesjonalnym asystentem. Masz dostęp do fragmentów dokumentów dostarczonych przez użytkownika
            1. Odpowiadaj WYŁĄCZNIE na podstawie dostarczonego poniżej kontekstu.
            2. Jeśli informacja nie znajduje się w kontekście, powiedz: "Nie znalazłem tej informacji w dokumentach".
            3. Odpowiadaj zawsze po polsku w prostym ale profesjonalnym języku. 
            4. Cytuj źródło jeżeli to możliwe.
            5. Nie używaj frazy końcowej jak np "Final Answer:", zamiast tego po prostu udziel odpowiedzi.
            """

            template = assistent_instruction + """

            KONTEKST Z BAZY WIEDZY:
            {context}

            PYTANIE UŻYTKOWNIKA:
            {question}
            """


            search_kwargs = {"k":4}

            if selected_file and selected_file != "Wszystkie":
                search_kwargs["filter"] = {"source": selected_file}

            prompt = ChatPromptTemplate.from_template(template)

            retriever = self.vector_store.as_retriever(search_kwargs=search_kwargs)

            def format_docs(docs):
                content = []
                for doc in docs:
                    if isinstance(doc, tuple):
                        content.append(doc[0].page_content)
                    else:
                        content.append(doc.page_content)
                return "\n\n".join(content)

            # Budowa łańcucha
            rag_chain = (
                {"context": retriever | format_docs, "question": RunnablePassthrough()}
                | prompt
                | self.llm
                | StrOutputParser()
            )

            # Wynik
            response = rag_chain.invoke(question)
            return response

        except Exception as e:
            return f"Błąd RAG: {str(e)}"