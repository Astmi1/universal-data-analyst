import streamlit as st
import time
import os
from dotenv import load_dotenv
load_dotenv()

from src.sql_engine import SQLEngine
from src.rag_engine import RAGEngine

st.set_page_config(page_title="Universal Data Analyst", page_icon="🤖")

@st.cache_resource
def get_sql_engine():
    return SQLEngine()

@st.cache_resource
def get_rag_engine():
    return RAGEngine()

st.title("🤖 Universal Data Analyst")

with st.sidebar:
    st.header("⚙️ Panel Sterowania")
    mode = st.radio("Tryb:", ["📊 SQL (Baza)", "📄 RAG (Dokumenty)"])
    st.divider()

    # Logika tylko dla RAG
    if mode == "📄 RAG (Dokumenty)":
        rag_engine = get_rag_engine()
        uploaded_file = st.file_uploader("Dodaj nowy plik PDF", type="pdf")
        if uploaded_file:
            # zapis i przetwarzanie
            docs_path = os.path.join("data", "docs")
            if not os.path.exists(docs_path):
                os.makedirs(docs_path)
            temp_path = os.path.join(docs_path, uploaded_file.name)
            
            if not os.path.exists(temp_path):
                with open(temp_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())
                with st.spinner("⏳ Przetwarzanie..."):
                    rag_engine.process_file(temp_path)
                st.success("Dodano!")
                st.rerun()

        st.divider()
        
        # Zarządzanie Bazą Wiedzy
        st.subheader("📚 Baza Wiedzy")
        
        files_in_db = rag_engine.list_files()
        
        if not files_in_db:
            st.caption("Baza jest pusta.")
            selected_doc = None
        else:
            # Wybór kontekstu rozmowy
            file_options = ["Wszystkie"] + files_in_db
            
            selected_doc = st.selectbox(
                "Kontekst rozmowy:", 
                file_options, 
                index=0
            )
            
            # Usuwanie plików
            st.caption("Zarządzanie plikami:")
            file_to_delete = st.selectbox("Wybierz plik do usunięcia:", files_in_db, key="del_select")
            
            if st.button("🗑️ Usuń z bazy"):
                with st.spinner("Usuwanie..."):
                    success, count = rag_engine.delete_files(file_to_delete)
                    if success:
                        st.success(f"Usunięto {count} fragmentów.")
                        time.sleep(1)
                        st.rerun()
                    else:
                        st.error("Błąd usuwania.")

# CHAT
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Zadaj pytanie..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    response = ""
    with st.chat_message("assistant"):
        with st.spinner("Myślę..."):
            try:
                if mode == "📊 SQL (Baza)":
                    sql_engine = get_sql_engine()
                    response = sql_engine.ask(prompt)
                else:
                    rag_engine = get_rag_engine()
                    response = rag_engine.ask(prompt, selected_file=selected_doc)
                
                st.markdown(response)
            except Exception as e:
                st.error(f"Błąd: {e}")

    st.session_state.messages.append({"role": "assistant", "content": response})