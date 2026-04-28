import streamlit as st

def show():
    # Hero centré
    st.markdown("""
    <div style='text-align:center; padding:3.5rem 2rem 1rem 2rem'>
        <div style='font-size:0.7rem; letter-spacing:0.14em; text-transform:uppercase;
            color:#4d5c72; margin-bottom:1.2rem'>
            OUTIL D'INTELLIGENCE ÉCONOMIQUE
        </div>
        <h1 style='font-family:Syne,sans-serif; font-size:2.8rem; font-weight:800;
            line-height:1.2; color:#edeae2; margin:0'>
            Évaluez vos risques<br>
            <span style='color:#c8853a'>matières critiques</span>
        </h1>
        <p style='color:#7d8fa8; font-size:1rem; margin-top:1.2rem; max-width:520px; margin-left:auto; margin-right:auto; line-height:1.7'>
            Diagnostic personnalisé · Score de vulnérabilité · Plan de mitigation ·
            Rapport confidentiel exportable
        </p>
    </div>
    """, unsafe_allow_html=True)

    # CTA centré
    col_l, col_c, col_r = st.columns([2, 1.5, 2])
    with col_c:
        if st.button("Commencer l'évaluation  →", use_container_width=True):
            st.session_state.nav_page = "🏭  Profil entreprise"
            st.rerun()

    st.markdown("<div style='text-align:center;color:#3a4a5c;font-size:0.72rem;margin-top:0.5rem;letter-spacing:0.04em'>Données 100% locales · Aucune transmission externe</div>", unsafe_allow_html=True)

    st.markdown("<div style='margin-top:3.5rem'></div>", unsafe_allow_html=True)
    st.markdown("<div style='text-align:center;font-size:0.68rem;letter-spacing:0.12em;text-transform:uppercase;color:#4d5c72;margin-bottom:1.5rem'>5 DIMENSIONS D'ANALYSE</div>", unsafe_allow_html=True)

    # Cartes dimensions
    cols = st.columns(5)
    dims = [
        ("🌍", "Géopolitique", "Concentration & tensions"),
        ("📦", "Supply Chain", "Dépendance fournisseurs"),
        ("💰", "Prix", "Volatilité & couverture"),
        ("♻️", "Substituabilité", "R&D & circularité"),
        ("⚖️", "Réglementaire", "REACH · CSRD · ESG"),
    ]
    for col, (icon, title, desc) in zip(cols, dims):
        with col:
            st.markdown(f"""
            <div style='background:#141927;border:1px solid rgba(255,255,255,0.07);
                border-radius:12px;padding:1.2rem 1rem;text-align:center'>
                <div style='font-size:1.5rem'>{icon}</div>
                <div style='font-size:0.8rem;font-weight:600;color:#edeae2;margin-top:0.5rem'>{title}</div>
                <div style='font-size:0.68rem;color:#4d5c72;margin-top:0.3rem;line-height:1.4'>{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<div style='margin-top:2.5rem'></div>", unsafe_allow_html=True)

    # Parcours
    st.markdown("""
    <div style='background:#141927;border:1px solid rgba(255,255,255,0.07);
        border-radius:14px;padding:1.6rem 2rem'>
        <div style='font-size:0.68rem;letter-spacing:0.12em;text-transform:uppercase;
            color:#4d5c72;margin-bottom:1rem'>PARCOURS EN 5 ÉTAPES</div>
        <div style='display:flex;gap:0;align-items:center'>
            <span style='color:#c8853a;font-size:0.85rem;font-weight:600'>① Profil</span>
            <span style='color:#2d3748;margin:0 0.6rem;font-size:0.8rem'>——</span>
            <span style='color:#7d8fa8;font-size:0.85rem'>② Évaluation</span>
            <span style='color:#2d3748;margin:0 0.6rem;font-size:0.8rem'>——</span>
            <span style='color:#7d8fa8;font-size:0.85rem'>③ Score & Radar</span>
            <span style='color:#2d3748;margin:0 0.6rem;font-size:0.8rem'>——</span>
            <span style='color:#7d8fa8;font-size:0.85rem'>④ Recommandations</span>
            <span style='color:#2d3748;margin:0 0.6rem;font-size:0.8rem'>——</span>
            <span style='color:#7d8fa8;font-size:0.85rem'>⑤ Rapport PDF</span>
        </div>
        <div style='color:#4d5c72;font-size:0.75rem;margin-top:0.8rem'>Durée estimée : 10 – 15 minutes</div>
    </div>
    """, unsafe_allow_html=True)
