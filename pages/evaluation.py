import streamlit as st
from pages.grille import GRILLE_COMMUNE, GRILLES_FILIERES
from pages._ui import stepper, step_label, btn_continue

def show():
    stepper(2)
    step_label("2", "ÉVALUATION DES RISQUES")
    st.markdown("<h1>Répondez au questionnaire</h1>", unsafe_allow_html=True)

    if not st.session_state.profil:
        st.warning("Veuillez d'abord renseigner votre profil entreprise.")
        btn_continue("← Aller au Profil", "🏭  Profil entreprise")
        return

    profil = st.session_state.profil
    filieres = profil.get("filieres", [])

    st.markdown(f"""
    <div style='background:#141927;border:1px solid rgba(200,133,58,0.2);border-radius:10px;
        padding:0.8rem 1.2rem;margin-bottom:1.5rem;display:flex;justify-content:space-between;align-items:center'>
        <span style='color:#edeae2;font-weight:500'>{profil.get("nom","")}</span>
        <span style='font-size:0.75rem;color:#c8853a;letter-spacing:0.06em'>{" · ".join(filieres)}</span>
    </div>
    """, unsafe_allow_html=True)

    with st.form("evaluation_form"):
        reponses = {}
        st.markdown("<div style='font-size:0.68rem;letter-spacing:0.12em;text-transform:uppercase;color:#4d5c72;margin-bottom:1rem'>GRILLE COMMUNE — 5 DIMENSIONS</div>", unsafe_allow_html=True)
        for dim, questions in GRILLE_COMMUNE.items():
            st.markdown(f"<div style='font-size:0.9rem;font-weight:600;color:#edeae2;margin:1.2rem 0 0.5rem 0'>{dim}</div>", unsafe_allow_html=True)
            for q in questions:
                with st.expander(q["question"], expanded=True):
                    st.caption(q["aide"])
                    saved = st.session_state.reponses.get(q["id"], q["options"][2])
                    idx = q["options"].index(saved) if saved in q["options"] else 2
                    reponses[q["id"]] = st.radio(q["question"], q["options"], index=idx,
                        key=f"radio_{q['id']}", label_visibility="collapsed")

        for filiere in filieres:
            if filiere in GRILLES_FILIERES:
                st.divider()
                st.markdown(f"<div style='font-size:0.68rem;letter-spacing:0.12em;text-transform:uppercase;color:#4d5c72;margin-bottom:1rem'>GRILLE SPÉCIFIQUE — {filiere.upper()}</div>", unsafe_allow_html=True)
                for dim, questions in GRILLES_FILIERES[filiere].items():
                    st.markdown(f"<div style='font-size:0.9rem;font-weight:600;color:#edeae2;margin:1.2rem 0 0.5rem 0'>{dim}</div>", unsafe_allow_html=True)
                    for q in questions:
                        with st.expander(q["question"], expanded=True):
                            st.caption(q["aide"])
                            saved = st.session_state.reponses.get(q["id"], q["options"][2])
                            idx = q["options"].index(saved) if saved in q["options"] else 2
                            reponses[q["id"]] = st.radio(q["question"], q["options"], index=idx,
                                key=f"radio_{q['id']}", label_visibility="collapsed")

        st.markdown("<div style='margin-top:2rem'></div>", unsafe_allow_html=True)
        submitted = st.form_submit_button("Calculer mon score  →", use_container_width=False)

    if submitted:
        st.session_state.reponses = reponses
        scores = {}
        for dim, questions in GRILLE_COMMUNE.items():
            total = sum(q["scores"][q["options"].index(reponses.get(q["id"], q["options"][2]))] for q in questions)
            scores[dim] = round((total / (len(questions) * 5)) * 100)
        for filiere in filieres:
            if filiere in GRILLES_FILIERES:
                for dim, questions in GRILLES_FILIERES[filiere].items():
                    total = sum(q["scores"][q["options"].index(reponses.get(q["id"], q["options"][2]))] for q in questions)
                    scores[dim] = round((total / (len(questions) * 5)) * 100)
        st.session_state.scores = scores
        st.session_state.score_global = round(sum(scores.values()) / len(scores))
        st.session_state.nav_page = "📊  Score & Radar"
        st.rerun()
