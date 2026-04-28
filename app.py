import streamlit as st

st.set_page_config(
    page_title="CriticalRisk Intelligence",
    page_icon="⬡",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Syne:wght@600;700;800&display=swap');

/* ── Variables ── */
:root {
    --bg:        #0d1117;
    --surface:   #141927;
    --surface2:  #1a2236;
    --border:    rgba(255,255,255,0.07);
    --accent:    #c8853a;
    --accent-d:  rgba(200,133,58,0.14);
    --text:      #edeae2;
    --muted:     #7d8fa8;
    --label:     #4d5c72;
}

/* ── Reset global ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    color: var(--text);
}

/* ── Fond principal ── */
.stApp { background: var(--bg) !important; }
.main .block-container {
    background: var(--bg);
    padding: 2.5rem 3rem;
    max-width: 900px;
    margin: 0 auto;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: #080c14 !important;
    border-right: 1px solid var(--border);
}
section[data-testid="stSidebar"] * { color: #8090a8 !important; }
section[data-testid="stSidebar"] .stRadio label:hover { color: var(--text) !important; }

/* ── Titres ── */
h1 { font-family: 'Syne', sans-serif !important; color: var(--text) !important;
     font-size: 2rem !important; font-weight: 700 !important; margin-bottom: 0.3rem !important; }
h2, h3 { font-family: 'Syne', sans-serif !important; color: var(--text) !important; }

/* ── Cartes dark ── */
.card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.4rem 1.6rem;
    margin-bottom: 1rem;
}

/* ── Inputs ── */
.stTextInput > div > div > input,
.stSelectbox > div > div > div,
.stNumberInput > div > div > input {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text) !important;
    font-family: 'Inter', sans-serif !important;
}
.stTextInput > div > div > input:focus,
.stSelectbox > div > div > div:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px var(--accent-d) !important;
}

/* ── Multiselect ── */
.stMultiSelect > div > div {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
}
.stMultiSelect span[data-baseweb="tag"] {
    background: var(--accent-d) !important;
    border: 1px solid var(--accent) !important;
    color: var(--accent) !important;
    border-radius: 6px !important;
}

/* ── Slider ── */
.stSlider > div > div > div > div { background: var(--accent) !important; }
.stSlider > div > div > div > div > div { background: white !important; }

/* ── Radio ── */
.stRadio > div { gap: 0.5rem; }
.stRadio label { color: var(--muted) !important; font-size: 0.9rem !important; }

/* ── Boutons ── */
.stButton > button, .stFormSubmitButton > button {
    background: var(--accent) !important;
    color: #0d1117 !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    padding: 0.65rem 1.8rem !important;
    transition: opacity 0.2s, transform 0.1s !important;
    letter-spacing: 0.01em !important;
}
.stButton > button:hover, .stFormSubmitButton > button:hover {
    opacity: 0.88 !important;
    transform: translateY(-1px) !important;
}

/* ── Download button ── */
.stDownloadButton > button {
    background: var(--accent) !important;
    color: #0d1117 !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    border: none !important;
}

/* ── Expanders ── */
.streamlit-expanderHeader {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text) !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 500 !important;
}
.streamlit-expanderContent {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-top: none !important;
    border-radius: 0 0 10px 10px !important;
    color: var(--muted) !important;
}

/* ── Progress ── */
.stProgress > div > div > div > div {
    background: var(--accent) !important;
    border-radius: 4px;
}
.stProgress > div > div > div {
    background: var(--surface2) !important;
    border-radius: 4px;
}

/* ── Divider ── */
hr { border-color: var(--border) !important; margin: 2rem 0 !important; }

/* ── Alertes ── */
.stWarning { background: rgba(200,133,58,0.1) !important; border: 1px solid rgba(200,133,58,0.3) !important; border-radius: 10px !important; }
.stSuccess  { background: rgba(22,163,74,0.1)  !important; border: 1px solid rgba(22,163,74,0.3)  !important; border-radius: 10px !important; }
.stError    { background: rgba(220,38,38,0.1)   !important; border: 1px solid rgba(220,38,38,0.3)   !important; border-radius: 10px !important; }
.stInfo     { background: rgba(200,133,58,0.08) !important; border: 1px solid rgba(200,133,58,0.2)  !important; border-radius: 10px !important; }

/* ── Form ── */
[data-testid="stForm"] {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
}

/* ── Caption / texte secondaire ── */
.stCaption, small { color: var(--muted) !important; }

/* ── Checkbox ── */
.stCheckbox label { color: var(--muted) !important; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--bg); }
::-webkit-scrollbar-thumb { background: var(--surface2); border-radius: 3px; }
</style>
""", unsafe_allow_html=True)

PAGES = [
    "🏠  Accueil",
    "🏭  Profil entreprise",
    "📋  Évaluation des risques",
    "📊  Score & Radar",
    "🛡️  Recommandations",
    "📄  Rapport PDF",
    "📢  Annonces marché",
]

if "profil"   not in st.session_state: st.session_state.profil   = {}
if "scores"   not in st.session_state: st.session_state.scores   = {}
if "reponses" not in st.session_state: st.session_state.reponses = {}
if "nav_page" not in st.session_state: st.session_state.nav_page = PAGES[0]
if st.session_state.nav_page not in PAGES: st.session_state.nav_page = PAGES[0]

with st.sidebar:
    st.markdown("""
    <div style='padding:1.2rem 0 0.5rem 0'>
        <div style='font-family:Syne,sans-serif;font-size:1.1rem;font-weight:700;color:#edeae2'>⬡ CriticalRisk</div>
        <div style='font-size:0.72rem;color:#4d5c72;margin-top:3px;letter-spacing:0.06em;text-transform:uppercase'>Intelligence économique</div>
    </div>
    """, unsafe_allow_html=True)
    st.divider()

    steps_done = 0
    if st.session_state.profil: steps_done = 1
    if st.session_state.scores: steps_done = 2
    if steps_done > 0:
        st.markdown(f"<div style='font-size:0.7rem;color:#4d5c72;letter-spacing:0.06em;text-transform:uppercase;margin-bottom:6px'>Étape {min(steps_done+1,5)}/5</div>", unsafe_allow_html=True)
        st.progress(min(steps_done / 4, 1.0))
        st.markdown("<div style='margin-bottom:6px'></div>", unsafe_allow_html=True)

    selected = st.radio("Navigation", PAGES,
        index=PAGES.index(st.session_state.nav_page),
        label_visibility="collapsed")

    if selected != st.session_state.nav_page:
        st.session_state.nav_page = selected
        st.rerun()

    st.divider()
    st.markdown("""
    <div style='font-size:0.68rem;color:#3a4a5c;line-height:1.8;letter-spacing:0.03em'>
    FILIÈRES COUVERTES<br>
    <span style='color:#4d5c72'>
    · Métaux rares & critiques<br>
    · Agroalimentaire<br>
    · Construction<br>
    · Textile<br>
    · Machines industrielles<br>
    · Électronique
    </span>
    </div>
    """, unsafe_allow_html=True)

page = st.session_state.nav_page

if page == "🏠  Accueil":
    from pages import accueil; accueil.show()
elif page == "🏭  Profil entreprise":
    from pages import profil; profil.show()
elif page == "📋  Évaluation des risques":
    from pages import evaluation; evaluation.show()
elif page == "📊  Score & Radar":
    from pages import score; score.show()
elif page == "🛡️  Recommandations":
    from pages import recommandations; recommandations.show()
elif page == "📄  Rapport PDF":
    from pages import rapport; rapport.show()
elif page == "📢  Annonces marché":
    from pages import annonces; annonces.show()
