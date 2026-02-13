## Application de gestion des relations client - document 
 ## Installation des Prérequis 
 ```bash
  
        # Création de l'environnement
        mkdir saas-rag && cd saas-rag
        python -m venv venv
        source venv/bin/activate        # Linux/Mac
        venv\Scripts\activate         # Windows
        pip install fastapi uvicorn sentence-transformers 
            langchain langchain-community pypdf streamlit 
            python-multipart requests

```
##  Lancement rapide

### 1. Installer les dépendances
```bash
pip install -r requirements.txt
```

### 2. Placer les documents
```
data/clientA/  → documents du Client A (PDF ou TXT)
data/clientB/  → documents du Client B (PDF ou TXT)
```

### 3. Indexer les documents (une seule fois)
```bash
cd backend
python ingest.py
```

### 4. Lancer le backend
```bash
cd backend
uvicorn main:app --reload --port 8000
```

### 5. Lancer l'interface
```bash
cd frontend
streamlit run app.py
```

## 🧪 Test Client A
- URL Swagger : http://localhost:8000/docs
- Header : `X-API-KEY: tenantA_key`

## 🧪 Test Client B
- Header : `X-API-KEY: tenantB_key`

## 🏗️ Approche technique
- **Séparation** : chaque client a sa propre collection ChromaDB
- **Identification** : via header HTTP X-API-KEY uniquement
- **Embeddings** : sentence-transformers (local, sans API externe)
- **Cas impossible** : message explicite si aucune info disponible
```

---

##  ÉTAPE 8 — Test sur Swagger

### 1. Ouvre Swagger
```
http://localhost:8000/docs
