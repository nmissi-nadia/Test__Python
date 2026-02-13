## Application de gestion des relations client - document 
 ## Installation des Prérequis 
 ```bash
  
        # Création de l'environnement
        mkdir saas-rag && cd saas-rag
        python -m venv venv
        source venv/bin/activate        # Linux/Mac
        venv\Scripts\activate         # Windows
        pip install fastapi uvicorn chromadb sentence-transformers 
            langchain langchain-community pypdf streamlit 
            python-multipart requests

```
