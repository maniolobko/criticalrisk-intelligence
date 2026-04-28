import streamlit as st
from datetime import date
import io
import re


def _t(text):
    """Nettoie le texte pour la compatibilité Latin-1 des polices PDF."""
    text = str(text)
    text = text.replace("—", "-").replace("–", "-")
    text = text.replace("’", "'").replace("‘", "'")
    text = text.replace("“", '"').replace("”", '"')
    text = text.replace("→", "->").replace("·", ".")
    # Supprimer les emojis et tout caractère hors Latin-1
    text = re.sub(r'[^\x00-\xFF]', '', text)
    return text.strip()


def get_risk_label(score):
    if score >= 75: return "CRITIQUE"
    if score >= 55: return "ELEVE"
    if score >= 35: return "MODERE"
    return "FAIBLE"


def get_risk_label_display(score):
    if score >= 75: return "CRITIQUE"
    if score >= 55: return "ÉLEVÉ"
    if score >= 35: return "MODÉRÉ"
    return "FAIBLE"


def get_level(score):
    if score >= 75: return "critique"
    if score >= 55: return "élevé"
    if score >= 35: return "modéré"
    return "faible"


def generate_pdf(profil, scores, score_global):
    try:
        from fpdf import FPDF
    except ImportError:
        return None

    class PDF(FPDF):
        def header(self):
            self.set_fill_color(10, 15, 30)
            self.rect(0, 0, 210, 18, 'F')
            self.set_font('Helvetica', 'B', 11)
            self.set_text_color(200, 216, 240)
            self.cell(0, 18, _t("  CriticalRisk Intelligence - Rapport d'evaluation matieres critiques"), align='L', ln=True)
            self.set_text_color(0, 0, 0)

        def footer(self):
            self.set_y(-12)
            self.set_font('Helvetica', '', 8)
            self.set_text_color(150, 150, 150)
            self.cell(0, 10, _t(f'Page {self.page_no()} - Confidentiel - {date.today().strftime("%d/%m/%Y")}'), align='C')

    pdf = PDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_left_margin(15)
    pdf.set_right_margin(15)

    # Titre
    pdf.set_font('Helvetica', 'B', 22)
    pdf.set_text_color(10, 15, 30)
    pdf.ln(8)
    pdf.cell(0, 10, _t("Rapport d'évaluation des risques"), ln=True)
    pdf.cell(0, 10, _t("Matières critiques & chaîne d'approvisionnement"), ln=True)
    pdf.ln(4)

    # Profil
    pdf.set_font('Helvetica', 'B', 13)
    pdf.set_fill_color(247, 245, 240)
    pdf.set_text_color(10, 15, 30)
    pdf.cell(0, 9, _t('Profil entreprise'), ln=True, fill=True)
    pdf.set_font('Helvetica', '', 10)
    pdf.set_text_color(50, 50, 50)
    fields = [
        ("Entreprise", profil.get("nom", "-")),
        ("Taille", profil.get("taille", "-")),
        ("Pays", profil.get("pays", "-")),
        ("Chiffre d'affaires", profil.get("ca", "-")),
        ("Filieres evaluees", ", ".join(profil.get("filieres", []))),
        ("Exposition declaree", f"{profil.get('exposition', 0)}% des couts"),
        ("Maturite risk management", profil.get("maturite", "-")),
        ("Date d'evaluation", date.today().strftime("%d/%m/%Y")),
    ]
    for k, v in fields:
        pdf.cell(65, 6, _t(k + " :"), ln=False)
        pdf.set_font('Helvetica', 'B', 10)
        pdf.cell(0, 6, _t(v), ln=True)
        pdf.set_font('Helvetica', '', 10)
    pdf.ln(4)

    # Score global
    score_label = get_risk_label(score_global)
    color_map = {
        "CRITIQUE": (220, 38, 38),
        "ELEVE":    (234, 88, 12),
        "MODERE":   (202, 138, 4),
        "FAIBLE":   (22, 163, 74),
    }
    rc, gc, bc = color_map.get(score_label, (37, 99, 235))

    pdf.set_font('Helvetica', 'B', 13)
    pdf.set_fill_color(247, 245, 240)
    pdf.set_text_color(10, 15, 30)
    pdf.cell(0, 9, 'Score global de risque', ln=True, fill=True)
    pdf.set_font('Helvetica', 'B', 28)
    pdf.set_text_color(rc, gc, bc)
    pdf.cell(0, 14, _t(f'{score_global}/100 - RISQUE {score_label}'), ln=True, align='C')
    pdf.set_text_color(0, 0, 0)
    pdf.ln(2)

    # Scores par dimension
    pdf.set_font('Helvetica', 'B', 13)
    pdf.set_fill_color(247, 245, 240)
    pdf.set_text_color(10, 15, 30)
    pdf.cell(0, 9, _t('Détail par dimension de risque'), ln=True, fill=True)
    pdf.ln(2)

    sorted_scores = sorted(scores.items(), key=lambda x: -x[1])
    pdf.set_font('Helvetica', '', 10)
    for dim, score in sorted_scores:
        level_label = get_risk_label(score)
        rc2, gc2, bc2 = color_map.get(level_label, (37, 99, 235))
        pdf.set_text_color(50, 50, 50)
        pdf.cell(120, 7, _t(dim), ln=False)
        pdf.set_font('Helvetica', 'B', 10)
        pdf.set_text_color(rc2, gc2, bc2)
        pdf.cell(20, 7, f'{score}/100', ln=False, align='R')
        pdf.cell(0, 7, f'  {level_label}', ln=True)
        pdf.set_font('Helvetica', '', 10)
        pdf.set_text_color(50, 50, 50)

    pdf.ln(4)

    # Recommandations prioritaires
    pdf.set_font('Helvetica', 'B', 13)
    pdf.set_fill_color(247, 245, 240)
    pdf.set_text_color(10, 15, 30)
    pdf.cell(0, 9, 'Recommandations prioritaires', ln=True, fill=True)
    pdf.set_font('Helvetica', '', 10)
    pdf.set_text_color(50, 50, 50)
    pdf.ln(2)

    urgent = [(dim, score) for dim, score in sorted_scores if score >= 55]
    if not urgent:
        urgent = sorted_scores[:3]

    reco_texts = {
        "critique": "Action immediate requise : engager un audit specialise et mettre en place des mesures d'urgence.",
        "élevé":    "Action prioritaire : planifier et budgeter des mesures correctives dans les 3 prochains mois.",
        "modéré":   "Surveillance renforcee : integrer dans le plan annuel de gestion des risques.",
        "faible":   "Situation maitrisee : maintenir les dispositifs existants et documenter.",
    }

    for dim, score in urgent[:5]:
        level_label = get_risk_label(score)
        rc2, gc2, bc2 = color_map.get(level_label, (37, 99, 235))
        pdf.set_font('Helvetica', 'B', 10)
        pdf.set_text_color(rc2, gc2, bc2)
        pdf.cell(0, 7, _t(f'{dim} ({score}/100)'), ln=True)
        pdf.set_font('Helvetica', '', 9)
        pdf.set_text_color(80, 80, 80)
        level = get_level(score)
        pdf.multi_cell(0, 5, _t(reco_texts.get(level, "")))
        pdf.ln(2)

    # Note de bas de rapport
    pdf.ln(4)
    pdf.set_font('Helvetica', 'I', 9)
    pdf.set_text_color(130, 130, 130)
    pdf.multi_cell(0, 5, _t(
        "Ce rapport est généré automatiquement par l'outil CriticalRisk Intelligence. "
        "Il constitue une base d'analyse et ne remplace pas un audit professionnel approfondi. "
        "Les recommandations sont à adapter au contexte spécifique de l'entreprise."
    ))

    buf = io.BytesIO()
    pdf.output(buf)
    buf.seek(0)
    return buf.read()



from pages._ui import stepper, step_label


def show():
    import streamlit as st
    from datetime import date as _date
    stepper(5)
    step_label("5", "RAPPORT PDF")
    st.markdown("<h1>Exportez votre diagnostic</h1>", unsafe_allow_html=True)

    if not st.session_state.scores:
        st.warning("Complétez d'abord l'évaluation des risques.")
        if st.button("← Retour à l'Évaluation"):
            st.session_state.nav_page = "📋  Évaluation des risques"
            st.rerun()
        return

    profil = st.session_state.profil
    scores = st.session_state.scores
    sg = st.session_state.get("score_global", 0)

    def _rl(s):
        if s >= 75: return "CRITIQUE", "#dc2626"
        if s >= 55: return "ÉLEVÉ",    "#ea580c"
        if s >= 35: return "MODÉRÉ",   "#d4a041"
        return "FAIBLE", "#4a8c5c"

    lbl, clr = _rl(sg)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div style='background:#141927;border:1px solid rgba(255,255,255,0.07);border-radius:12px;padding:1.3rem'>
            <div style='font-size:0.65rem;letter-spacing:0.1em;text-transform:uppercase;color:#4d5c72'>Entreprise</div>
            <div style='font-size:1rem;font-weight:600;color:#edeae2;margin-top:6px'>{profil.get("nom","-")}</div>
            <div style='font-size:0.8rem;color:#7d8fa8;margin-top:3px'>{profil.get("taille","")} · {profil.get("pays","")}</div>
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div style='background:#141927;border:1px solid {clr}30;border-radius:12px;padding:1.3rem'>
            <div style='font-size:0.65rem;letter-spacing:0.1em;text-transform:uppercase;color:#4d5c72'>Score de risque global</div>
            <div style='font-size:2rem;font-family:Syne,sans-serif;font-weight:800;color:{clr};margin-top:6px'>{sg}<span style='font-size:1rem;color:#4d5c72'>/100</span></div>
            <div style='display:inline-block;background:{clr}20;color:{clr};font-size:0.68rem;font-weight:700;
                letter-spacing:0.1em;padding:2px 10px;border-radius:20px;border:1px solid {clr}40'>RISQUE {lbl}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<div style='margin-top:1.5rem'></div>", unsafe_allow_html=True)
    st.markdown("<div style='font-size:0.68rem;letter-spacing:0.12em;text-transform:uppercase;color:#4d5c72;margin-bottom:0.8rem'>CONTENU DU RAPPORT</div>", unsafe_allow_html=True)
    items = ["Profil entreprise complet", "Score global et niveau de risque",
             "Détail des scores par dimension", "Recommandations prioritaires par niveau",
             "Date d'évaluation et confidentialité"]
    cols = st.columns(len(items))
    for col, item in zip(cols, items):
        with col:
            st.markdown(f"""
            <div style='background:#141927;border:1px solid rgba(255,255,255,0.07);border-radius:10px;
                padding:0.8rem;text-align:center'>
                <div style='color:#4a8c5c;font-size:1rem'>✓</div>
                <div style='font-size:0.68rem;color:#7d8fa8;margin-top:4px;line-height:1.4'>{item}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("<div style='margin-top:2rem'></div>", unsafe_allow_html=True)
    try:
        import fpdf
        pdf_bytes = generate_pdf(profil, scores, sg)
        if pdf_bytes:
            nom = profil.get("nom", "entreprise").replace(" ", "_")
            filename = f"CriticalRisk_{nom}_{_date.today().strftime('%Y%m%d')}.pdf"
            st.download_button(
                label="Télécharger le rapport PDF  →",
                data=pdf_bytes, file_name=filename,
                mime="application/pdf", use_container_width=False)
        else:
            st.error("Erreur lors de la génération du PDF.")
    except ImportError:
        st.warning("Bibliothèque fpdf2 non installée.")
    except Exception as e:
        st.error(f"Erreur PDF : {e}")

    st.divider()
    col_r, col_c, _ = st.columns([1.2, 1.5, 2])
    with col_r:
        if st.button("← Recommandations"):
            st.session_state.nav_page = "🛡️  Recommandations"
            st.rerun()
    with col_c:
        if st.button("🔄  Nouvelle évaluation"):
            for k in ["scores","profil","reponses"]:
                st.session_state[k] = {} if k != "reponses" else {}
            st.session_state.nav_page = "🏠  Accueil"
            st.rerun()
