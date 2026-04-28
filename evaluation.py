import streamlit as st
from pages.grille import GRILLE_COMMUNE, GRILLES_FILIERES

def show():
    st.markdown("<h1>Évaluation des risques</h1>", unsafe_allow_html=True)

    if not st.session_state.profil:
        st.warning("⚠️ Veuillez d'abord renseigner votre **Profil entreprise**.")
        return

    profil = st.session_state.profil
    filieres = profil.get("filieres", [])

    st.markdown(f"""
    <div style='background:white; border-radius:10px; padding:1rem 1.5rem; border-left:4px solid #2563eb; margin-bottom:1.5rem'>
        <b>{profil.get('nom','')}</b> · {profil.get('taille','')} · Filières : {', '.join(filieres)}
    </div>
    """, unsafe_allow_html=True)

    with st.form("evaluation_form"):

        reponses = {}

        # ── Grille commune ────────────────────────────────────────────────
        st.markdown("## Grille commune — 5 dimensions")
        st.caption("Ces questions s'appliquent à toutes les entreprises, quelle que soit la filière.")

        for dim, questions in GRILLE_COMMUNE.items():
            st.markdown(f"### {dim}")
            for q in questions:
                with st.expander(q["question"], expanded=True):
                    st.caption(f"💡 {q['aide']}")
                    saved = st.session_state.reponses.get(q["id"], q["options"][2])
                    idx = q["options"].index(saved) if saved in q["options"] else 2
                    reponses[q["id"]] = st.radio(
                        q["question"],
                        q["options"],
                        index=idx,
                        key=f"radio_{q['id']}",
                        label_visibility="collapsed"
                    )

        # ── Grilles filières ──────────────────────────────────────────────
        for filiere in filieres:
            if filiere in GRILLES_FILIERES:
                st.divider()
                st.markdown(f"## Grille spécifique — {filiere}")
                st.caption("Questions complémentaires adaptées à votre secteur d'activité.")

                for dim, questions in GRILLES_FILIERES[filiere].items():
                    st.markdown(f"### {dim}")
                    for q in questions:
                        with st.expander(q["question"], expanded=True):
                            st.caption(f"💡 {q['aide']}")
                            saved = st.session_state.reponses.get(q["id"], q["options"][2])
                            idx = q["options"].index(saved) if saved in q["options"] else 2
                            reponses[q["id"]] = st.radio(
                                q["question"],
                                q["options"],
                                index=idx,
                                key=f"radio_{q['id']}",
                                label_visibility="collapsed"
                            )

        st.divider()
        submitted = st.form_submit_button("📊  Calculer mon score de risque", use_container_width=True)

    if submitted:
        # Calcul des scores
        st.session_state.reponses = reponses
        scores = {}

        # Scores grille commune
        for dim, questions in GRILLE_COMMUNE.items():
            total = 0
            for q in questions:
                idx = q["options"].index(reponses.get(q["id"], q["options"][2]))
                total += q["scores"][idx]
            scores[dim] = round((total / (len(questions) * 5)) * 100)

        # Scores filières
        for filiere in filieres:
            if filiere in GRILLES_FILIERES:
                for dim, questions in GRILLES_FILIERES[filiere].items():
                    total = 0
                    for q in questions:
                        idx = q["options"].index(reponses.get(q["id"], q["options"][2]))
                        total += q["scores"][idx]
                    scores[dim] = round((total / (len(questions) * 5)) * 100)

        st.session_state.scores = scores
        score_global = round(sum(scores.values()) / len(scores))
        st.session_state.score_global = score_global

        st.success(f"✅ Évaluation complète — Score global : **{score_global}/100**")
        st.info("👉 Consultez votre **Score & Radar** dans le menu.")
