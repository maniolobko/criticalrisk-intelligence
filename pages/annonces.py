import streamlit as st
from datetime import date

# ── Palette types ─────────────────────────────────────────────────────────────
TYPES = {
    "Offre":       {"color": "#c8853a", "bg": "#c8853a", "icon": "📤", "label": "OFFRE"},
    "Demande":     {"color": "#3a7fc8", "bg": "#3a7fc8", "icon": "📥", "label": "DEMANDE"},
    "Alerte":      {"color": "#dc2626", "bg": "#dc2626", "icon": "🚨", "label": "ALERTE"},
    "Partenariat": {"color": "#16a34a", "bg": "#16a34a", "icon": "🤝", "label": "PARTENARIAT"},
}

TYPE_ORDER = ["Alerte", "Offre", "Demande", "Partenariat"]

# ── Annonces de démonstration ─────────────────────────────────────────────────
DEMO_ANNONCES = {
    "⬡ Métaux rares": [
        {
            "type": "Offre",
            "titre": "Stock cobalt sulfate — 12 t disponibles",
            "desc": "Lot disponible immédiatement. Certificat origine DRC. Documents LME fournis. Livraison possible toute l'Europe.",
            "entreprise": "Minerex Distribution",
            "lieu": "Anvers, Belgique",
            "tags": ["cobalt", "sulfate", "DRC", "LME"],
            "date": "27/04/2026",
            "contact": "commercial@minerex.eu",
            "quantite": "12 t",
        },
        {
            "type": "Demande",
            "titre": "Recherche fournisseur lithium carbonate — contrat LT",
            "desc": "PME batteries cherche fournisseur qualifié pour approvisionnement récurrent. Volume : 80 t/an. Exigence REACH + traçabilité mine.",
            "entreprise": "BattCell Technologies",
            "lieu": "Lyon, France",
            "tags": ["lithium", "carbonate", "LT", "batteries"],
            "date": "25/04/2026",
            "contact": "achats@battcell.fr",
            "quantite": "80 t/an",
        },
        {
            "type": "Alerte",
            "titre": "Restrictions export terres rares — Chine, Mai 2026",
            "desc": "Restrictions export annoncées par la Chine sur 7 éléments de terres rares (Nd, Dy, Tb). Impact estimé livraisons -30% Q2 2026.",
            "entreprise": "CriticalRisk Veille",
            "lieu": "Marché mondial",
            "tags": ["terres rares", "Chine", "pénurie", "Q2-2026"],
            "date": "28/04/2026",
            "contact": "veille@criticalrisk.io",
            "quantite": "⚠ Urgent",
        },
        {
            "type": "Partenariat",
            "titre": "Consortium Urban Mining — recherche membres fondateurs",
            "desc": "Initiative de recyclage de métaux critiques issus de déchets électroniques. 3 membres déjà engagés. Recherche industriels du secteur.",
            "entreprise": "GreenMetal Alliance",
            "lieu": "Paris, France",
            "tags": ["recyclage", "urban mining", "DEEE"],
            "date": "22/04/2026",
            "contact": "contact@greenmetalalliance.fr",
            "quantite": "Ouvert",
        },
        {
            "type": "Offre",
            "titre": "Cuivre cathode Grade A — 50 t spot",
            "desc": "Disponibilité immédiate. Prix LME - 1,2%. Incoterm CIF Rotterdam ou FCA Marseille selon volume.",
            "entreprise": "Commodex Trading",
            "lieu": "Rotterdam, Pays-Bas",
            "tags": ["cuivre", "cathode", "spot", "LME"],
            "date": "26/04/2026",
            "contact": "spot@commodex.nl",
            "quantite": "50 t",
        },
    ],
    "🌾 Agroalimentaire": [
        {
            "type": "Offre",
            "titre": "Soja non-OGM certifié EUDR — origine Brésil",
            "desc": "Lot 500 t. Traçabilité géolocalisée parcelle. Documentation déforestation fournie. Conforme règlement UE 2023/1115.",
            "entreprise": "AgroTrace Brasil",
            "lieu": "Bordeaux, France",
            "tags": ["soja", "EUDR", "non-OGM", "Brésil"],
            "date": "26/04/2026",
            "contact": "export@agrotrace.com.br",
            "quantite": "500 t",
        },
        {
            "type": "Demande",
            "titre": "Sourcing blé dur — alternatives Mer Noire urgentes",
            "desc": "Meunerie industrielle cherche fournisseurs alternatifs suite aux tensions Mer Noire. Volume 2 000 t/mois. Origine Canada, Kazakhstan ou Maghreb acceptée.",
            "entreprise": "Minoteries du Sud",
            "lieu": "Marseille, France",
            "tags": ["blé dur", "Mer Noire", "substitution", "urgent"],
            "date": "24/04/2026",
            "contact": "achats@minoteries-sud.fr",
            "quantite": "2 000 t/mois",
        },
        {
            "type": "Alerte",
            "titre": "Sécheresse Argentine — impact cours soja & maïs",
            "desc": "La Niña confirmée Q3 2026. Prévision récolte Argentine -18%. Hausse probable des prix spot +12-20% d'ici juillet.",
            "entreprise": "CriticalRisk Veille",
            "lieu": "Amérique du Sud",
            "tags": ["sécheresse", "Argentine", "soja", "maïs"],
            "date": "27/04/2026",
            "contact": "veille@criticalrisk.io",
            "quantite": "⚠ Urgent",
        },
        {
            "type": "Partenariat",
            "titre": "Plateforme traçabilité EUDR — co-développeurs",
            "desc": "Startup agritech développe solution SaaS de conformité EUDR. Recherche partenaires industriels pour phase pilote. Accès gratuit 12 mois.",
            "entreprise": "ForestTrack SAS",
            "lieu": "Paris, France",
            "tags": ["EUDR", "traçabilité", "SaaS", "pilote"],
            "date": "20/04/2026",
            "contact": "partnerships@foresttrack.io",
            "quantite": "Ouvert",
        },
        {
            "type": "Offre",
            "titre": "Engrais NPK production européenne — 200 t Q3 2026",
            "desc": "Réduction dépendance Russie/Biélorussie. Livraison vrac ou big-bag. Conditions compétitives sur contrat annuel.",
            "entreprise": "EuroFert Industries",
            "lieu": "Rouen, France",
            "tags": ["engrais", "NPK", "Europe"],
            "date": "23/04/2026",
            "contact": "ventes@eurofert.fr",
            "quantite": "200 t",
        },
    ],
    "🏗️ Construction": [
        {
            "type": "Offre",
            "titre": "Acier HLE S460 — lot dégagement 800 t",
            "desc": "Annulation commande client. Profils IPE/HEA disponibles. Prix -15% marché. Enlèvement rapide souhaité.",
            "entreprise": "SteelStock Iberia",
            "lieu": "Barcelone, Espagne",
            "tags": ["acier", "HLE", "S460", "dégagement"],
            "date": "25/04/2026",
            "contact": "stocks@steelstock.es",
            "quantite": "800 t",
        },
        {
            "type": "Demande",
            "titre": "Aluminium recyclé extrusion — 400 t/an",
            "desc": "Fabricant fenêtres cherche lingots aluminium secondaire (>85% recyclé) pour production 2027. Certification ISO 14067 requise.",
            "entreprise": "AlumFenêtre Pro",
            "lieu": "Nantes, France",
            "tags": ["aluminium", "recyclé", "extrusion", "ISO14067"],
            "date": "22/04/2026",
            "contact": "achats@alumfenetre.fr",
            "quantite": "400 t/an",
        },
        {
            "type": "Alerte",
            "titre": "Pénurie ciment Portland — PACA été 2026",
            "desc": "Fermeture temporaire cimenterie de Marseille (maintenance). Capacité régionale -30% juin-août. Anticipez vos commandes.",
            "entreprise": "FNTP PACA",
            "lieu": "Provence-Alpes-Côte d'Azur",
            "tags": ["ciment", "Portland", "PACA", "pénurie"],
            "date": "26/04/2026",
            "contact": "alerte@fntp-paca.fr",
            "quantite": "⚠ Urgent",
        },
        {
            "type": "Partenariat",
            "titre": "Filière matériaux biosourcés — appel à partenaires",
            "desc": "Cluster construction durable cherche industriels pour expérimentation béton chanvre + ossature bois. Subvention ADEME possible.",
            "entreprise": "BioConstruct France",
            "lieu": "Grenoble, France",
            "tags": ["biosourcé", "chanvre", "bois", "ADEME"],
            "date": "18/04/2026",
            "contact": "cluster@bioconstruct.fr",
            "quantite": "5 partenaires max",
        },
        {
            "type": "Offre",
            "titre": "Cuivre tube — 30 t livraison immédiate",
            "desc": "Tube cuivre écroui Ø12-54mm. Stock France. Certification CE + DOP fournis. Tarif dégressif dès 5 t.",
            "entreprise": "CuivreTech Distribution",
            "lieu": "Lille, France",
            "tags": ["cuivre", "tube", "plomberie", "stock"],
            "date": "24/04/2026",
            "contact": "ventes@cuivretech.fr",
            "quantite": "30 t",
        },
    ],
    "🧵 Textile": [
        {
            "type": "Offre",
            "titre": "Coton bio GOTS — 60 t origine Inde",
            "desc": "Certificat GOTS valide 2026. Traçabilité complète depuis la ferme. Filé 30/1 et 40/1. Livraison CIF Le Havre.",
            "entreprise": "OrganicCotton India",
            "lieu": "Le Havre, France",
            "tags": ["coton", "bio", "GOTS", "Inde"],
            "date": "25/04/2026",
            "contact": "export@organiccotton.in",
            "quantite": "60 t",
        },
        {
            "type": "Demande",
            "titre": "Cabinet audit fournisseur Xinjiang — UFLPA",
            "desc": "Marque mode cherche prestataire pour audit traçabilité coton conforme UFLPA. Budget 25-40 k€. Expérience Chine requise.",
            "entreprise": "FashionGroup SAS",
            "lieu": "Paris, France",
            "tags": ["Xinjiang", "UFLPA", "audit", "traçabilité"],
            "date": "23/04/2026",
            "contact": "compliance@fashiongroup.fr",
            "quantite": "Budget 25-40 k€",
        },
        {
            "type": "Alerte",
            "titre": "UFLPA — 4 nouvelles entités listées avril 2026",
            "desc": "CBP a ajouté 4 nouvelles entités à la liste UFLPA (coton et polyester Xinjiang). Vérifiez vos fournisseurs de rang 2 et 3.",
            "entreprise": "CriticalRisk Veille",
            "lieu": "Marché mondial",
            "tags": ["UFLPA", "Xinjiang", "CBP", "liste"],
            "date": "28/04/2026",
            "contact": "veille@criticalrisk.io",
            "quantite": "⚠ Urgent",
        },
        {
            "type": "Partenariat",
            "titre": "Recyclage polyester post-conso — pilote boucle fermée",
            "desc": "Consortium recyclage cherche marques partenaires pour collecte et recyclage boucle fermée polyester. Volume minimal 10 t/mois.",
            "entreprise": "RefibreTech",
            "lieu": "Roubaix, France",
            "tags": ["polyester", "recyclage", "boucle fermée"],
            "date": "19/04/2026",
            "contact": "contact@refibretech.fr",
            "quantite": "10 t/mois min.",
        },
        {
            "type": "Offre",
            "titre": "Lin teillé français récolte 2025 — disponible",
            "desc": "Lin teillé certifié European Flax. Qualité longue fibre. Origine Normandie. Idéal substitution fibres importées.",
            "entreprise": "Coop. Lin de Normandie",
            "lieu": "Rouen, France",
            "tags": ["lin", "European Flax", "France"],
            "date": "21/04/2026",
            "contact": "commercial@lin-normandie.fr",
            "quantite": "Sur devis",
        },
    ],
    "⚙️ Machines industrielles": [
        {
            "type": "Offre",
            "titre": "Composants électroniques industriels — 2 M€ stock",
            "desc": "Liquidation : résistances, condensateurs, relais, variateurs. Références cataloguées. Prix -40% neuf. Origine Europe.",
            "entreprise": "ElectroStock France",
            "lieu": "Villepinte, France",
            "tags": ["composants", "stock", "passifs", "variateurs"],
            "date": "26/04/2026",
            "contact": "stock@electrostock.fr",
            "quantite": "Stock 2 M€",
        },
        {
            "type": "Demande",
            "titre": "Sourceur IGBT 1200V/150A — livraison rapide",
            "desc": "Fabricant machines cherche sourceur qualifié pour IGBT 1200V/150A (refs Infineon, Fuji). Délais constructeur >52 sem. Cherche alternatives.",
            "entreprise": "MotionDrive Industries",
            "lieu": "Grenoble, France",
            "tags": ["IGBT", "semi-conducteurs", "Infineon", "pénurie"],
            "date": "24/04/2026",
            "contact": "achats@motiondrive.fr",
            "quantite": "500 pièces",
        },
        {
            "type": "Alerte",
            "titre": "Délais TSMC 28nm dépassent 65 sem. — Q2 2026",
            "desc": "TSMC confirme délais 28nm au-dessus de 65 sem. jusqu'à fin 2026. Impact direct MCO équipements CNC et automates.",
            "entreprise": "CriticalRisk Veille",
            "lieu": "Marché mondial",
            "tags": ["TSMC", "28nm", "délais", "CNC"],
            "date": "27/04/2026",
            "contact": "veille@criticalrisk.io",
            "quantite": "⚠ Urgent",
        },
        {
            "type": "Partenariat",
            "titre": "Consortium MCO longue durée — redesign to spare",
            "desc": "Initiative de re-conception composants obsolètes pour maintien en condition opérationnelle. Cherche OEM et équipementiers partenaires.",
            "entreprise": "Obsolescence Solutions",
            "lieu": "Toulouse, France",
            "tags": ["MCO", "obsolescence", "redesign", "DMSMS"],
            "date": "17/04/2026",
            "contact": "partenariats@obsolescence-solutions.fr",
            "quantite": "Ouvert",
        },
        {
            "type": "Offre",
            "titre": "Roulements industriels SKF/NSK — lot 800 réf.",
            "desc": "Distributeur propose lot multi-références (billes, rouleaux, butées). Origine Europe garantie. Livraison J+2 France.",
            "entreprise": "RoulementPro",
            "lieu": "Lyon, France",
            "tags": ["roulements", "SKF", "NSK", "mécanique"],
            "date": "23/04/2026",
            "contact": "ventes@roulementpro.fr",
            "quantite": "800 réf.",
        },
    ],
    "🔌 Électronique": [
        {
            "type": "Offre",
            "titre": "Capacité PCB assemblés — 50 000 cartes/mois",
            "desc": "EMS européen offre capacité CMS disponible dès juin 2026. IPC Class 2 & 3. Certifié ISO 9001 + IATF 16949.",
            "entreprise": "EuroPCB Assembly",
            "lieu": "Brest, France",
            "tags": ["PCB", "CMS", "EMS", "assemblage"],
            "date": "25/04/2026",
            "contact": "commercial@europcb.fr",
            "quantite": "50 000 cartes/mois",
        },
        {
            "type": "Demande",
            "titre": "Alternative MCU STM32F4 — compatible pinout urgent",
            "desc": "Série produits bloquée suite pénurie STM32F4. Cherche référence compatible pinout (Renesas, NXP, GigaDevice). Validation rapide possible.",
            "entreprise": "Nexio Electronics",
            "lieu": "Sophia-Antipolis, France",
            "tags": ["STM32", "MCU", "pénurie", "alternative"],
            "date": "26/04/2026",
            "contact": "r&d@nexio-electronics.fr",
            "quantite": "10 000 pièces",
        },
        {
            "type": "Alerte",
            "titre": "ESPR écoconception — passeport numérique dès 2027",
            "desc": "Le règlement ESPR impose passeport numérique produit dès 2027 pour l'électronique. Anticipez l'intégration DPP dans votre SI.",
            "entreprise": "CriticalRisk Veille",
            "lieu": "Union Européenne",
            "tags": ["ESPR", "DPP", "écoconception", "2027"],
            "date": "28/04/2026",
            "contact": "veille@criticalrisk.io",
            "quantite": "⚠ Urgent",
        },
        {
            "type": "Partenariat",
            "titre": "Chips Act — groupement PME appel à projets",
            "desc": "Groupement PME électronique constitué pour répondre à l'appel à projets Chips Act UE. Recherche 2-3 partenaires (conception, test, packaging).",
            "entreprise": "FrenchChips Initiative",
            "lieu": "Paris, France",
            "tags": ["Chips Act", "PIIEC", "PME", "semi-conducteurs"],
            "date": "20/04/2026",
            "contact": "groupement@frenchchips.fr",
            "quantite": "3 partenaires max",
        },
        {
            "type": "Offre",
            "titre": "MLCC Samsung surplus fab — 0402/0603 réf. multiples",
            "desc": "Stock condensateurs MLCC Samsung série CL. Certificat CoC fourni. Min. commande 50k pièces/référence.",
            "entreprise": "AsiaComponents EU",
            "lieu": "Amsterdam, Pays-Bas",
            "tags": ["MLCC", "Samsung", "passifs", "0402"],
            "date": "22/04/2026",
            "contact": "sales@asiacomponents.eu",
            "quantite": "50 k pièces min.",
        },
    ],
}

FILIERES_LABELS = list(DEMO_ANNONCES.keys())


# ── Composant carte style LBC ─────────────────────────────────────────────────
def _lbc_card(a):
    cfg = TYPES[a["type"]]
    tags_html = "".join(
        f"<span style='font-size:0.67rem;padding:2px 7px;border-radius:20px;"
        f"background:rgba(255,255,255,0.04);color:#5d6e84;"
        f"border:1px solid rgba(255,255,255,0.07);margin-right:4px;white-space:nowrap'>{t}</span>"
        for t in a.get("tags", [])[:4]
    )
    is_alert = a["type"] == "Alerte"
    card_border = f"1px solid rgba(220,38,38,0.35)" if is_alert else "1px solid rgba(255,255,255,0.07)"

    return f"""
    <div style='
        display:flex;align-items:stretch;
        background:#141927;
        border:{card_border};
        border-radius:12px;
        margin-bottom:10px;
        overflow:hidden;
        transition:border-color .2s;
    '>
      <!-- Bande couleur gauche -->
      <div style='
          width:7px;min-width:7px;
          background:{cfg["color"]};
          border-radius:12px 0 0 12px;
          flex-shrink:0;
      '></div>

      <!-- Icône catégorie -->
      <div style='
          width:56px;min-width:56px;
          display:flex;align-items:center;justify-content:center;
          font-size:1.5rem;
          background:rgba(255,255,255,0.02);
          flex-shrink:0;
      '>{cfg["icon"]}</div>

      <!-- Contenu principal -->
      <div style='flex:1;padding:0.75rem 1rem 0.65rem;min-width:0'>
          <!-- Ligne haut : badge + quantité -->
          <div style='display:flex;align-items:center;gap:8px;margin-bottom:4px;flex-wrap:wrap'>
              <span style='
                  font-size:0.62rem;font-weight:800;letter-spacing:0.08em;
                  padding:2px 9px;border-radius:4px;
                  background:{cfg["color"]};color:#0d1117;
              '>{cfg["label"]}</span>
              <span style='font-size:0.78rem;font-weight:700;color:{cfg["color"]}'>{a["quantite"]}</span>
          </div>

          <!-- Titre -->
          <div style='
              font-weight:600;color:#edeae2;
              font-size:0.93rem;line-height:1.3;margin-bottom:4px;
          '>{a["titre"]}</div>

          <!-- Description courte -->
          <div style='
              color:#7d8fa8;font-size:0.79rem;line-height:1.45;
              margin-bottom:6px;
              display:-webkit-box;-webkit-line-clamp:2;
              -webkit-box-orient:vertical;overflow:hidden;
          '>{a["desc"]}</div>

          <!-- Tags -->
          <div style='margin-bottom:6px;display:flex;flex-wrap:wrap;gap:3px'>{tags_html}</div>

          <!-- Ligne bas : entreprise + lieu + date -->
          <div style='display:flex;align-items:center;gap:12px;flex-wrap:wrap'>
              <span style='font-size:0.72rem;color:#4d5c72;font-weight:500'>🏢 {a["entreprise"]}</span>
              <span style='font-size:0.72rem;color:#4d5c72'>📍 {a["lieu"]}</span>
              <span style='font-size:0.72rem;color:#3a4a5c;margin-left:auto'>{a["date"]}</span>
          </div>
      </div>

      <!-- Bouton contact -->
      <div style='
          display:flex;align-items:center;justify-content:center;
          padding:0 1rem;flex-shrink:0;
      '>
          <a href='mailto:{a["contact"]}' style='
              display:block;
              background:{cfg["color"]};
              color:#0d1117;
              font-size:0.72rem;font-weight:700;letter-spacing:0.05em;
              padding:6px 12px;border-radius:8px;
              text-decoration:none;white-space:nowrap;
          '>Contacter</a>
      </div>
    </div>"""


def show():
    st.markdown("<h1>Annonces marché</h1>", unsafe_allow_html=True)
    st.markdown(
        "<p style='color:#7d8fa8;margin-top:-0.4rem;margin-bottom:1.2rem'>"
        "Offres, demandes, alertes et partenariats par filière — mis à jour en continu.</p>",
        unsafe_allow_html=True,
    )

    # ── Init session ──────────────────────────────────────────────────────────
    if "annonces_custom" not in st.session_state:
        st.session_state.annonces_custom = {k: [] for k in FILIERES_LABELS}

    # ── Barre de recherche + filtre + bouton publier ──────────────────────────
    col_s, col_t, col_btn = st.columns([3, 2, 1.4])
    with col_s:
        filtre_recherche = st.text_input(
            "Recherche",
            placeholder="🔍  Mot-clé, matière, entreprise…",
            label_visibility="collapsed",
        )
    with col_t:
        filtre_type = st.multiselect(
            "Type",
            list(TYPES.keys()),
            default=list(TYPES.keys()),
            label_visibility="collapsed",
            placeholder="Tous les types",
        )
    with col_btn:
        if st.button("＋  Déposer", use_container_width=True):
            st.session_state["_show_form"] = not st.session_state.get("_show_form", False)

    # ── Formulaire déposer une annonce ────────────────────────────────────────
    if st.session_state.get("_show_form", False):
        st.markdown(
            "<div style='background:#141927;border:1px solid rgba(200,133,58,0.25);"
            "border-radius:14px;padding:1.2rem 1.5rem;margin:0.6rem 0 1.2rem 0'>",
            unsafe_allow_html=True,
        )
        st.markdown("**Déposer une annonce**")
        with st.form("form_annonce", clear_on_submit=True):
            r1c1, r1c2 = st.columns(2)
            with r1c1:
                f_type     = st.selectbox("Type *", list(TYPES.keys()))
                f_filiere  = st.selectbox("Filière *", FILIERES_LABELS)
            with r1c2:
                f_entreprise = st.text_input("Entreprise *", placeholder="Acme Industries")
                f_lieu       = st.text_input("Localisation", placeholder="Paris, France")

            f_titre    = st.text_input("Titre *", placeholder="Titre court et précis")
            f_quantite = st.text_input("Quantité / volume", placeholder="Ex : 50 t, 10 000 pièces…")
            f_desc     = st.text_area("Description", placeholder="Conditions, exigences, délais…", height=90)
            f_tags     = st.text_input("Mots-clés (séparés par des virgules)", placeholder="cobalt, contrat LT, Europe")
            f_contact  = st.text_input("Email de contact *", placeholder="contact@entreprise.com")

            submitted = st.form_submit_button("📤  Publier l'annonce", use_container_width=True)

        st.markdown("</div>", unsafe_allow_html=True)

        if submitted:
            if not f_titre.strip() or not f_entreprise.strip() or not f_contact.strip():
                st.error("Titre, entreprise et email sont obligatoires.")
            else:
                nouvelle = {
                    "type":       f_type,
                    "titre":      f_titre.strip(),
                    "desc":       f_desc.strip() or "—",
                    "entreprise": f_entreprise.strip(),
                    "lieu":       f_lieu.strip() or "Non précisé",
                    "tags":       [t.strip() for t in f_tags.split(",") if t.strip()][:5],
                    "date":       date.today().strftime("%d/%m/%Y"),
                    "contact":    f_contact.strip(),
                    "quantite":   f_quantite.strip() or "—",
                }
                st.session_state.annonces_custom[f_filiere].insert(0, nouvelle)
                st.session_state["_show_form"] = False
                st.success(f"Annonce publiée dans **{f_filiere}** !")
                st.rerun()

    # ── Compteur global ───────────────────────────────────────────────────────
    total = sum(len(v) for v in DEMO_ANNONCES.values()) + sum(
        len(v) for v in st.session_state.annonces_custom.values()
    )
    alertes_total = sum(
        sum(1 for a in v if a["type"] == "Alerte") for v in DEMO_ANNONCES.values()
    )
    st.markdown(
        f"<div style='font-size:0.78rem;color:#4d5c72;margin-bottom:0.9rem'>"
        f"{total} annonces · "
        f"<span style='color:#dc2626;font-weight:600'>{alertes_total} alertes actives</span>"
        f"</div>",
        unsafe_allow_html=True,
    )

    # ── Onglets par filière ───────────────────────────────────────────────────
    tabs = st.tabs(FILIERES_LABELS)

    for i, filiere in enumerate(FILIERES_LABELS):
        with tabs[i]:
            annonces = (
                st.session_state.annonces_custom.get(filiere, [])
                + DEMO_ANNONCES[filiere]
            )

            if filtre_type:
                annonces = [a for a in annonces if a["type"] in filtre_type]

            kw = filtre_recherche.strip().lower()
            if kw:
                annonces = [
                    a for a in annonces
                    if kw in a["titre"].lower()
                    or kw in a["desc"].lower()
                    or kw in a["entreprise"].lower()
                    or any(kw in t.lower() for t in a.get("tags", []))
                ]

            # Alertes toujours en premier
            annonces = sorted(
                annonces,
                key=lambda x: (TYPE_ORDER.index(x["type"]) if x["type"] in TYPE_ORDER else 9),
            )

            if not annonces:
                st.markdown(
                    "<div style='color:#3a4a5c;font-size:0.88rem;padding:2rem 0;text-align:center'>"
                    "Aucune annonce pour ces critères.</div>",
                    unsafe_allow_html=True,
                )
                continue

            # Mini-compteurs par type
            cnt = {t: sum(1 for a in annonces if a["type"] == t) for t in TYPES}
            pill_parts = []
            for t in TYPE_ORDER:
                n = cnt.get(t, 0)
                if n > 0:
                    col = TYPES[t]["color"]
                    ico = TYPES[t]["icon"]
                    plur = "s" if n > 1 else ""
                    pill_parts.append(f"<span style='color:{col}'>{ico} {n} {t}{plur}</span>")
            pills = " · ".join(pill_parts)
            st.markdown(
                f"<div style='font-size:0.75rem;color:#4d5c72;margin-bottom:0.8rem'>{pills}</div>",
                unsafe_allow_html=True,
            )

            # Cartes LBC
            for annonce in annonces:
                st.markdown(_lbc_card(annonce), unsafe_allow_html=True)
