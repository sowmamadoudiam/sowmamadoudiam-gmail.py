import streamlit as st

# 1. CONFIGURATION DE LA PAGE (Doit être la première commande)
st.set_page_config(page_title="Mon Portfolio", page_icon="👤", layout="wide")

# 2. BARRE LATÉRALE : PHOTO ET CONTACT
with st.sidebar:
    st.image("mamadou.png.jpg", width=200)
    st.info("Informations Personnelles")
    st.write("Mamadou Diam Sow")
    st.write("📍 Adresse : Kaolack, senegal,Koumbal")
    st.write("📞 Téléphone : +221782835609")
    st.write("📧 Email : sowmamadoudiam@gmail.com")
# 3. CONTENU PRINCIPAL
st.title("Portfolio Professionnel")
# Section Éducation et Expériences (en 2 colonnes)
col1, col2 = st.columns(2)

with col1:
    st.header("🎓 Éducation")
    st.markdown("""
    .Certification en Froid et Climatisation,ISEP Thiès(2024)
    
    . Baccalauréat,Lycée mixte Koutal(2018- 2019)
    
    . Brevet de fin d'études moyenne(BFEM),Lycée ex CEM Koumbal(2014_2015)
    
    .Certificat de fin d'études élémentaire (CFEE),élémentaire Sougou Ndiaye
   
    """)

with col2:
    st.header("💼 Expérience")
    st.markdown("""
    .Journalier en nettoyage au ciment du sahel(2023-2024)

    .Pompiste au total energie(2024-début 2025)

    .Jardinier aux cultures maraîchères(fin 2025)

    """)

st.write("---")

# Section Compétences
st.header("🛠️ Compétences")
skills_col1, skills_col2, skills_col3 = st.columns(3) 
with skills_col1:
    st.subheader("Techniques")
    st.write("Collecte de données sur le terrain,traitement des données ")
    st.write("une maitrise des logiciels Bureautique")
    st.write("programmation avec python et Streamlit")
    st.write("création de cartesthématique et situation")
with skills_col2:
    st.subheader("Outils")
    st.write("Arcmap ,QGIS")
    st.write(" word,excel,power point,google dog")
with skills_col3:
    st.subheader("Langues")
    st.write("Pular(maternel)")
    st.write("Sérère(intermédiaire)")
    st.write("Wolof(bien)")
    st.write("Français(bon)")
    st.write("Anglais(moyen)")

st.write("---")

# Section Projets Académiques
st.header("🚀 Projets Académiques")
skills_col1, skills_col2, skills_col3 = st.columns(3)
with skills_col1:
    st.subheader(".Expère en Télédétection et Environnement")
with skills_col2:
    st.subheader(" .Analiste de Données et Risques")
with skills_col3:
    st.subheader(" .Géomètre  Topographe")
             




