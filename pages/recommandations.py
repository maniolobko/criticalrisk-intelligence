import streamlit as st

RECOMMANDATIONS = {
    "🌍 Géopolitique": {
        "critique": [
            "🚨 Engager immédiatement une cartographie géopolitique des fournisseurs avec un cabinet spécialisé",
            "🚨 Mettre en place une cellule de veille géopolitique dédiée (interne ou externalisée)",
            "🚨 Initier un programme de relocalisation ou de diversification géographique urgente",
        ],
        "élevé": [
            "⚠️ Abonner votre équipe achats à un service de veille géopolitique (ex : Oxford Analytica, GIGA)",
            "⚠️ Cartographier les fournisseurs de niveau 2 et 3 dans les zones à risque",
            "⚠️ Négocier des clauses de force majeure géopolitique dans vos contrats",
        ],
        "modéré": [
            "📋 Intégrer un volet géopolitique dans votre revue annuelle des risques fournisseurs",
            "📋 Former votre équipe achats aux fondamentaux de la géopolitique des matières",
        ],
        "faible": [
            "✅ Maintenir la veille existante et documenter les scénarios de rupture",
        ]
    },
    "📦 Supply Chain": {
        "critique": [
            "🚨 Lancer un programme d'urgence de qualification de fournisseurs alternatifs",
            "🚨 Constituer un stock stratégique de sécurité (objectif : 3 mois minimum)",
            "🚨 Cartographier l'ensemble des single points of failure dans votre chaîne",
        ],
        "élevé": [
            "⚠️ Mettre en place un programme de dual sourcing sur vos 5 matières les plus critiques",
            "⚠️ Définir des niveaux de stock d'alerte et automatiser les réapprovisionnements",
            "⚠️ Développer un BCP (Business Continuity Plan) supply chain formalisé",
        ],
        "modéré": [
            "📋 Réaliser un audit annuel de la robustesse de votre supply chain",
            "📋 Engager des discussions avec 1–2 fournisseurs alternatifs pour chaque matière clé",
        ],
        "faible": [
            "✅ Documenter et maintenir à jour votre cartographie fournisseurs",
        ]
    },
    "💰 Prix & Volatilité": {
        "critique": [
            "🚨 Engager immédiatement un conseil en gestion des risques de prix (commodities)",
            "🚨 Mettre en place des instruments de couverture sur vos matières les plus exposées",
            "🚨 Revoir vos contrats clients pour inclure des clauses de révision prix automatiques",
        ],
        "élevé": [
            "⚠️ Négocier des contrats long terme avec indexation prix sur au moins 50% de vos volumes",
            "⚠️ Modéliser l'impact d'une hausse de 30–50% des matières sur votre compte de résultat",
            "⚠️ Explorer les mécanismes de couverture adaptés à votre taille (forwards, options)",
        ],
        "modéré": [
            "📋 Intégrer un stress test prix dans votre budget annuel",
            "📋 Négocier des clauses de révision annuelle dans vos contrats fournisseurs",
        ],
        "faible": [
            "✅ Maintenir le suivi des indices de prix de vos matières critiques",
        ]
    },
    "♻️ Substituabilité": {
        "critique": [
            "🚨 Lancer un programme R&D d'urgence sur la substitution de vos matières critiques",
            "🚨 Rejoindre un consortium de recherche sectoriel sur les matériaux alternatifs",
            "🚨 Évaluer immédiatement les filières de recyclage disponibles pour vos matières",
        ],
        "élevé": [
            "⚠️ Allouer 2–5% de votre R&D à la substitution de matières critiques",
            "⚠️ Cartographier les substituts disponibles et initier des tests de qualification",
            "⚠️ Explorer les partenariats avec des startups deeptech en matériaux alternatifs",
        ],
        "modéré": [
            "📋 Intégrer la substituabilité comme critère dans vos achats stratégiques",
            "📋 Réaliser une veille technologique semestrielle sur les matériaux alternatifs",
        ],
        "faible": [
            "✅ Documenter les substituts disponibles et leurs conditions de déploiement",
        ]
    },
    "⚖️ Réglementaire": {
        "critique": [
            "🚨 Engager immédiatement un cabinet spécialisé en compliance matières critiques",
            "🚨 Réaliser un audit de conformité REACH/CSRD/Devoir de vigilance en urgence",
            "🚨 Mettre en place un système de traçabilité documentée de l'origine des matières",
        ],
        "élevé": [
            "⚠️ Nommer un responsable conformité réglementaire matières",
            "⚠️ Déployer un outil de traçabilité fournisseurs (EcoVadis, Sedex ou équivalent)",
            "⚠️ Former vos équipes achats et juridiques aux évolutions réglementaires UE",
        ],
        "modéré": [
            "📋 Réaliser une cartographie annuelle des obligations réglementaires applicables",
            "📋 Intégrer des clauses de conformité ESG dans vos contrats fournisseurs",
        ],
        "faible": [
            "✅ Maintenir une veille réglementaire et documenter votre conformité",
        ]
    },
}

RECO_FILIERES = {
    "🔩 Spécifique — Métaux": {
        "critique": ["🚨 Rejoindre l'initiative AIMAC ou équivalent de stockage stratégique mutualisé", "🚨 Développer une stratégie Urban Mining sur vos produits en fin de vie"],
        "élevé":   ["⚠️ Cartographier vos besoins en terres rares sur 5 ans et anticiper les tensions"],
        "modéré":  ["📋 Intégrer le recyclage des métaux critiques dans votre politique RSE"],
        "faible":  ["✅ Suivre les publications de la Commission européenne sur les Critical Raw Materials"]
    },
    "🌾 Spécifique — Agroalimentaire": {
        "critique": ["🚨 Sécuriser des contrats long terme sur vos intrants agricoles stratégiques", "🚨 Engager votre mise en conformité EUDR immédiatement"],
        "élevé":   ["⚠️ Diversifier géographiquement vos zones de sourcing agricole"],
        "modéré":  ["📋 Intégrer les risques climatiques dans votre plan de continuité"],
        "faible":  ["✅ Maintenir la veille sur les réglementations EUDR et déforestation"]
    },
    "🏗️ Spécifique — Construction": {
        "critique": ["🚨 Engager une substitution active par des matériaux biosourcés/recyclés", "🚨 Sécuriser vos approvisionnements en acier et cuivre via des contrats LT"],
        "élevé":   ["⚠️ Développer des partenariats avec des filières matériaux locales"],
        "modéré":  ["📋 Intégrer des critères de circularité dans vos appels d'offres"],
        "faible":  ["✅ Suivre les indices de prix des matériaux de construction"]
    },
    "🧵 Spécifique — Textile": {
        "critique": ["🚨 Audit immédiat de traçabilité fibres pour conformité UFLPA", "🚨 Plan de diversification géographique du sourcing fibres"],
        "élevé":   ["⚠️ Accélérer l'intégration de fibres recyclées dans votre gamme"],
        "modéré":  ["📋 Former vos équipes aux enjeux du travail forcé dans les chaînes textiles"],
        "faible":  ["✅ Maintenir la documentation de traçabilité fibres"]
    },
    "⚙️ Spécifique — Machines industrielles": {
        "critique": ["🚨 Constituer un stock de composants critiques pour 6–12 mois", "🚨 Engager une qualification de sources européennes pour les composants clés"],
        "élevé":   ["⚠️ Revoir la conception de vos machines pour réduire les dépendances mono-source"],
        "modéré":  ["📋 Mettre en place un tableau de bord de disponibilité composants"],
        "faible":  ["✅ Suivre les alertes pénuries semi-conducteurs (SEMI, SIA)"]
    },
    "🔌 Spécifique — Électronique": {
        "critique": ["🚨 Plan de dual sourcing urgente sur les semi-conducteurs critiques", "🚨 Évaluer la faisabilité d'un sourcing européen dans le cadre du Chips Act"],
        "élevé":   ["⚠️ Anticiper les exigences ESPR sur l'écoconception dès maintenant"],
        "modéré":  ["📋 Cartographier votre dépendance TSMC/Samsung par référence produit"],
        "faible":  ["✅ Suivre les actualités du Chips Act européen"]
    },
}


from pages._ui import stepper, step_label, btn_continue


def get_level(score):
    if score >= 75: return "critique"
    if score >= 55: return "élevé"
    if score >= 35: return "modéré"
    return "faible"


def show():
    import streamlit as st
    stepper(4)
    step_label("4", "RECOMMANDATIONS DE MITIGATION")
    st.markdown("<h1>Plan d'action personnalisé</h1>", unsafe_allow_html=True)

    if not st.session_state.scores:
        st.warning("Complétez d'abord l'évaluation des risques.")
        btn_continue("← Retour à l'Évaluation", "📋  Évaluation des risques")
        return

    scores = st.session_state.scores
    profil = st.session_state.profil
    sg = st.session_state.get("score_global", 0)

    def _rl(s):
        if s >= 75: return "CRITIQUE", "#dc2626"
        if s >= 55: return "ÉLEVÉ",    "#ea580c"
        if s >= 35: return "MODÉRÉ",   "#d4a041"
        return "FAIBLE", "#4a8c5c"

    lbl, clr = _rl(sg)
    st.markdown(f"""
    <div style='background:#141927;border:1px solid rgba(255,255,255,0.07);border-radius:12px;
        padding:1rem 1.4rem;margin-bottom:1.5rem;display:flex;justify-content:space-between;align-items:center'>
        <span style='color:#edeae2;font-weight:500'>{profil.get("nom","votre entreprise")}</span>
        <span style='background:{clr}20;color:{clr};font-size:0.72rem;font-weight:700;
            letter-spacing:0.08em;padding:3px 12px;border-radius:20px;border:1px solid {clr}40'>{sg}/100 — RISQUE {lbl}</span>
    </div>
    """, unsafe_allow_html=True)

    sorted_scores = sorted(scores.items(), key=lambda x: -x[1])

    for dim, score in sorted_scores:
        level = get_level(score)
        label_map = {
            "critique": ("CRITIQUE","#dc2626"), "élevé": ("ÉLEVÉ","#ea580c"),
            "modéré": ("MODÉRÉ","#d4a041"),     "faible": ("FAIBLE","#4a8c5c"),
        }
        label, color = label_map[level]
        with st.expander(f"{dim}  ·  {score}/100  ·  {label}", expanded=(score >= 55)):
            reco_source = RECOMMANDATIONS if dim in RECOMMANDATIONS else RECO_FILIERES
            recos = reco_source.get(dim, {}).get(level, [])
            if not recos:
                st.markdown("<span style='color:#4d5c72'>Aucune recommandation spécifique pour ce niveau.</span>", unsafe_allow_html=True)
            else:
                for r in recos:
                    st.markdown(f"<div style='color:#7d8fa8;padding:3px 0'>— {r}</div>", unsafe_allow_html=True)

    st.divider()
    st.markdown("<div style='font-size:0.68rem;letter-spacing:0.12em;text-transform:uppercase;color:#4d5c72;margin-bottom:1rem'>CHECKLIST DEEPTECH BPIFRANCE</div>", unsafe_allow_html=True)
    checklist_items = [
        ("Cartographie des matières critiques", "Listez les matières, leur origine, et leur rôle dans l'innovation"),
        ("Démarche de substituabilité et R&D", "Décrivez vos travaux sur les alternatives ou la réduction d'usage"),
        ("Partenariats recherche publique", "Labo, IRT, carnot, chaire industrielle"),
        ("Propriété intellectuelle", "Brevets sur procédés, formulations, substituts"),
        ("Plan de gestion des risques supply chain", "Document formalisé, aligné ISO 28000"),
        ("Bilan carbone et circularité", "Intégration taxonomie UE et critères ESG"),
    ]
    for title, desc in checklist_items:
        c1, c2 = st.columns([0.05, 0.95])
        with c1:
            st.checkbox("", key=f"chk_{title[:12]}")
        with c2:
            st.markdown(f"<div style='padding-top:2px'><span style='color:#edeae2;font-size:0.85rem;font-weight:500'>{title}</span><br><span style='color:#4d5c72;font-size:0.75rem'>{desc}</span></div>", unsafe_allow_html=True)

    st.markdown("<div style='margin-top:2rem'></div>", unsafe_allow_html=True)
    btn_continue("Générer le Rapport PDF", "📄  Rapport PDF")
