import streamlit as st

# Configuration de la page
st.set_page_config(page_title="CV Mame Diarra Diouf", layout="wide")

# --- CSS PERSONNALISÉ ---
st.markdown("""
    <style>
    /* Arrière-plan général marron */
    .stApp {
        background-color: #FEEBF4;
        color: white;
    }
    
    /* Colonne de gauche (Profil) */
    .sidebar-custom {
        background-color: #3E2723;
        padding: 30px;
        border-radius: 15px;
        border: 2px solid #000080; /* Bordure Bleu Marin */
    }

    /* Cadres de droite (Cartes/Tuiles) */
    .info-card {
        background-color: #3E2723;
        padding: 20px;
        border-radius: 15px;
        margin-bottom: 20px;
        border-top: 5px solid #000080; /* Barre supérieure Bleu Marin */
        box-shadow: 4px 4px 10px rgba(0,0,0,0.5);
    }

    /* Lignes de séparation Bleu Marin */
    .navy-line {
        border: 0;
        height: 3px;
        background: #000080;
        margin: 15px 0;
        border-radius: 5px;
    }
    
    /* Titres en Bleu Marin pour ressortir sur le blanc/marron */
    h1, h2, h3 {
        color: #00BFFF !important; /* Bleu ciel brillant pour lisibilité sur marron */
    }
    
    .navy-text {
        color: #00BFFF;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

# --- STRUCTURE DU CV (30% / 70%) ---
col1, col2 = st.columns([3, 7])

# --- COLONNE DE GAUCHE (30% - Profil) ---
with col1:
    st.markdown('<div class="sidebar-custom">', unsafe_allow_html=True)
    st.markdown("<h2 style='text-align: center;'>👤 PROFIL</h2>", unsafe_allow_html=True)
    st.markdown('<div class="navy-line"></div>', unsafe_allow_html=True)
    
    st.write("### **Mame Diarra Diouf**")
    st.write("🎓 **Géomaticienne (G15)**")
    st.write("📧 diouf2004diarra@gmail.com")
    st.write("📞 [Ton Numéro]")
    st.write("📍 Dakar, Sénégal")
    
    st.markdown('<div class="navy-line"></div>', unsafe_allow_html=True)
    
    st.subheader("🌍 Langues")
    st.write("- Français : Courant")
    st.write("- Wolof : Maternel")
    st.write("- Anglais : Technique")
    st.markdown('</div>', unsafe_allow_html=True)

# --- COLONNE DE DROITE (70% - Cadres Marron) ---
with col2:
    st.markdown("<h1 style='text-align: center;'>📄 CURRICULUM VITAE</h1>", unsafe_allow_html=True)

    # Cadre 1 : Formation
    st.markdown(f"""
        <div class="info-card">
            <h3>🎓 FORMATION</h3>
            <p><span class="navy-text">2024 - Présent :</span> Licence 2 en Géomatique - CEDT G15</p>
            <p><span class="navy-text">Baccalauréat :</span> Obtenu au Lycée de [Ton Lycée]</p>
            <p><span class="navy-text">BFEM :</span> Obtenu au Collège de [Ton Collège]</p>
        </div>
    """, unsafe_allow_html=True)

    # Cadre 2 : Compétences
    st.markdown(f"""
        <div class="info-card">
            <h3>💻 COMPÉTENCES TECHNIQUES</h3>
            <p>🔹 <b>SIG :</b> Maîtrise de la cartographie (QGIS, ArcGIS)</p>
            <p>🔹 <b>Data :</b> Collecte de données terrain (GPS / KoboCollect)</p>
            <p>🔹 <b>3D :</b> Modélisation et analyse spatiale</p>
            <p>🔹 <b>Code :</b> Développement Python & Streamlit</p>
        </div>
    """, unsafe_allow_html=True)

    # Cadre 3 : Qualités
    st.markdown(f"""
        <div class="info-card">
            <h3>🤝 QUALITÉS PERSONNELLES</h3>
            <p>• Rigueur et précision technique</p>
            <p>• Esprit d'analyse spatiale</p>
            <p>• Capacité d'innovation et d'adaptation</p>
        </div>
    """, unsafe_allow_html=True)

    # Bouton Interactif
    if st.button("🚀 Valider le profil de Mame Diarra"):
        st.balloons()
        st.success("Profil de Mame Diarra Diouf enregistré avec succès !")
