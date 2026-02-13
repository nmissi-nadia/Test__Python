import os
from langchain.document_loaders import PyPDFLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import Chroma
from langchain.embeddings import SentenceTransformerEmbeddings

EMBEDDING_MODEL = "all-MiniLM-L6-v2"
CHROMA_PATH = "./chroma_db"

def load_documents(folder_path: str):
    """Charge tous les documents PDF et TXT d'un dossier"""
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
    """Indexe les documents d'un client dans ChromaDB"""
    print(f"Indexation des documents pour : {client_id}")
    
    docs = load_documents(data_folder)
    
    if not docs:
        print(f"Aucun document trouvé dans {data_folder}")
        return
    
    # Découpage en chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(docs)
    
    # Embeddings
    embeddings = SentenceTransformerEmbeddings(model_name=EMBEDDING_MODEL)
    
    # Crée la collection Chroma ou l'ouvre si elle existe
    vectordb = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=client_id,
        persist_directory=CHROMA_PATH
    )
    vectordb.persist()  # sauvegarde la base sur le disque
    
    print(f"{len(chunks)} chunks indexés pour {client_id}")

if __name__ == "__main__":
    ingest_client("clientA", "./data/tenantA")
    ingest_client("clientB", "./data/tenantB")
    print("Indexation terminée !")
