# Trading Workbench — conception fonctionnelle et méthodologique

Date : 3 décembre 2026  
Statut : conception validée comme direction de travail ; spécifications à implémenter par étapes  
Projet : Quant Trading Lab  
Dépôt : https://github.com/JohnGAB7/quant-trading-lab

## 1. Vision

Faire évoluer Quant Trading Lab d'un dashboard principalement quantitatif consacré aux ETF vers un **atelier personnel de décision et d'apprentissage du swing trading**.

L'outil doit réunir quatre dimensions dans un même raisonnement :

1. **La théorie** : comprendre pourquoi un indicateur, un modèle ou un événement pourrait avoir un effet sur un marché.
2. **L'intuition** : permettre à l'utilisateur de noter ce qu'il anticipe, pourquoi, et ce qui lui ferait changer d'avis.
3. **Les faits et informations** : intégrer les données de prix, les annonces économiques, les décisions de banques centrales, les développements politiques/géopolitiques, les actualités sectorielles et les publications d'entreprises.
4. **La discipline d'exécution** : convertir une idée en scénario testable, calculer son rendement net après coûts et TOB belge, définir le risque, puis suivre le résultat.

Le système est un copilote de recherche et d'apprentissage. Il ne doit ni passer d'ordre ni présenter une prédiction comme une certitude.

## 2. Principe fondamental : une opportunité doit mériter le capital

La préférence utilisateur est de viser au moins **+5 % net par trade après TOB belge lorsque cela est faisable**. Cette cible est un filtre souhaité, pas une promesse, un taux de réussite attendu ou une raison de forcer une position.

Le système doit afficher explicitement :
- « Opportunité à étudier » lorsque les éléments sont intéressants mais incomplets ;
- « Candidate paper trading » si les règles sont définies et les données suffisantes ;
- « Non éligible » si les coûts, le risque, la liquidité, la qualité des données ou les conditions de marché invalident l'idée ;
- « Aucune opportunité » si aucun instrument ne passe les filtres.

Un trade dont le gain brut potentiel est de 5 % mais dont le gain net après frais, spread, slippage et TOB est inférieur à 5 % ne satisfait pas la cible exprimée.

### Calcul net obligatoire

Pour chaque entrée/sortie envisagée, séparer les éléments :
- montant d'achat et montant de vente ;
- commissions broker ;
- spread bid/ask et slippage estimé ;
- TOB sur chaque opération, selon la qualification fiscale réelle de l'instrument et le sens de l'opération ;
- autres frais éventuels et effet de change ;
- P&L brut, coûts totaux estimés, P&L net et rendement net sur capital engagé.

Les taux de TOB ne doivent pas être codés comme une constante universelle. Ils dépendent de la classification et des caractéristiques de l'instrument et doivent être confirmés sur une source officielle belge ou une source fiscale fiable, puis revus si la réglementation change. Le calculateur devra conserver le taux appliqué, sa source, sa date de vérification et le niveau de confiance. Si la classification ou le taux est inconnu, afficher « TOB à confirmer » et ne pas afficher un rendement net comme certain.

La formule de rendement net doit tenir compte de tous les coûts d'entrée et de sortie :

rendement_net = (produit_vente - coûts_vente - coûts_achat - montant_achat) / montant_achat

où les coûts incluent commissions, TOB, spread/slippage modélisés et frais applicables. Les coûts ne doivent pas être comptés deux fois si les prix d'exécution incluent déjà le spread.

## 3. Parcours utilisateur principal

### Étape A — Comprendre l'état du marché

Une vue « Market Pulse » donne une synthèse horodatée :
- calendrier des événements à venir et événements récemment publiés ;
- taux directeurs, rendements souverains, inflation, emploi, croissance et surprises macroéconomiques ;
- banques centrales (BCE, Fed et autres pertinentes pour les actifs suivis) ;
- devises, énergie, matières premières et volatilité de marché ;
- risques politiques, géopolitiques, réglementaires et commerciaux ;
- actualités sectorielles et résultats d'entreprises lorsqu'ils affectent un ETF ou ses principales expositions.

Chaque élément doit inclure source, lien, heure de publication, heure de collecte, zone géographique, actifs/secteurs potentiellement concernés, horizon probable et statut (fait confirmé, déclaration, rumeur non confirmée, analyse). Distinguer strictement le fait observé de l'interprétation du modèle.

Ne pas prétendre qu'une donnée est « live » si elle est différée, quotidienne ou mise à jour lors du dernier pipeline. Afficher l'horodatage et le délai.

### Étape B — Ajouter une intuition / hypothèse personnelle

L'utilisateur peut saisir une idée en langage naturel, par exemple :
- « Je pense que les marchés européens pourraient progresser si la BCE devient plus accommodante. »
- « Les semi-conducteurs pourraient souffrir d'une restriction commerciale. »
- « Je pense que le marché a exagéré sa réaction à cette annonce. »

L'outil structure cette idée en :
- thèse et mécanisme économique supposé ;
- actifs, secteurs, régions ou ETF concernés ;
- horizon (intraday, quelques jours, plusieurs semaines) ;
- éléments qui confirment la thèse ;
- éléments qui la contredisent ;
- événement déclencheur et condition d'invalidation ;
- degré de confiance déclaré par l'utilisateur.

L'intuition est conservée comme hypothèse datée. Elle ne modifie pas automatiquement le score quantitatif.

### Étape C — Scanner l'univers

Commencer avec l'univers de 30 ETF déjà documenté. Un actif n'est éligible qu'après validation de son identité, de son listing, de sa devise, de son fournisseur de données, de la qualité de son historique et des caractéristiques de négociation pertinentes.

Le scanner doit classer les candidats sur plusieurs familles de critères :
- tendance : prix vs SMA20/50/200, pente et alignement ;
- momentum : rendements 1/3/6/12 mois et force relative ;
- volatilité : historique et évolution récente ;
- risque : drawdown, gaps, comportement en période de stress ;
- liquidité : volume, turnover, spread observé ou proxy clairement identifié ;
- coûts : commission, spread, TOB estimée ;
- contexte : exposition géographique/sectorielle et actualités pertinentes ;
- portefeuille : corrélation, concentration, overlap et risque agrégé.

Le score doit être transparent, décomposé et non présenté comme une probabilité de hausse. Les données manquantes ne doivent jamais être remplacées par zéro. Une mauvaise qualité de données bloque l'éligibilité.

### Étape D — Construire une fiche de trade

Une fiche de scénario doit comporter :

| Champ | Contenu attendu |
|---|---|
| Instrument | Nom, ticker, ISIN, listing, devise et statut d'identité |
| Thèse | Hypothèse utilisateur + explication macro/fondamentale/technique |
| Catalyseur | Événement connu ou condition attendue, avec source et date |
| Horizon | Durée estimée et date de réévaluation |
| Entrée | Zone d'entrée et conditions, pas seulement un prix arbitraire |
| Invalidation | Niveau/événement qui rend la thèse fausse |
| Stop | Niveau et risque de gap ; stop non garanti en cas de gap |
| Objectif | Zone de sortie et justification |
| Rendement | Brut et net après commissions, spread, slippage et TOB |
| Risque | Perte estimée en euros et % du capital dédié |
| Ratio | Rendement net potentiel / perte potentielle |
| Scénarios | Haussier, central et baissier |
| Sources | Données de marché, actualités et sources officielles |
| Décision | Étudier / paper trading / rejeter / attendre |

La fiche doit présenter le scénario contraire. Une thèse ne doit pas être renforcée uniquement par les nouvelles qui la confirment.

### Étape E — Contrôle de risque

Avant qu'une idée soit déclarée prête pour simulation, appliquer des garde-fous :
- aucune marge ni levier ;
- aucune moyenne à la baisse ;
- risque monétaire maximal défini avant l'entrée ;
- nombre maximal de positions et exposition totale plafonnés ;
- éviter les positions redondantes fortement corrélées ;
- taille calculée à partir de la distance au stop et du risque autorisé ;
- ne pas ouvrir si le spread, la liquidité ou la qualité des données est insuffisant ;
- prendre en compte le risque d'annonce, de gap, de marché fermé et de change ;
- autoriser explicitement « pas de trade ».

Les valeurs actuellement présentes dans config/settings.yaml (capital initial 1 000 €, risque 5 €, deux positions) sont des placeholders/propositions de configuration et ne constituent pas une confirmation du capital réel disponible ou du budget accepté par l'utilisateur. Elles ne doivent pas être utilisées pour des recommandations personnalisées sans validation.

## 4. Architecture fonctionnelle proposée

### 4.1 Market Pulse
Agrège les événements et informations externes avec sources, horodatage, géographie, catégorie, actifs concernés, sentiment/impact estimé et degré de confiance. Les informations sont classées par pertinence et horizon, pas seulement par popularité.

### 4.2 Hypothesis Journal
Journal des intuitions et thèses de marché. Enregistre l'idée initiale avant que le marché évolue, les preuves pour/contre, les changements d'avis et le résultat. Cette traçabilité permettra de mesurer la qualité des anticipations sans biais rétrospectif.

### 4.3 Opportunity Scanner
Scanner quantitatif des ETF candidats, puis éventuellement d'autres classes d'actifs après une décision d'extension de périmètre. La première version doit rester focalisée sur les 30 ETF et les données quotidiennes.

### 4.4 Trade Workbench
Espace où l'on transforme un candidat en fiche de trade complète, avec graphique, niveaux, scénarios, calculateur net et contrôle des risques.

### 4.5 Belgian Cost & TOB Engine
Moteur de frais paramétrable et sourcé. Il distingue type de produit, caractéristiques de l'instrument, opération d'achat/vente, plafond éventuel, courtier et date d'application. Les règles fiscales doivent être auditées et testées séparément des calculs de performance.

### 4.6 Paper Trading & Trade Journal
Journal d'ordres simulés, fills simulés, coûts estimés, état ouvert/fermé, excursions favorables/défavorables, résultat net et commentaire après trade. Aucune intégration d'exécution réelle dans cette phase.

### 4.7 Learning Companion
Chaque indicateur, score, événement macro ou règle de risque renvoie à une explication dans Quant Academy : définition, intuition, formule, exemple, conditions d'utilisation, limites et pièges. L'objectif est que l'utilisateur comprenne le raisonnement plutôt que de suivre aveuglément une note.

## 5. Données et sources — hiérarchie

- **Prix et volumes** : source de marché documentée, historique ajusté/non ajusté précisé, fréquence, devise et retard affichés. Yahoo Finance demeure un fournisseur candidat pour le prototype ; sa réponse ne valide pas à elle seule l'identité de l'ETF ni la qualité d'exécution.
- **Identité ETF** : émetteur officiel, prospectus/KID, fiche instrument et ISIN ; vérifier la place de cotation et la devise du listing.
- **Broker** : fiche instrument/contrat IBKR, commission réelle, minimums et modalités de marché ; une recherche par ticker seul n'est pas suffisante.
- **Macro et politique monétaire** : BCE, Federal Reserve, Eurostat, BLS, banques centrales et offices statistiques officiels.
- **Données politiques/réglementaires** : institutions publiques, textes officiels et annonces confirmées.
- **Actualités** : médias financiers réputés et sources sectorielles identifiées ; distinguer article factuel, commentaire et rumeur.

Toute donnée externe doit conserver une référence et une date. En cas de divergence, afficher les versions et ne pas arbitrer silencieusement.

## 6. Mesure de performance et apprentissage

Le journal doit mesurer :
- P&L brut et net après coûts ;
- rendement par trade et rendement rapporté au capital engagé ;
- TOB réelle ou estimée, séparément ;
- taux de réussite, gain moyen, perte moyenne et expectancy ;
- profit factor, drawdown et exposition ;
- durée moyenne, respect du plan et écarts à la stratégie ;
- résultats par type de signal, régime de marché et famille d'actifs ;
- différence entre anticipation initiale et résultat observé.

Pour les opérations réelles, les valeurs déclarées par l'utilisateur depuis le relevé broker sont la source des exécutions. Le modèle ne doit jamais inventer un fill, une quantité ou une taxe réellement prélevée.

## 7. Étapes de réalisation

### Phase 0 — Socle existant (déjà construit, déploiement CI réussi)
- Dashboard ETF, scanner, deep dive, saisonnalité et contrôles de qualité.
- Quant Academy multipage.
- Site déployé via GitHub Pages ; vérification visuelle du rendu à effectuer.
- Journal de continuité docs/PROJECT_STATUS.md.

### Phase 1 — Conception et qualité des données
- Définir les contrats de données et la fraîcheur de chaque source.
- Auditer les 30 ETF : identité, ISIN, listing, devise, mapping provider, disponibilité, historique, volume et spread.
- Créer un statut de confiance par instrument et interdire les substitutions silencieuses.
- Documenter les sources macro et le calendrier des événements.

### Phase 2 — Trade Workbench sans actualités automatisées
- Créer la fiche de trade et le journal d'hypothèses.
- Construire le calculateur de rendement net et de taille de position.
- Paramétrer les coûts broker et la TOB après vérification fiscale.
- Ajouter les contrôles de risque et les scénarios contradictoires.

### Phase 3 — Market Pulse
- Intégrer un flux d'événements macro et politiques avec liens et horodatages.
- Faire un résumé sourcé, distinguer fait/interprétation et mesurer la pertinence pour chaque actif.
- Conserver une trace des nouvelles disponibles au moment de la décision pour éviter le biais rétrospectif.

### Phase 4 — Backtest et paper trading
- Formaliser une seule stratégie de départ, simple et interprétable.
- Backtest chronologique avec coûts, TOB, spread, slippage, exécution à la prochaine séance et données disponibles à l'époque.
- Validation out-of-sample et walk-forward ; contrôler le surapprentissage.
- Effectuer au moins 30 à 50 trades simulés, puis une période de paper trading et une revue documentée.

### Phase 5 — Revue avant toute utilisation réelle
- Vérifier robustesse, drawdown, stabilité par régime, frais réels et discipline.
- Revoir le budget, le risque et les règles avec l'utilisateur.
- Aucune exécution automatique ou connexion d'ordre broker n'est prévue dans le périmètre actuel.

## 8. Critères d'acceptation

Le Workbench ne sera pas considéré prêt pour le paper trading tant que :
- les identités et données des instruments sélectionnés ne sont pas suffisamment validées ;
- le calcul de coût net n'a pas été testé sur des exemples vérifiables ;
- les règles d'entrée, de sortie, d'invalidation et de taille ne sont pas formalisées ;
- les coûts et la TOB ne sont pas explicitement intégrés ;
- le journal permet de reconstituer la décision avec les informations connues à l'époque.

Il ne sera pas considéré prêt pour de l'argent réel simplement parce qu'un backtest est positif. Il faut une validation indépendante, des résultats paper trading suffisants et une décision explicite de l'utilisateur.

## 9. Données broker initiales — capture du 3 décembre 2026

La capture fournie affiche 7 trades sur la période 5 septembre–3 décembre 2026 et un P&L réalisé total de 102,74 €. Cinq lignes sont visibles : ventes SPYI et IUSN, achats SPYL, EMIM et SEC0. Les deux autres opérations ne sont pas visibles. La capture ne permet pas de confirmer le traitement de la TOB, ni la performance nette complète, ni les positions restantes.

Ces informations servent de point de départ au journal et ne valident pas encore une stratégie. Le détail des transactions devra être importé ou communiqué par l'utilisateur pour reconstituer correctement les coûts et résultats.

## 10. Hors périmètre actuel

- Ordres automatiques ou transmission d'ordres à IBKR.
- Promesse de rendement, signal garanti ou prédiction certaine.
- Utilisation de rumeurs non vérifiées comme faits.
- Extension immédiate à toutes les classes d'actifs avant validation du socle ETF.
- Notifications planifiées ou surveillance récurrente sans accord explicite de l'utilisateur.
