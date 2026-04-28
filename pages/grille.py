# grille.py — Questions d'évaluation des risques

# ── Grille commune (5 dimensions × 3 questions) ──────────────────────────────
GRILLE_COMMUNE = {
    "🌍 Géopolitique": [
        {
            "id": "geo_1",
            "question": "Quelle part de vos approvisionnements provient d'un seul pays ?",
            "options": ["< 20%", "20–40%", "40–60%", "60–80%", "> 80%"],
            "scores":  [1, 2, 3, 4, 5],
            "aide": "Une concentration > 60% dans un pays unique crée une vulnérabilité structurelle."
        },
        {
            "id": "geo_2",
            "question": "Avez-vous des fournisseurs dans des zones sous tension géopolitique active (sanctions, conflits) ?",
            "options": ["Non", "Exposition marginale", "Exposition modérée", "Exposition significative", "Exposition critique"],
            "scores":  [1, 2, 3, 4, 5],
            "aide": "Exemples : Chine/Taïwan, Russie, certaines zones africaines."
        },
        {
            "id": "geo_3",
            "question": "Disposez-vous d'une veille géopolitique formalisée sur vos zones d'approvisionnement ?",
            "options": ["Veille avancée", "Veille régulière", "Veille ponctuelle", "Veille informelle", "Aucune veille"],
            "scores":  [1, 2, 3, 4, 5],
            "aide": "La capacité d'anticipation réduit l'exposition au risque de rupture soudaine."
        },
    ],
    "📦 Supply Chain": [
        {
            "id": "sc_1",
            "question": "Combien de fournisseurs alternatifs disposez-vous pour vos matières critiques principales ?",
            "options": ["3+ fournisseurs qualifiés", "2 fournisseurs", "1 fournisseur + backup non qualifié", "1 seul fournisseur", "Dépendance exclusive"],
            "scores":  [1, 2, 3, 4, 5],
            "aide": "La diversification fournisseurs est le premier rempart contre les ruptures."
        },
        {
            "id": "sc_2",
            "question": "Quel est votre niveau de stock stratégique sur vos matières critiques ?",
            "options": ["> 6 mois", "3–6 mois", "1–3 mois", "< 1 mois", "Stock quasi nul (flux tendu)"],
            "scores":  [1, 2, 3, 4, 5],
            "aide": "Un stock stratégique donne du temps de réaction en cas de choc d'approvisionnement."
        },
        {
            "id": "sc_3",
            "question": "Quel est le délai moyen de requalification d'un nouveau fournisseur dans votre secteur ?",
            "options": ["< 1 mois", "1–3 mois", "3–6 mois", "6–12 mois", "> 12 mois"],
            "scores":  [1, 2, 3, 4, 5],
            "aide": "Des délais de requalification longs amplifient l'impact d'une rupture fournisseur."
        },
    ],
    "💰 Prix & Volatilité": [
        {
            "id": "prix_1",
            "question": "Quelle est la part des matières critiques dans votre structure de coût total ?",
            "options": ["< 5%", "5–15%", "15–30%", "30–50%", "> 50%"],
            "scores":  [1, 2, 3, 4, 5],
            "aide": "Plus la part est élevée, plus une volatilité des prix impacte votre rentabilité."
        },
        {
            "id": "prix_2",
            "question": "Disposez-vous de mécanismes de couverture prix (contrats long terme, hedging, index) ?",
            "options": ["Couverture complète", "Couverture partielle (>50%)", "Couverture partielle (<50%)", "Couverture ponctuelle", "Aucune couverture"],
            "scores":  [1, 2, 3, 4, 5],
            "aide": "Les instruments de couverture réduisent la volatilité des coûts d'approvisionnement."
        },
        {
            "id": "prix_3",
            "question": "Pouvez-vous répercuter une hausse de 20% des matières premières sur vos prix de vente ?",
            "options": ["Oui, facilement", "Oui, partiellement", "Partiellement, avec délai", "Difficilement", "Non, impossible"],
            "scores":  [1, 2, 3, 4, 5],
            "aide": "La capacité de répercussion dépend de votre pouvoir de marché et de vos contrats clients."
        },
    ],
    "♻️ Substituabilité": [
        {
            "id": "sub_1",
            "question": "Existe-t-il des matériaux de substitution techniquement viables pour vos matières critiques ?",
            "options": ["Substituts disponibles & qualifiés", "Substituts disponibles non qualifiés", "Substituts en R&D avancée", "Substituts théoriques uniquement", "Aucun substitut connu"],
            "scores":  [1, 2, 3, 4, 5],
            "aide": "La disponibilité de substituts réduit la dépendance structurelle à une matière donnée."
        },
        {
            "id": "sub_2",
            "question": "Investissez-vous en R&D sur la réduction d'usage ou la substitution de matières critiques ?",
            "options": ["Programme dédié actif", "Projets ponctuels financés", "Veille technologique", "Réflexion informelle", "Aucun investissement"],
            "scores":  [1, 2, 3, 4, 5],
            "aide": "L'investissement en substitution est un indicateur clé de la résilience à long terme."
        },
        {
            "id": "sub_3",
            "question": "Quelle est votre part de matières issues du recyclage ou de l'économie circulaire ?",
            "options": ["> 40%", "20–40%", "10–20%", "< 10%", "Aucune"],
            "scores":  [1, 2, 3, 4, 5],
            "aide": "Le recyclage réduit la dépendance aux approvisionnements primaires et aux risques associés."
        },
    ],
    "⚖️ Réglementaire": [
        {
            "id": "reg_1",
            "question": "Êtes-vous soumis à des obligations de reporting sur les matières critiques (REACH, CSRD, devoir de vigilance) ?",
            "options": ["Non concerné", "Concerné, conformité totale", "Concerné, conformité partielle", "Concerné, démarche en cours", "Concerné, non conforme"],
            "scores":  [1, 3, 3, 4, 5],
            "aide": "La non-conformité réglementaire peut entraîner des sanctions et affecter l'accès aux marchés publics."
        },
        {
            "id": "reg_2",
            "question": "Avez-vous une traçabilité documentée de l'origine de vos matières critiques ?",
            "options": ["Traçabilité complète certifiée", "Traçabilité complète non certifiée", "Traçabilité partielle", "Traçabilité limitée", "Aucune traçabilité"],
            "scores":  [1, 2, 3, 4, 5],
            "aide": "La traçabilité est une exigence croissante des donneurs d'ordre et de la réglementation UE."
        },
        {
            "id": "reg_3",
            "question": "Votre chaîne d'approvisionnement est-elle auditée régulièrement par un tiers sur les aspects ESG ?",
            "options": ["Audit annuel certifié", "Audit régulier interne", "Audit ponctuel", "Auto-évaluation uniquement", "Aucun audit"],
            "scores":  [1, 2, 3, 4, 5],
            "aide": "Les audits tiers renforcent la crédibilité de votre démarche et préviennent les risques de réputation."
        },
    ],
}

# ── Grilles spécifiques par filière ──────────────────────────────────────────
GRILLES_FILIERES = {
    "Métaux rares & critiques": {
        "🔩 Spécifique — Métaux": [
            {
                "id": "met_1",
                "question": "Quelle est votre dépendance aux terres rares (néodyme, dysprosium, cobalt, lithium...) ?",
                "options": ["Aucune dépendance", "Dépendance faible", "Dépendance modérée", "Dépendance forte", "Dépendance critique"],
                "scores":  [1, 2, 3, 4, 5],
                "aide": "85%+ des terres rares mondiales sont extraites et transformées en Chine."
            },
            {
                "id": "met_2",
                "question": "Avez-vous une stratégie de recyclage des métaux critiques en fin de vie de vos produits ?",
                "options": ["Filière certifiée opérationnelle", "Filière en place", "Projet en cours", "Réflexion initiale", "Aucune"],
                "scores":  [1, 2, 3, 4, 5],
                "aide": "Le recyclage Urban Mining est une alternative stratégique aux approvisionnements primaires."
            },
            {
                "id": "met_3",
                "question": "Participez-vous à des consortiums d'achat ou initiatives de stockage stratégique (type AIMAC) ?",
                "options": ["Membre actif", "Observateur engagé", "En cours d'adhésion", "À l'étude", "Non"],
                "scores":  [1, 2, 3, 4, 5],
                "aide": "Les consortiums mutualisent les risques et renforcent le pouvoir de négociation."
            },
        ]
    },
    "Agroalimentaire": {
        "🌾 Spécifique — Agroalimentaire": [
            {
                "id": "agro_1",
                "question": "Votre approvisionnement en intrants agricoles (engrais, phosphates, potasse) est-il sécurisé ?",
                "options": ["Contrats LT + diversification", "Contrats LT partiels", "Contrats CT seulement", "Achats spot", "Aucune sécurisation"],
                "scores":  [1, 2, 3, 4, 5],
                "aide": "La Russie et le Maroc concentrent une part critique des exportations mondiales d'engrais."
            },
            {
                "id": "agro_2",
                "question": "Votre activité est-elle exposée aux risques climatiques affectant vos zones de production/sourcing ?",
                "options": ["Faible exposition", "Exposition maîtrisée", "Exposition modérée", "Forte exposition", "Exposition critique"],
                "scores":  [1, 2, 3, 4, 5],
                "aide": "Sécheresses, inondations et aléas climatiques créent une volatilité croissante des volumes."
            },
            {
                "id": "agro_3",
                "question": "Disposez-vous d'une traçabilité de déforestation sur vos matières premières agricoles (EUDR) ?",
                "options": ["Conformité totale EUDR", "En cours de conformité", "Cartographie réalisée", "Démarche initiée", "Non traité"],
                "scores":  [1, 2, 3, 4, 5],
                "aide": "Le règlement européen EUDR entre en application et conditionne l'accès au marché UE."
            },
        ]
    },
    "Construction": {
        "🏗️ Spécifique — Construction": [
            {
                "id": "const_1",
                "question": "Quelle est votre exposition aux matières critiques de la construction (acier spéciaux, ciment, cuivre, aluminium) ?",
                "options": ["Faible", "Modérée", "Significative", "Forte", "Critique"],
                "scores":  [1, 2, 3, 4, 5],
                "aide": "La construction représente 40% de la consommation mondiale de cuivre et d'aluminium."
            },
            {
                "id": "const_2",
                "question": "Intégrez-vous des matériaux biosourcés ou recyclés pour réduire votre dépendance aux matières premières vierges ?",
                "options": ["> 30% biosourcés/recyclés", "15–30%", "5–15%", "< 5%", "Aucun"],
                "scores":  [1, 2, 3, 4, 5],
                "aide": "Les matériaux alternatifs réduisent l'exposition aux tensions sur les filières conventionnelles."
            },
            {
                "id": "const_3",
                "question": "Votre entreprise est-elle exposée aux risques de pénurie de main d'œuvre qualifiée affectant vos délais ?",
                "options": ["Non exposée", "Légèrement", "Modérément", "Fortement", "Très fortement"],
                "scores":  [1, 2, 3, 4, 5],
                "aide": "Les tensions RH amplifient l'impact des pénuries de matériaux sur les délais de livraison."
            },
        ]
    },
    "Textile": {
        "🧵 Spécifique — Textile": [
            {
                "id": "tex_1",
                "question": "Quelle est votre dépendance aux fibres naturelles (coton, laine) ou synthétiques (polyester, nylon) à risque géopolitique ?",
                "options": ["Faible", "Modérée", "Significative", "Forte", "Critique"],
                "scores":  [1, 2, 3, 4, 5],
                "aide": "70% de la production mondiale de coton provient de zones géopolitiquement sensibles (Chine, Inde, Pakistan)."
            },
            {
                "id": "tex_2",
                "question": "Êtes-vous exposé aux réglementations sur le travail forcé (UFLPA américain, règlement UE en discussion) ?",
                "options": ["Non exposé", "Exposé, conformité totale", "Exposé, conformité partielle", "Exposé, démarche en cours", "Exposé, non traité"],
                "scores":  [1, 3, 3, 4, 5],
                "aide": "La loi UFLPA bloque les importations de produits liés au travail forcé en provenance du Xinjiang."
            },
            {
                "id": "tex_3",
                "question": "Votre activité intègre-t-elle des matières recyclées (fibres récupérées, polyester recyclé) ?",
                "options": ["> 40%", "20–40%", "10–20%", "< 10%", "Aucune"],
                "scores":  [1, 2, 3, 4, 5],
                "aide": "L'économie circulaire textile réduit la dépendance aux fibres vierges et améliore le bilan ESG."
            },
        ]
    },
    "Machines industrielles": {
        "⚙️ Spécifique — Machines industrielles": [
            {
                "id": "mach_1",
                "question": "Quelle est votre dépendance aux composants électroniques et semi-conducteurs dans vos machines ?",
                "options": ["Faible", "Modérée", "Significative", "Forte", "Critique"],
                "scores":  [1, 2, 3, 4, 5],
                "aide": "Les puces et capteurs proviennent à 80%+ de Taïwan, Corée et Chine."
            },
            {
                "id": "mach_2",
                "question": "Avez-vous subi des retards de production en 2022–2024 liés à des pénuries de composants ?",
                "options": ["Aucun retard", "Retards < 1 mois", "Retards 1–3 mois", "Retards 3–6 mois", "Retards > 6 mois ou arrêt"],
                "scores":  [1, 2, 3, 4, 5],
                "aide": "L'historique de pénuries est un indicateur direct de la vulnérabilité opérationnelle."
            },
            {
                "id": "mach_3",
                "question": "Disposez-vous d'une stratégie de réparabilité et de maintien en condition opérationnelle (MCO) longue durée ?",
                "options": ["MCO > 15 ans garanti", "MCO 10–15 ans", "MCO 5–10 ans", "MCO < 5 ans", "Aucune stratégie MCO"],
                "scores":  [1, 2, 3, 4, 5],
                "aide": "Une stratégie MCO longue durée réduit la dépendance aux réapprovisionnements de pièces détachées."
            },
        ]
    },
    "Électronique": {
        "🔌 Spécifique — Électronique": [
            {
                "id": "elec_1",
                "question": "Quelle est votre dépendance aux semi-conducteurs avancés (< 7nm) fabriqués hors Europe ?",
                "options": ["Aucune", "Faible", "Modérée", "Forte", "Critique (> 80% des composants clés)"],
                "scores":  [1, 2, 3, 4, 5],
                "aide": "TSMC (Taïwan) produit 90%+ des puces avancées mondiales. Risque géopolitique majeur."
            },
            {
                "id": "elec_2",
                "question": "Avez-vous une stratégie de dual sourcing ou de localisation pour vos composants critiques ?",
                "options": ["Dual sourcing + 1 source EU", "Dual sourcing hors EU", "En cours de mise en place", "À l'étude", "Aucune"],
                "scores":  [1, 2, 3, 4, 5],
                "aide": "Le Chips Act européen incite à la relocalisation mais les délais sont de 5–10 ans."
            },
            {
                "id": "elec_3",
                "question": "Vos produits sont-ils concernés par les règlements UE sur l'écoconception ou l'indice de réparabilité ?",
                "options": ["Conformité totale", "Conformité en cours", "Analyse réalisée", "Non encore évalué", "Non concerné / non traité"],
                "scores":  [1, 2, 3, 4, 5],
                "aide": "Le règlement écoconception (ESPR) impose des exigences croissantes d'ici 2027."
            },
        ]
    },
}
