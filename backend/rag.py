from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings

EMBEDDING_MODEL = "all-MiniLM-L6-v2"
CHROMA_PATH = "./chroma_db"


# Ajout d'une message aléatoire pour le cas si aucune reponse a était treouvé 
NO_REP_MSG = (
    "Je ne dispose d'aucune information permettant de "
    "répondre à cette question dans vos documents."
)
def get_answer(question: str, tenant_id: str) -> dict:
    """recherche dans les documents du client (tenant_id)
    et retourne une réponse avec source.
    """
    embeddings = SentenceTransformerEmbeddings(
        model_name=EMBEDDING_MODEL
    )
    # la collection du bon client par client_id
    vectorstore = Chroma(
        collection_name=tenant_id,      
        embedding_function=embeddings,
        persist_directory=CHROMA_PATH
    )
    # Recherche sémantique — top 3 passages les plus proches
    results = vectorstore.similarity_search_with_score(
        query=question,
        k=3
    )