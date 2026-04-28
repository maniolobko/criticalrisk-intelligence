import streamlit as st


def stepper(current):
    steps = ["Profil", "Évaluation", "Score", "Recommandations", "Rapport"]
    parts = ["<div style='display:flex;align-items:center;gap:0;margin-bottom:2.5rem'>"]
    for i, label in enumerate(steps, 1):
        done   = i < current
        active = i == current
        if active:
            bg, fg, bd, fw, lc = "rgba(200,133,58,0.15)", "#c8853a", "#c8853a", "700", "#c8853a"
        elif done:
            bg, fg, bd, fw, lc = "rgba(90,112,64,0.12)", "#4a6a34", "#4a6a34", "400", "#4a6a34"
        else:
            bg, fg, bd, fw, lc = "rgba(255,255,255,0.04)", "#2d3748", "#2d3748", "400", "#2d3748"
        icon = "✓" if done else str(i)
        circle = (
            f"<div style='width:26px;height:26px;border-radius:50%;background:{bg};"
            f"color:{fg};font-weight:700;font-size:0.75rem;display:flex;align-items:center;"
            f"justify-content:center;border:1.5px solid {bd}'>{icon}</div>"
        )
        text = (
            f"<div style='font-size:0.6rem;color:{lc};margin-top:5px;font-weight:{fw};"
            f"letter-spacing:0.08em;text-transform:uppercase;white-space:nowrap'>{label}</div>"
        )
        parts.append(
            f"<div style='display:flex;flex-direction:column;align-items:center;flex-shrink:0'>"
            f"{circle}{text}</div>"
        )
        if i < len(steps):
            line_c = "#4a6a34" if i < current else "#1a2236"
            parts.append(
                f"<div style='flex:1;height:1px;background:{line_c};"
                f"margin-bottom:18px;min-width:20px'></div>"
            )
    parts.append("</div>")
    st.markdown("".join(parts), unsafe_allow_html=True)


def step_label(num, label):
    st.markdown(
        f"<div style='display:flex;align-items:center;gap:10px;margin-bottom:1rem'>"
        f"<div style='width:24px;height:24px;border-radius:50%;border:1.5px solid #c8853a;"
        f"color:#c8853a;font-size:0.72rem;font-weight:700;display:flex;align-items:center;"
        f"justify-content:center;flex-shrink:0'>{num}</div>"
        f"<span style='font-size:0.68rem;letter-spacing:0.12em;text-transform:uppercase;"
        f"color:#4d5c72;font-weight:500'>{label}</span>"
        f"<div style='flex:1;height:1px;background:rgba(255,255,255,0.07)'></div></div>",
        unsafe_allow_html=True
    )


def btn_continue(label, target_page):
    if st.button(f"{label}  \u2192", use_container_width=False):
        st.session_state.nav_page = target_page
        st.rerun()
