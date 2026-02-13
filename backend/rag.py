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
    # Si aucun résultat ou score trop faible → pas de réponse
    if not results or results[0][1] > 1.5:
        return {
            "answer": NO_REP_MSG,
            "sources": [],
            "tenant": tenant_id
        }
    
    # Construire le contexte depuis les passages trouvés
    context_parts = []
    sources = []
    
    for doc, score in results:
        context_parts.append(doc.page_content)
        source_name = doc.metadata.get("source", "Document inconnu")
        if source_name not in sources:
            sources.append(source_name)
    
    context = "\n\n".join(context_parts)
    # Réponse simple basée sur le contexte
    # (sans LLM externe — approche locale suffisante pour le test)
    answer = (
        f"D'après vos documents :\n\n{context}"
    )
    
    return {
        "answer": answer,
        "sources": sources,
        "tenant": tenant_id
    }