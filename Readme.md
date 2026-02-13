## Application de gestion des relations client - document 
 ## Installation des Prérequis 
 bash```
  
        # Création de l'environnement
        mkdir saas-rag && cd saas-rag
        python -m venv venv
        source venv/bin/activate        # Linux/Mac
        venv\Scripts\activate         # Windows
        pip install fastapi uvicorn chromadb sentence-transformers \
            langchain langchain-community pypdf streamlit \
            python-multipart requests
  


  pip install fastapi uvicorn
    pip install python-dotenv # pour gérer les clés API et les configurations
    # RAG et LangChain
    pip install langchain
    pip install langchain-openai 
    pip install faiss-cpu # Magasin de vecteurs simple et rapide pour le test
    pip install pypdf # Pour charger les documents
    pip install tiktoken # Pour le comptage de tokens


```
