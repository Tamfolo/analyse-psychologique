import streamlit as st

st.title("Analyse Psychologique Simplifiée")

st.write("""
Bienvenue dans cette application d'analyse psychologique simple.  
Veuillez remplir les champs ci-dessous :
""")

nom = st.text_input("Nom")
age = st.number_input("Âge", min_value=0, max_value=120, step=1)
sexe = st.selectbox("Sexe", ["Masculin", "Féminin", "Autre"])
humeur = st.radio("Comment vous sentez-vous aujourd'hui ?", ["Heureux", "Triste", "Anxieux", "Neutre"])

if st.button("Analyser"):
    st.write(f"Merci {nom} pour votre réponse.")
    if age < 18:
        st.warning("Vous êtes mineur, cette analyse est simplifiée.")
    if humeur == "Heureux":
        st.success("Super, continuez comme ça !")
    elif humeur == "Triste":
        st.info("N'hésitez pas à parler à quelqu'un de confiance.")
    elif humeur == "Anxieux":
        st.info("Respirez profondément, tout ira bien.")
    else:
        st.write("Merci pour votre retour neutre.")
