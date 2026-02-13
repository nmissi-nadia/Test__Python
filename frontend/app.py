import streamlit as st
import requests

# ─── Configuration ───────────────────────────────────────────────
API_URL = "http://localhost:8000/ask"

st.set_page_config(
    page_title="SaaS RAG",
    layout="centered"
)

# ─── Interface ───────────────────────────────────────────────────
st.title("Assistant Documentaire SaaS")
st.markdown("Chaque client accède **uniquement** à ses propres documents.")

st.divider()

# Sélection du client
client = st.selectbox(
    "Sélectionner votre espace client :",
    options=["Client A", "Client B"],
    index=0
)

# Mapping client → clé API
api_key = "tenantA_key" if client == "Client A" else "tenantB_key"

# Zone de question
question = st.text_area(
    "Votre question :",
    placeholder="Ex: Quelle est la politique de remboursement ?",
    height=100
)

# Bouton d'envoi
if st.button("Envoyer", type="primary"):
    if not question.strip():
        st.warning("Veuillez saisir une question.")
    else:
        with st.spinner("Recherche en cours..."):
            try:
                response = requests.post(
                    API_URL,
                    json={"question": question},
                    headers={"X-API-KEY": api_key},
                    timeout=30
                )
                
                if response.status_code == 200:
                    data = response.json()
                    
                    st.success("Réponse trouvée")
                    
                    # Réponse
                    st.markdown("### Réponse")
                    st.write(data["answer"])
                    
                    # Sources
                    if data["sources"]:
                        st.markdown("### 📎 Sources")
                        for src in data["sources"]:
                            st.markdown(f"- `{src}`")
                    else:
                        st.info("Aucune source disponible.")
                    
                    # Info client
                    st.caption(f"Espace client : **{data['tenant']}**")
                
                elif response.status_code == 401:
                    st.error("Clé API invalide.")
                else:
                    st.error(f"Erreur : {response.text}")
                    
            except requests.exceptions.ConnectionError:
                st.error("Impossible de joindre le backend. Vérifiez qu'il est lancé.")