import streamlit as st
import plotly.graph_objects as go

def get_risk_label(score):
    if score >= 75: return "CRITIQUE", "#dc2626"
    if score >= 55: return "ÉLEVÉ", "#ea580c"
    if score >= 35: return "MODÉRÉ", "#ca8a04"
    return "FAIBLE", "#16a34a"

def show():
    st.markdown("<h1>Score & Radar de risque</h1>", unsafe_allow_html=True)

    if not st.session_state.scores:
        st.warning("⚠️ Veuillez d'abord compléter l'**Évaluation des risques**.")
        return

    scores = st.session_state.scores
    score_global = st.session_state.get("score_global", 0)
    label, color = get_risk_label(score_global)
    profil = st.session_state.profil

    # ── Score global ──────────────────────────────────────────────────────────
    col1, col2, col3 = st.columns([1, 1, 1])
    with col1:
        st.markdown(f"""
        <div style='background:white; border-radius:14px; padding:1.5rem; text-align:center; border: 2px solid {color}'>
            <div style='font-size:3rem; font-family:DM Serif Display,serif; color:{color}'>{score_global}</div>
            <div style='font-size:0.8rem; color:#6b7280; margin-top:2px'>Score global /100</div>
            <div style='font-size:0.9rem; font-weight:600; color:{color}; margin-top:6px'>RISQUE {label}</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        dim_max = max(scores, key=scores.get)
        s_max = scores[dim_max]
        l_max, c_max = get_risk_label(s_max)
        st.markdown(f"""
        <div style='background:white; border-radius:14px; padding:1.5rem; border-left:4px solid {c_max}'>
            <div style='font-size:0.75rem; color:#6b7280; text-transform:uppercase; letter-spacing:.05em'>Dimension la plus risquée</div>
            <div style='font-size:1rem; font-weight:600; color:#0a0f1e; margin-top:4px'>{dim_max}</div>
            <div style='font-size:1.4rem; font-family:DM Serif Display,serif; color:{c_max}'>{s_max}/100</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        dim_min = min(scores, key=scores.get)
        s_min = scores[dim_min]
        l_min, c_min = get_risk_label(s_min)
        st.markdown(f"""
        <div style='background:white; border-radius:14px; padding:1.5rem; border-left:4px solid {c_min}'>
            <div style='font-size:0.75rem; color:#6b7280; text-transform:uppercase; letter-spacing:.05em'>Dimension la mieux maîtrisée</div>
            <div style='font-size:1rem; font-weight:600; color:#0a0f1e; margin-top:4px'>{dim_min}</div>
            <div style='font-size:1.4rem; font-family:DM Serif Display,serif; color:{c_min}'>{s_min}/100</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    # ── Radar chart ───────────────────────────────────────────────────────────
    dims = list(scores.keys())
    vals = list(scores.values())
    dims_closed = dims + [dims[0]]
    vals_closed = vals + [vals[0]]

    fig = go.Figure()

    # Zone de danger (> 75)
    fig.add_trace(go.Scatterpolar(
        r=[75] * (len(dims) + 1),
        theta=dims_closed,
        fill='toself',
        fillcolor='rgba(220, 38, 38, 0.06)',
        line=dict(color='rgba(220, 38, 38, 0.3)', dash='dot', width=1),
        name='Zone critique',
        hoverinfo='skip'
    ))

    # Score entreprise
    fig.add_trace(go.Scatterpolar(
        r=vals_closed,
        theta=dims_closed,
        fill='toself',
        fillcolor='rgba(37, 99, 235, 0.12)',
        line=dict(color='#2563eb', width=2.5),
        name=profil.get('nom', 'Votre entreprise'),
        marker=dict(size=7, color='#2563eb'),
    ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True, range=[0, 100],
                tickfont=dict(size=10, color='#6b7280'),
                gridcolor='rgba(0,0,0,0.08)',
                linecolor='rgba(0,0,0,0.1)',
            ),
            angularaxis=dict(
                tickfont=dict(size=11, color='#0a0f1e', family='DM Sans'),
                gridcolor='rgba(0,0,0,0.07)',
            ),
            bgcolor='white',
        ),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family='DM Sans', color='#0a0f1e'),
        legend=dict(orientation='h', y=-0.1, font=dict(size=11)),
        margin=dict(t=40, b=60, l=60, r=60),
        height=500,
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    # ── Détail par dimension ──────────────────────────────────────────────────
    st.markdown("### Détail par dimension")
    for dim, score in sorted(scores.items(), key=lambda x: -x[1]):
        label_d, color_d = get_risk_label(score)
        col_a, col_b, col_c = st.columns([3, 1, 1])
        with col_a:
            st.progress(score / 100, text=dim)
        with col_b:
            st.markdown(f"<div style='padding-top:6px; font-size:1.1rem; font-weight:600; color:{color_d}'>{score}/100</div>", unsafe_allow_html=True)
        with col_c:
            st.markdown(f"<div style='padding-top:8px; font-size:0.8rem; font-weight:600; color:{color_d}'>{label_d}</div>", unsafe_allow_html=True)

    st.divider()
    st.info("👉 Consultez les **Recommandations** personnalisées dans le menu.")
