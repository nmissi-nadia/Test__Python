from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings

EMBEDDING_MODEL = "all-MiniLM-L6-v2"
CHROMA_PATH = "./chroma_db"


# Ajout d'une message aléatoire pour le cas si aucune reponse a était treouvé 
NO_REP_MSG = (
    "Je ne dispose d'aucune information permettant de "
    "répondre à cette question dans vos documents."
)