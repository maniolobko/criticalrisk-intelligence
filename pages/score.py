import streamlit as st
import plotly.graph_objects as go
from pages._ui import stepper, step_label, btn_continue

def _rl(s):
    if s >= 75: return "CRITIQUE", "#dc2626"
    if s >= 55: return "ÉLEVÉ",    "#ea580c"
    if s >= 35: return "MODÉRÉ",   "#d4a041"
    return "FAIBLE", "#4a8c5c"

def show():
    stepper(3)
    step_label("3", "SCORE & RADAR DE RISQUE")
    st.markdown("<h1>Votre tableau de bord</h1>", unsafe_allow_html=True)

    if not st.session_state.scores:
        st.warning("Complétez d'abord l'évaluation des risques.")
        btn_continue("← Retour à l'Évaluation", "📋  Évaluation des risques")
        return

    scores = st.session_state.scores
    sg = st.session_state.get("score_global", 0)
    lbl, clr = _rl(sg)
    profil = st.session_state.profil

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown(f"""
        <div style='background:#141927;border:1px solid {clr}40;border-radius:14px;padding:1.5rem;text-align:center'>
            <div style='font-size:3.2rem;font-family:Syne,sans-serif;font-weight:800;color:{clr}'>{sg}</div>
            <div style='font-size:0.65rem;letter-spacing:0.1em;text-transform:uppercase;color:#4d5c72;margin-top:4px'>Score global /100</div>
            <div style='margin-top:10px;display:inline-block;background:{clr}20;color:{clr};
                font-size:0.68rem;font-weight:700;letter-spacing:0.1em;text-transform:uppercase;
                padding:3px 12px;border-radius:20px;border:1px solid {clr}50'>RISQUE {lbl}</div>
        </div>""", unsafe_allow_html=True)
    with col2:
        dm = max(scores, key=scores.get); sm = scores[dm]; lm, cm = _rl(sm)
        st.markdown(f"""
        <div style='background:#141927;border:1px solid rgba(255,255,255,0.07);border-radius:14px;padding:1.5rem'>
            <div style='font-size:0.65rem;letter-spacing:0.1em;text-transform:uppercase;color:#4d5c72'>Dimension la plus risquée</div>
            <div style='font-size:0.9rem;font-weight:600;color:#edeae2;margin-top:8px'>{dm}</div>
            <div style='font-size:1.6rem;font-family:Syne,sans-serif;font-weight:700;color:{cm}'>{sm}/100</div>
        </div>""", unsafe_allow_html=True)
    with col3:
        dn = min(scores, key=scores.get); sn = scores[dn]; ln, cn = _rl(sn)
        st.markdown(f"""
        <div style='background:#141927;border:1px solid rgba(255,255,255,0.07);border-radius:14px;padding:1.5rem'>
            <div style='font-size:0.65rem;letter-spacing:0.1em;text-transform:uppercase;color:#4d5c72'>Dimension la mieux maîtrisée</div>
            <div style='font-size:0.9rem;font-weight:600;color:#edeae2;margin-top:8px'>{dn}</div>
            <div style='font-size:1.6rem;font-family:Syne,sans-serif;font-weight:700;color:{cn}'>{sn}/100</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<div style='margin-top:1.5rem'></div>", unsafe_allow_html=True)
    dims = list(scores.keys()); vals = list(scores.values())
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(r=[75]*(len(dims)+1), theta=dims+[dims[0]], fill='toself',
        fillcolor='rgba(220,38,38,0.05)', line=dict(color='rgba(220,38,38,0.2)', dash='dot', width=1),
        name='Zone critique', hoverinfo='skip'))
    fig.add_trace(go.Scatterpolar(r=vals+[vals[0]], theta=dims+[dims[0]], fill='toself',
        fillcolor='rgba(200,133,58,0.1)', line=dict(color='#c8853a', width=2),
        name=profil.get('nom','Votre entreprise'), marker=dict(size=6, color='#c8853a')))
    fig.update_layout(
        polar=dict(bgcolor='#141927',
            radialaxis=dict(visible=True, range=[0,100], tickfont=dict(size=9, color='#4d5c72'),
                gridcolor='rgba(255,255,255,0.05)', linecolor='rgba(255,255,255,0.05)'),
            angularaxis=dict(tickfont=dict(size=10, color='#7d8fa8', family='Inter'),
                gridcolor='rgba(255,255,255,0.04)')),
        paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family='Inter', color='#edeae2'),
        legend=dict(orientation='h', y=-0.12, font=dict(size=10, color='#7d8fa8')),
        margin=dict(t=40, b=60, l=60, r=60), height=460)
    st.plotly_chart(fig, use_container_width=True)

    st.divider()
    st.markdown("<div style='font-size:0.68rem;letter-spacing:0.12em;text-transform:uppercase;color:#4d5c72;margin-bottom:1rem'>DÉTAIL PAR DIMENSION</div>", unsafe_allow_html=True)
    for dim, s in sorted(scores.items(), key=lambda x: -x[1]):
        ld, cd = _rl(s)
        ca, cb, cc = st.columns([3, 1, 1])
        with ca: st.progress(s/100, text=dim)
        with cb: st.markdown(f"<div style='padding-top:6px;font-size:1rem;font-weight:700;color:{cd}'>{s}/100</div>", unsafe_allow_html=True)
        with cc: st.markdown(f"<div style='padding-top:8px;font-size:0.68rem;font-weight:700;letter-spacing:0.06em;color:{cd}'>{ld}</div>", unsafe_allow_html=True)

    st.markdown("<div style='margin-top:2rem'></div>", unsafe_allow_html=True)
    btn_continue("Voir les Recommandations", "🛡️  Recommandations")
