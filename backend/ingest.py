# backend/ingest.py

import os
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings

EMBEDDING_MODEL = "all-MiniLM-L6-v2"
CHROMA_PATH = "./chroma_db"

def load_documents(folder_path: str):
    docs = []
    for filename in os.listdir(folder_path):
        filepath = os.path.join(folder_path, filename)
        if filename.endswith(".pdf"):
            loader = PyPDFLoader(filepath)
        elif filename.endswith(".txt"):
            loader = TextLoader(filepath, encoding="utf-8")
        else:
            continue
        docs.extend(loader.load())
    return docs

def ingest_client(client_id: str, data_folder: str):
 
    print(f"Indexation des documents pour : {client_id}")
    
    docs = load_documents(data_folder)
    
    if not docs:
        print(f"Aucun document trouvé dans {data_folder}")
        return
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(docs)
    
    embeddings = SentenceTransformerEmbeddings(
        model_name=EMBEDDING_MODEL
    )
    
    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=client_id,      
        persist_directory=CHROMA_PATH
    )
    
    print(f"{len(chunks)} chunks indexés pour {client_id}")

if __name__ == "__main__":
    ingest_client("clientA", "./data/clientA")
    ingest_client("clientB", "./data/clientB")
    print("Indexation terminée !")