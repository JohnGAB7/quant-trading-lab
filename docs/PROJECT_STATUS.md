# Quant Trading Lab — état d'avancement

Dernière mise à jour : 3 décembre 2026  
Dépôt : https://github.com/JohnGAB7/quant-trading-lab  
Site attendu : https://johngab7.github.io/quant-trading-lab/

> Ce fichier est le journal de continuité du projet. À chaque nouvelle demande de production ou d'évolution, mettre à jour cette page avec les décisions, livrables, commits/PR, validations, limites et prochaines étapes. Ne jamais présenter une tâche comme terminée sans preuve vérifiable.

## 1. Objectif utilisateur

Construire un laboratoire pédagogique et pratique permettant à l'utilisateur :

- d'apprendre progressivement les bases du trading actif et de la recherche quantitative ;
- de combiner théorie financière/statistique, intuition personnelle formulée comme hypothèse, données de marché et informations économiques, monétaires, géopolitiques et politiques ;
- de transformer ces informations en scénarios explicites, puis en critères vérifiables plutôt qu'en décisions impulsives ;
- d'analyser les ETF et, lorsque l'univers et les données le permettent, d'autres instruments liquides ;
- de tester les idées en historique, puis en paper trading, et seulement après validation d'envisager des opérations réelles manuelles chez le broker ;
- de chercher des opportunités de swing trading sur plusieurs jours ou semaines, sans levier.

### Objectif de rendement

L'utilisateur souhaite viser **au moins +5 % net par trade lorsque cela est réellement faisable**, après déduction de la TOB belge. C'est un objectif de sélection, pas une promesse ni un minimum garanti. Le système doit pouvoir conclure « aucune opportunité » si le rendement net potentiel n'est pas crédible au regard du risque, des frais, du spread, de la TOB, de la liquidité et de l'incertitude.

Pour chaque scénario, distinguer :
- rendement brut potentiel ;
- commissions et frais ;
- spread/slippage estimé ;
- TOB applicable, selon l'instrument et la transaction ;
- rendement net estimé après ces coûts ;
- perte potentielle au stop, ratio rendement/risque et risque de gap.

Ne pas supposer que le P&L affiché par le broker inclut la TOB ou tous les coûts sans preuve. Les taux et règles belges de TOB doivent être vérifiés pour chaque instrument et opération avant de calculer le net.

## 2. Principes de méthode

1. **Théorie** : expliquer les concepts utiles (rendements, momentum, tendance, volatilité, drawdown, corrélations, macroéconomie, valorisation, risque, backtesting).
2. **Intuition** : accueillir les intuitions de l'utilisateur comme des hypothèses à documenter, jamais comme une preuve.
3. **Contexte externe** : suivre les facteurs économiques, monétaires, politiques, géopolitiques, sectoriels et d'entreprise susceptibles d'influencer les actifs. Enregistrer source, date/heure, faits, interprétation, horizon et incertitude.
4. **Données** : contrôler identité de l'instrument, qualité, fraîcheur, devise, place de cotation, liquidité et spread. Aucun mapping incertain ne doit être substitué silencieusement.
5. **Analyse** : produire un scénario haussier, baissier et neutre, avec facteurs favorables/défavorables et conditions d'invalidation.
6. **Exécution** : définir entrée, invalidation/stop, objectif, taille, durée, coûts et rendement net estimé avant tout ordre. Pas de levier, pas de moyenne à la baisse, pas de revenge trading.
7. **Validation** : backtests sans look-ahead, coûts réalistes, validation chronologique/out-of-sample, walk-forward et paper trading. Éviter le surapprentissage et les tests multiples non corrigés.
8. **Journal** : consigner chaque idée, décision, ordre exécuté communiqué par l'utilisateur, résultat et leçon. Distinguer données broker observées et estimations du modèle.

Aucun modèle ne doit fabriquer une opportunité pour satisfaire la cible de 5 %. La priorité est la protection du capital et l'apprentissage ; le trading n'est pas présenté comme un revenu garanti.

## 3. Capture broker fournie — 3 décembre 2026

Source : capture d'écran « Orders & Trades » fournie par l'utilisateur. L'application indique le mode lecture seule. Période affichée : 5 septembre au 3 décembre 2026.

- 7 trades sur la période.
- Réalisé P&L affiché : **+102,74 €**.
- Les lignes visibles ne représentent que 5 opérations sur les 7 annoncées :
  - 3 décembre : vente de 145 SPYI à 11,75 €, montant affiché 1 704,04 €, commission 1,34 €, P&L réalisé affiché +92,64 €.
  - 1 décembre : vente de 29 IUSN à 9,25 €, montant affiché 268,25 €, commission 1,28 €, P&L réalisé affiché +10,10 €.
  - 20 novembre : achat de 91 SPYL à 11,03 €, montant affiché 1 003,73 €, commission 1,25 €.
  - 20 novembre : achat de 24 EMIM à 41,30 €, montant affiché 991,20 €, commission 1,33 €.
  - 30 octobre : achat de 63 SEC0 à 16,27 €, montant affiché 1 024,93 €, commission 1,28 €.

Limites de lecture :
- Les deux autres trades de la période ne sont pas visibles dans la capture.
- Les prix/montants sont retranscrits tels qu'affichés ; devise supposée EUR d'après le symbole, à confirmer au besoin.
- La capture ne permet pas de confirmer si le P&L réalisé est net de TOB, ni si tous les frais et effets de change sont inclus.
- Elle ne donne pas les quantités actuellement détenues, les prix de revient restants, les ordres ouverts, ni la ventilation complète du portefeuille.
- Ne pas extrapoler une performance annualisée ou conclure à la rentabilité d'une stratégie à partir de ces seules opérations.

## 4. Architecture et livrables existants

### Recherche quantitative / ETF
- Univers de recherche documenté : 30 ETF candidats (Core, benchmarks, pays, facteurs et thèmes), tous potentiellement tradables sous réserve des filtres.
- Core de référence : SPYI ; satellites : EMIM et IUSN ; position thématique déclarée : SEC0. Les pondérations et holdings actuels doivent être reconfirmés.
- Audit des mappings et limites fournisseur consignés dans `docs/etf_universe_audit_2026-12-01.md`.
- Scanner et deep dive : rendements multi-horizons, SMA, volatilité, drawdown, score heuristique descriptif et données de clôture.
- Module de saisonnalité avec audits, statistiques, stabilité et limites méthodologiques.
- Historique OHLCV incrémental conservé dans le dépôt selon le workflow.

### Site et apprentissage
- Site statique GitHub Pages et dashboard de recherche ETF.
- Quant Academy avec sept parcours indépendants : Foundations, Econometrics, Time Series, Technical Analysis, Machine Learning, Portfolio & Risk, Research & Backtesting.
- Fiches avec intuition, formule/définition, application, limites et références Python lorsque disponibles ; recherche, progression locale, mini-quiz et laboratoire de moyenne mobile.
- L'Academy est un support d'apprentissage ; ses mini-quiz et exemples ne sont pas des signaux de trading.

## 5. Dernières modifications et validations

### PR #1 — refonte multipage Quant Academy
- PR : https://github.com/JohnGAB7/quant-trading-lab/pull/1
- Fusionnée dans `master` (squash).
- Architecture multipage et sept parcours.

### PR #2 — progression et contrôles JavaScript
- PR : https://github.com/JohnGAB7/quant-trading-lab/pull/2
- Fusionnée dans `master` le 3 décembre 2026.
- Correction du compteur de concepts complétés : mise à jour immédiate lors du marquage/démarquage.
- CI étendue avec `node --check` sur `site/academy/academy-app.js` et `site/academy/academy-data.js`.

### CI et déploiement du commit de fusion de PR #2
- Commit de fusion : `0f3d31979596152e525b8782b7d7a8da880ff3a6`.
- GitHub Actions « Python Tests », run #95 / ID `47198371578` : **succès**. Les étapes d'installation, les quatre contrôles JavaScript et pytest sont réussis.
- GitHub Actions « Build and Deploy Quant Trading Lab », run #12 / ID `47198371589` : **succès**. Construction des données, persistance de l'historique, configuration Pages, upload de l'artefact et déploiement Pages réussis.
- Le succès du workflow confirme le déploiement côté GitHub Actions. Un contrôle visuel réel du site dans un navigateur reste à effectuer.

## 6. Prochaines étapes

1. Ouvrir le site public et vérifier visuellement les pages dashboard et Academy, les liens, le responsive mobile et le chargement des données.
2. Auditer le résultat du pipeline : nombre d'ETF effectivement valides, date de fraîcheur, couverture et erreurs éventuelles. Ne pas confondre succès du workflow et validation de chaque série.
3. Améliorer le module de contexte de marché : calendrier macro, banques centrales, inflation, emploi, taux, résultats d'entreprises, décisions politiques/géopolitiques et actualités sectorielles, avec sources et horodatage.
4. Concevoir une fiche de préparation de trade : thèse, catalyseur, horizon, niveaux, invalidation, risques, scénario alternatif, coûts et rendement net après TOB.
5. Construire un calculateur de rendement net et de taille de position intégrant TOB belge par instrument/opération, frais, spread et slippage ; vérifier les taux applicables auprès de sources officielles et du broker.
6. Construire un journal de trades et une revue de performance séparant P&L broker, frais, TOB, change et résultat net reconstitué.
7. Formaliser une stratégie simple, la backtester sans biais, puis effectuer au moins 30–50 trades simulés et une phase de paper trading avant toute décision d'argent réel.

## 7. Statut de prudence

- Le site est déployé selon GitHub Actions, mais le rendu navigateur n'est pas encore vérifié ici.
- Le workflow peut réussir même si certains ETF ont des données insuffisantes ; l'audit des séries reste nécessaire.
- La capture broker est une source partielle et ne suffit pas à valider une stratégie ni le rendement net après TOB.
- La cible +5 % net par trade est ambitieuse et ne peut pas être garantie. Un objectif de rendement ne remplace jamais une limite de risque.
- Le projet reste un outil de recherche et d'apprentissage ; aucune connexion broker ni exécution automatique d'ordres n'est mise en place.


## 8. Conception du Trading Workbench — 3 décembre 2026

- Nouveau document : [docs/TRADING_WORKBENCH_DESIGN.md](TRADING_WORKBENCH_DESIGN.md).
- Vision : faire évoluer le dashboard ETF vers un atelier d'apprentissage et de décision combinant théorie, intuition consignée, contexte économique/politique, données de marché, scénarios, calcul du rendement net après TOB et contrôle du risque.
- Modules proposés : Market Pulse, Hypothesis Journal, Opportunity Scanner, Trade Workbench, moteur de coûts/TOB belge, Paper Trading & Trade Journal, Learning Companion.
- La cible utilisateur est +5 % net par trade lorsque faisable, jamais garantie ; le système doit pouvoir ne proposer aucun trade.
- L'univers initial reste les 30 ETF. Pas d'extension immédiate ni d'exécution automatique.
- Le document détaille le workflow, les sources et leur hiérarchie, les champs de la fiche de trade, les critères d'éligibilité, les garde-fous, les phases d'implémentation et les critères d'acceptation.
- La capture broker du 3 décembre est traitée comme une observation partielle : 7 opérations déclarées par l'écran, 5 visibles, P&L affiché 102,74 €, traitement TOB non établi.
- Statut : spécification en revue via PR ; aucune nouvelle fonctionnalité n'est encore implémentée par ce document seul.


## 9. Premier prototype Trading Workbench — 3 décembre 2026

- Ajout d'une page autonome `site/workbench.html`, accessible depuis la navigation du dashboard.
- Journal d'hypothèses local au navigateur : thèse, catalyseur, confirmation, invalidation, horizon et confiance ; suppression et export JSON. Les données restent sur l'appareil et ne sont pas synchronisées.
- Calculateur de scénario : quantité manuelle ou calculée depuis budget de risque, contrôle du capital, objectif, stop, commissions et friction en points de base.
- TOB paramétrable avec taux et plafond par opération ; la taxe n'est incluse dans l'estimation dite nette que si l'utilisateur confirme avoir vérifié ces paramètres. Sinon, le résultat est explicitement partiel « avant TOB ».
- Checklist de préparation et garde-fous pédagogiques ; aucun signal, flux live, connexion broker ou ordre.
- Références de fiscalité à consulter : SPF Finances (barèmes/plafonds et obligations) https://finances.belgium.be/fr/experts_partenaires/investisseurs/taxe-sur-les-op%C3%A9rations-de-bourse et Wikifin https://www.wikifin.be/fr/impots-emploi-et-revenus/declaration-dimpots/vos-revenus-mobiliers/les-taxes-sur-vos. Les règles ne sont pas codées comme un taux universel ; chaque instrument/classe doit être vérifié.
- Correctifs du prototype : distinction fait observé / interprétation, source et date du fait ; devise explicitement limitée à EUR dans cette première version ; quantité automatique plafonnée en tenant compte des frais d’entrée.\n- CI étendue avec `node --check site/assets/workbench.js` ; résultat à vérifier après push.\n- Statut : prototype front-end à tester en CI et dans le navigateur ; pas encore une fonctionnalité de paper trading ni un calcul fiscal certifié.


### Revue et durcissement du Workbench — 3 décembre 2026

- Une seconde proposition de calculateur a été créée dans une PR séparée puis fermée afin d'éviter deux pages concurrentes. La consolidation se fait dans la page intégrée `site/workbench.html` de la PR #4.
- Ajout de préréglages TOB 0,12 % / 1 300 €, 0,35 % / 1 600 €, 1,32 % / 4 000 €. Ils remplissent les paramètres mais ne cochent jamais la confirmation fiscale.
- Ajout d'une barrière de risque : si la perte modélisée au stop dépasse le budget saisi, le scénario est refusé comme non éligible. La quantité automatique continue d'être calculée sous contraintes de capital et risque.
- Documentation dédiée `docs/TOB_CALCULATOR_METHODOLOGY.md` avec le tableau de classification SICAV/FCP, les liens Wikifin/FSMA et SPF Finances, les formules et les limites.
- Tests statiques `tests/test_trading_workbench.py` ajoutés. Le workflow CI contient déjà `node --check site/assets/workbench.js`.
- Sources web consultées le 3 décembre 2026 : Wikifin/FSMA (page mise à jour le 27 janvier 2026) et SPF Finances. Les taux généraux sont documentés, mais aucune classification automatique des ETF de l'univers n'est encore faite.
- PR #5 fermée car elle doublonnait la page intégrée de la PR #4 ; ses apports TOB ont été reportés dans le Workbench existant.
- Statut : PR #4 enrichie ; tests CI et revue complète de la logique à confirmer avant fusion. Pas de déploiement de cette nouvelle version à ce stade.


## 10. Premier module Market Intelligence — 3 décembre 2026

- Nouvelle page `site/intelligence.html`, accessible depuis le dashboard et le Trading Workbench.
- « Market Regime Lens » : sept familles de facteurs (taux, inflation, croissance/emploi, énergie, géopolitique/commerce, résultats d'entreprises, devises) avec mécanismes de transmission conditionnels vers les actifs.
- Journal d'événements : source URL obligatoire, date/heure de publication, fait observé, chiffres publiés/consensus facultatifs, interprétation séparée, actifs concernés, horizon, impact hypothétique, confiance et contre-argument.
- Filtres par catégorie et recherche ; export JSON ; suppression d'une entrée ou du journal complet après confirmation.
- Validation renforcée : les URL de source doivent utiliser HTTP ou HTTPS avant d'être stockées ou rendues cliquables.
- Stockage local navigateur uniquement. Aucun flux d'actualité live, API macro, résumé IA ou score automatique n'est prétendu disponible. Les mécanismes intégrés sont des cadres pédagogiques et non des prédictions.
- Liens vers le Trading Workbench et Quant Academy pour relier l'événement à une hypothèse puis à un scénario.
- Fichiers : `site/intelligence.html`, `site/assets/intelligence.css`, `site/assets/intelligence.js`. Navigation mise à jour sur dashboard et workbench.
- Validation : fichiers ajoutés sur `trading-workbench-design`. La CI doit inclure un contrôle syntaxique JavaScript dédié ; le statut CI de la tête actuelle de PR #4 reste à confirmer. Aucun déploiement ni merge revendiqué.
- Limites restantes : pas de flux externe, calendrier économique, stockage synchronisé, déduplication d'événements, classement de pertinence, données de consensus, mapping automatisé des actifs ou archive horodatée serveur.

### Priorités suivantes
1. Ajouter une couche de sources officielles et un calendrier macro (BCE, Fed, Eurostat, BLS), en affichant fréquence, heure de collecte, retard et révisions.
2. Relier les événements aux expositions réelles des ETF de l'univers, à partir de fiches émetteurs/ISIN vérifiées.
3. Construire un scénario haussier / central / baissier et un tableau de suivi des hypothèses.
4. Mettre en place des tests fonctionnels du journal et du calculateur avant d'envisager le paper trading.


## Macro Data Observatory — sources officielles connectées

Nouvelle branche de travail : `macro-data-observatory-v2`, créée depuis le `master` actualisé.

- Section intégrée à `site/intelligence.html` avec actualisation manuelle, cartes de données, mini-séries, période observée, date/heure de collecte, provenance et liens officiels.
- Quatre séries interrogées directement depuis le navigateur :
  1. ECB deposit facility rate — ECB Data Portal, série `FM.D.U2.EUR.4F.KR.DFR.LEV`, CSV SDMX.
  2. Croissance du PIB réel de la zone euro — Eurostat `namq_10_gdp`, fréquence trimestrielle, `B1GQ`, `SCA`, `CLV_PCH_SM`.
  3. Taux de chômage de la zone euro — Eurostat `une_rt_m`, fréquence mensuelle, désaisonnalisé, total, `PC_ACT`.
  4. Inflation annuelle IPCH — Eurostat `prc_hicp_minr`, `coicop18=CP00`, `unit=RCH_A`, agrégat historique de zone euro `geo=EA`.
- Cache local navigateur pour afficher la dernière collecte connue si l'API est indisponible ; l'âge du cache est affiché et n'est pas présenté comme une actualisation.
- Aucun consensus de marché, prévision, score de surprise ou calendrier macro n'est fabriqué. La comparaison période précédente est descriptive, pas une surprise par rapport aux attentes.
- Eurostat indique que ses datasets sont mis à jour deux fois par jour lorsque de nouvelles données sont disponibles, mais que l'API expose la dernière version et ne documente pas un historique complet des versions. Pour les backtests sans look-ahead, il faudra construire une archive horodatée des vintages disponibles au moment de la publication.
- Tests Node ajoutés pour parser JSON-stat (dimensions temps première/dernière, valeurs creuses), CSV ECB et configuration des séries ; CI inclut syntaxe et tests dédiés.
- Limites : endpoints non encore vérifiés depuis un navigateur réel dans cette session ; CORS, schémas exacts et filtres Eurostat doivent être confirmés par la CI navigateur/intégration ou test manuel. L'interface doit montrer explicitement les erreurs réseau et conserver la provenance.
- PR active de cette évolution : https://github.com/JohnGAB7/quant-trading-lab/pull/8 (branche `macro-data-observatory-v2`). La PR #7 a été fermée sans fusion car sa branche était en retard sur `master`; ses changements ont été reportés sur la branche actualisée.
- Prochaines étapes : vérifier les quatre endpoints depuis un navigateur réel (dont CORS ECB), puis construire une archive horodatée des observations/vintages et un calendrier économique uniquement à partir de publications officielles sourcées.


### Extension HICP — 3 décembre 2026

- Ajout de l'inflation annuelle IPCH de la zone euro depuis le dataset Eurostat courant `prc_hicp_minr` (ECOICOP ver. 2), avec fréquence mensuelle, agrégat évolutif de la zone euro `EA`, total `CP00` et unité `RCH_A`.
- L'ancien dataset `prc_hicp_manr` n'est pas utilisé : Eurostat le marque comme arrêté et remplacé par `prc_hicp_minr`. La nouvelle table regroupe les indices et taux mensuels dans une seule structure et distingue les unités via la dimension `unit`.
- La carte affiche le taux annuel d'inflation, pas l'indice de prix ni le taux mensuel. La période observée reste distincte de l'heure de collecte.
- Références officielles : dataset `prc_hicp_minr` et note Eurostat sur la migration ECOICOP v2. Le code de la dimension de classification retenu est `coicop18`; tests de configuration ajoutés.
- Limite : la nouvelle série est configurée et couverte par tests unitaires de paramètres/parser, mais son appel live depuis le navigateur n'a pas encore été exécuté dans cette session. La compatibilité CORS ECB reste également à vérifier dans un vrai navigateur.
- Le compteur de séries du module passe de trois à quatre. Aucun score de surprise ou consensus n'est ajouté.


### Suivi PR #8 — 3 décembre 2026

- PR #8 : https://github.com/JohnGAB7/quant-trading-lab/pull/8 — ouverte, non fusionnée.
- Branche `macro-data-observatory-v2` recréée depuis le dernier `master` afin d'intégrer deux commits récents de persistance d'historique ETF et de gate de validation des mappings. Comparaison Git : 7 commits en avance, 0 en retard sur `master`.
- PR #7 fermée sans fusion (branche divergente, 2 commits derrière `master`); aucune modification n'a été perdue dans le report.
- Les tests de parsing et de configuration sont dans `tests/test_macro_data.js`; aucun résultat CI postérieur à cette dernière tête n'a encore été obtenu. Les tests live API et CORS restent explicitement à faire.
