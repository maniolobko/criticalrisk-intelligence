import streamlit as st
from datetime import date
import io

def get_risk_label(score):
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
            self.cell(0, 18, '  CriticalRisk Intelligence — Rapport d\'évaluation matières critiques', align='L', ln=True)
            self.set_text_color(0, 0, 0)

        def footer(self):
            self.set_y(-12)
            self.set_font('Helvetica', '', 8)
            self.set_text_color(150, 150, 150)
            self.cell(0, 10, f'Page {self.page_no()} — Confidentiel — {date.today().strftime("%d/%m/%Y")}', align='C')

    pdf = PDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_left_margin(15)
    pdf.set_right_margin(15)

    # Titre
    pdf.set_font('Helvetica', 'B', 22)
    pdf.set_text_color(10, 15, 30)
    pdf.ln(8)
    pdf.cell(0, 10, 'Rapport d\'évaluation des risques', ln=True)
    pdf.cell(0, 10, 'Matières critiques & chaîne d\'approvisionnement', ln=True)
    pdf.ln(4)

    # Profil
    pdf.set_font('Helvetica', 'B', 13)
    pdf.set_fill_color(247, 245, 240)
    pdf.set_text_color(10, 15, 30)
    pdf.cell(0, 9, 'Profil entreprise', ln=True, fill=True)
    pdf.set_font('Helvetica', '', 10)
    pdf.set_text_color(50, 50, 50)
    fields = [
        ("Entreprise", profil.get("nom", "—")),
        ("Taille", profil.get("taille", "—")),
        ("Pays", profil.get("pays", "—")),
        ("Chiffre d'affaires", profil.get("ca", "—")),
        ("Filières évaluées", ", ".join(profil.get("filieres", []))),
        ("Exposition déclarée", f"{profil.get('exposition', 0)}% des coûts"),
        ("Maturité risk management", profil.get("maturite", "—")),
        ("Date d'évaluation", date.today().strftime("%d/%m/%Y")),
    ]
    for k, v in fields:
        pdf.cell(60, 6, k + " :", ln=False)
        pdf.set_font('Helvetica', 'B', 10)
        pdf.cell(0, 6, v, ln=True)
        pdf.set_font('Helvetica', '', 10)
    pdf.ln(4)

    # Score global
    score_label = get_risk_label(score_global)
    color_map = {"CRITIQUE": (220,38,38), "ÉLEVÉ": (234,88,12), "MODÉRÉ": (202,138,4), "FAIBLE": (22,163,74)}
    rc, gc, bc = color_map.get(score_label, (37,99,235))

    pdf.set_font('Helvetica', 'B', 13)
    pdf.set_fill_color(247, 245, 240)
    pdf.set_text_color(10, 15, 30)
    pdf.cell(0, 9, 'Score global de risque', ln=True, fill=True)
    pdf.set_font('Helvetica', 'B', 28)
    pdf.set_text_color(rc, gc, bc)
    pdf.cell(0, 14, f'{score_global}/100 — RISQUE {score_label}', ln=True, align='C')
    pdf.set_text_color(0,0,0)
    pdf.ln(2)

    # Scores par dimension
    pdf.set_font('Helvetica', 'B', 13)
    pdf.set_fill_color(247, 245, 240)
    pdf.set_text_color(10, 15, 30)
    pdf.cell(0, 9, 'Détail par dimension de risque', ln=True, fill=True)
    pdf.ln(2)

    sorted_scores = sorted(scores.items(), key=lambda x: -x[1])
    pdf.set_font('Helvetica', '', 10)
    for dim, score in sorted_scores:
        level_label = get_risk_label(score)
        rc2, gc2, bc2 = color_map.get(level_label, (37,99,235))
        pdf.set_text_color(50, 50, 50)
        pdf.cell(120, 7, dim, ln=False)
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

    for dim, score in urgent[:5]:
        level_label = get_risk_label(score)
        rc2, gc2, bc2 = color_map.get(level_label, (37,99,235))
        pdf.set_font('Helvetica', 'B', 10)
        pdf.set_text_color(rc2, gc2, bc2)
        pdf.cell(0, 7, f'{dim} ({score}/100)', ln=True)
        pdf.set_font('Helvetica', '', 9)
        pdf.set_text_color(80, 80, 80)

        reco_texts = {
            "critique": "Action immédiate requise — engager un audit spécialisé et mettre en place des mesures d'urgence.",
            "élevé": "Action prioritaire — planifier et budgéter des mesures correctives dans les 3 prochains mois.",
            "modéré": "Surveillance renforcée — intégrer dans le plan annuel de gestion des risques.",
            "faible": "Situation maîtrisée — maintenir les dispositifs existants et documenter.",
        }
        level = get_level(score)
        pdf.multi_cell(0, 5, reco_texts.get(level, ""), ln=True)
        pdf.ln(2)

    # Pied de page rapport
    pdf.ln(4)
    pdf.set_font('Helvetica', 'I', 9)
    pdf.set_text_color(130, 130, 130)
    pdf.multi_cell(0, 5, (
        "Ce rapport est généré automatiquement par l'outil CriticalRisk Intelligence. "
        "Il constitue une base d'analyse et ne remplace pas un audit professionnel approfondi. "
        "Les recommandations sont à adapter au contexte spécifique de l'entreprise."
    ))

    buf = io.BytesIO()
    pdf.output(buf)
    buf.seek(0)
    return buf.read()


def show():
    st.markdown("<h1>Rapport PDF</h1>", unsafe_allow_html=True)

    if not st.session_state.scores:
        st.warning("⚠️ Veuillez d'abord compléter l'**Évaluation des risques**.")
        return

    profil = st.session_state.profil
    scores = st.session_state.scores
    score_global = st.session_state.get("score_global", 0)

    st.markdown("### Aperçu du rapport")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div style='background:white; border-radius:10px; padding:1.2rem; border-left:4px solid #2563eb'>
            <div style='font-size:0.75rem; color:#6b7280; text-transform:uppercase'>Entreprise</div>
            <div style='font-weight:600; color:#0a0f1e'>{profil.get('nom','—')}</div>
            <div style='font-size:0.85rem; color:#6b7280; margin-top:4px'>{profil.get('taille','')} · {profil.get('pays','')}</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        label = get_risk_label(score_global)
        color_map = {"CRITIQUE": "#dc2626", "ÉLEVÉ": "#ea580c", "MODÉRÉ": "#ca8a04", "FAIBLE": "#16a34a"}
        color = color_map.get(label, "#2563eb")
        st.markdown(f"""
        <div style='background:white; border-radius:10px; padding:1.2rem; border-left:4px solid {color}'>
            <div style='font-size:0.75rem; color:#6b7280; text-transform:uppercase'>Score global</div>
            <div style='font-size:1.6rem; font-weight:700; color:{color}'>{score_global}/100</div>
            <div style='font-size:0.85rem; font-weight:600; color:{color}'>RISQUE {label}</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()
    st.markdown("### Contenu du rapport")
    for item in [
        "✅ Profil entreprise complet",
        "✅ Score global et niveau de risque",
        "✅ Détail des scores par dimension",
        "✅ Recommandations prioritaires par niveau",
        "✅ Date d'évaluation et mention de confidentialité",
    ]:
        st.markdown(item)

    st.divider()
    st.markdown("### Générer le rapport")

    try:
        import fpdf
        pdf_bytes = generate_pdf(profil, scores, score_global)
        if pdf_bytes:
            nom = profil.get("nom", "entreprise").replace(" ", "_")
            filename = f"CriticalRisk_{nom}_{date.today().strftime('%Y%m%d')}.pdf"
            st.download_button(
                label="📄  Télécharger le rapport PDF",
                data=pdf_bytes,
                file_name=filename,
                mime="application/pdf",
                use_container_width=True,
            )
        else:
            st.error("Erreur lors de la génération du PDF.")
    except ImportError:
        st.warning("⚠️ La bibliothèque `fpdf2` n'est pas installée.")
        st.code("pip install fpdf2", language="bash")
        st.info("Une fois installée, relancez l'application pour activer l'export PDF.")
