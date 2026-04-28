import streamlit as st
from pages._ui import stepper, step_label, btn_continue

FILIERES = ["Métaux rares & critiques","Agroalimentaire","Construction","Textile","Machines industrielles","Électronique"]
TAILLES  = ["TPE (< 10 salariés)","PME (10-249 salariés)","ETI (250-4 999 salariés)","Grande entreprise (5 000+ salariés)"]
PAYS     = ["France","Allemagne","Italie","Espagne","Belgique","Pays-Bas","Suisse","Royaume-Uni","États-Unis","Canada","Autre"]
MATURITES = [
    "Débutante — aucun dispositif formel",
    "En développement — premières actions engagées",
    "Intermédiaire — processus documentés",
    "Avancée — risk management intégré",
    "Experte — dispositif certifié et audité",
]

def show():
    stepper(1)
    step_label("1", "PROFIL ENTREPRISE")
    st.markdown("<h1>Renseignez votre entreprise</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:#7d8fa8;margin-bottom:2rem'>Ces informations personnalisent l'évaluation et le rapport final.</p>", unsafe_allow_html=True)

    profil = st.session_state.profil
    with st.form("profil_form"):
        st.markdown("<div style='font-size:0.68rem;letter-spacing:0.12em;text-transform:uppercase;color:#4d5c72;margin-bottom:1rem'>INFORMATIONS GÉNÉRALES</div>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            nom = st.text_input("Nom de l'entreprise", value=profil.get("nom",""), placeholder="Acme Industries SAS")
            taille = st.selectbox("Taille", TAILLES, index=TAILLES.index(profil["taille"]) if profil.get("taille") in TAILLES else 1)
        with col2:
            pays = st.selectbox("Pays du siège", PAYS, index=PAYS.index(profil["pays"]) if profil.get("pays") in PAYS else 0)
            ca = st.text_input("Chiffre d'affaires", value=profil.get("ca",""), placeholder="45 M€")

        st.markdown("<div style='margin-top:1.5rem;font-size:0.68rem;letter-spacing:0.12em;text-transform:uppercase;color:#4d5c72;margin-bottom:1rem'>FILIÈRES & EXPOSITION</div>", unsafe_allow_html=True)
        filieres = st.multiselect("Filières concernées", FILIERES, default=profil.get("filieres",[]))
        col3, col4 = st.columns(2)
        with col3:
            exposition = st.slider("Part des matières critiques dans vos coûts (%)", 0, 100, profil.get("exposition",20), 5)
        with col4:
            maturite = st.selectbox("Maturité risk management", MATURITES,
                index=MATURITES.index(profil["maturite"]) if profil.get("maturite") in MATURITES else 0)

        st.markdown("<div style='margin-top:1.5rem'></div>", unsafe_allow_html=True)
        submitted = st.form_submit_button("Enregistrer et continuer  →", use_container_width=False)

    if submitted:
        if not nom.strip():
            st.error("Le nom de l'entreprise est obligatoire.")
            return
        if not filieres:
            st.error("Veuillez sélectionner au moins une filière.")
            return
        st.session_state.profil = {
            "nom": nom.strip(), "taille": taille, "pays": pays,
            "ca": ca.strip() or "Non renseigné", "filieres": filieres,
            "exposition": exposition, "maturite": maturite,
        }
        st.session_state.nav_page = "📋  Évaluation des risques"
        st.rerun()

    if profil.get("nom"):
        st.divider()
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown(f"""
            <div style='background:#141927;border:1px solid rgba(255,255,255,0.07);border-radius:12px;padding:1.2rem'>
                <div style='font-size:0.65rem;color:#4d5c72;letter-spacing:0.08em;text-transform:uppercase'>Entreprise enregistrée</div>
                <div style='font-size:1rem;font-weight:600;color:#edeae2;margin-top:6px'>{profil["nom"]}</div>
                <div style='font-size:0.8rem;color:#7d8fa8;margin-top:3px'>{profil.get("taille","")} · {profil.get("pays","")}</div>
            </div>""", unsafe_allow_html=True)
        with col_b:
            st.markdown(f"""
            <div style='background:#141927;border:1px solid rgba(200,133,58,0.2);border-radius:12px;padding:1.2rem'>
                <div style='font-size:0.65rem;color:#4d5c72;letter-spacing:0.08em;text-transform:uppercase'>Filières</div>
                <div style='font-size:0.85rem;font-weight:500;color:#c8853a;margin-top:6px'>{", ".join(profil.get("filieres",[]))}</div>
                <div style='font-size:0.8rem;color:#7d8fa8;margin-top:3px'>Exposition : {profil.get("exposition",0)}% des coûts</div>
            </div>""", unsafe_allow_html=True)
        st.markdown("<div style='margin-top:1rem'></div>", unsafe_allow_html=True)
        btn_continue("Aller à l'Évaluation", "📋  Évaluation des risques")
