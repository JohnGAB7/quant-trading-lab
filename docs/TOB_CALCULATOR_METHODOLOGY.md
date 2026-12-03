# Méthodologie — calculateur de rendement net et TOB belge

Dernière vérification des sources : 3 décembre 2026.

## Sources de référence

1. [Wikifin / FSMA — Les taxes sur vos investissements belges](https://www.wikifin.be/fr/impots-emploi-et-revenus/declaration-dimpots/vos-revenus-mobiliers/les-taxes-sur-vos) — page indiquant une mise à jour au 27 janvier 2026. Le tableau distingue les SICAV cotées selon leur inscription FSMA / autre régulateur EEE, et les parts de capitalisation/distribution.
2. [SPF Finances — Taxe sur les opérations de bourse](https://finances.belgium.be/fr/experts_partenaires/investisseurs/taxe-sur-les-op%C3%A9rations-de-bourse) — assujettissement, personnes redevables et plafonds.
3. [FSMA — listes des organismes de placement collectif](https://www.fsma.be/fr) — à consulter pour vérifier l'inscription pertinente d'un fonds/compartiment.

## Taux et plafonds repris dans le prototype

| Taux | Plafond par opération |
|---:|---:|
| 0,12 % | 1 300 € |
| 0,35 % | 1 600 € |
| 1,32 % | 4 000 € |

Le plafond s'applique séparément à chaque opération taxable. Le calculateur applique donc un prélèvement estimé sur l'achat et un autre sur la vente.

## Classification des ETF selon le tableau Wikifin

Pour une SICAV cotée inscrite sur la liste FSMA ou auprès d'un autre régulateur EEE :
- parts de distribution : 0,12 % à l'achat et à la vente ;
- parts de capitalisation figurant sur la liste FSMA : 1,32 % à l'achat et à la vente ;
- parts de capitalisation inscrites auprès d'un autre régulateur EEE : 0,12 % à l'achat et à la vente.

Pour une SICAV cotée qui ne figure pas sur la liste FSMA ou d'un autre régulateur EEE, le tableau donne 0,35 % pour les parts de distribution et de capitalisation, à l'achat et à la vente.

Pour un FCP coté, le tableau donne 0,12 % s'il est inscrit sur la liste FSMA ou d'un autre régulateur EEE, et 0,35 % s'il ne l'est pas.

**Important :** cette synthèse n'est pas un moteur de classification. La qualification d'un instrument doit être vérifiée pour le fonds/compartiment et la classe de parts exacts. Le ticker, la devise de cotation, le domicile du fonds ou le seul suffixe Acc/Dist ne suffisent pas à déterminer automatiquement le taux.

## Calcul du prototype

- Achat modélisé = prix d'entrée × (1 + slippage en bps) × quantité.
- Vente modélisée = prix cible × (1 − slippage en bps) × quantité.
- TOB estimée par opération = minimum(base taxable × taux choisi, plafond du taux).
- Capital engagé = achat modélisé + commission d'achat + TOB achat.
- Produit net de vente = vente modélisée − commission de vente − TOB vente.
- P&L net estimé = produit net de vente − capital engagé.
- Rendement net estimé = P&L net estimé / capital engagé.

Le calculateur utilise une devise EUR pour la V1. Il modélise le slippage en ajustant les prix d'exécution ; il ne doit donc pas ajouter une deuxième fois le spread si celui-ci est déjà inclus dans le slippage renseigné. Les commissions doivent être saisies en EUR.

Lorsque le taux TOB est « À confirmer », le prototype affiche un rendement provisoire hors TOB et le marque d'un astérisque. Il interdit de considérer la cible de rendement comme validée. La valeur « exonéré » doit être utilisée uniquement après vérification de l'exemption.

## Limites explicites

- Le calculateur ne vérifie pas automatiquement la forme juridique, la classe de parts, la liste FSMA/EEE ni le traitement fiscal du fonds.
- Les frais et commissions sont des paramètres saisis par l'utilisateur et non un tarif IBKR connecté.
- Le modèle est un scénario long uniquement (stop < entrée < objectif).
- Il ne modélise pas les gaps, les rejets/partiels d'ordres, la liquidité réelle, le change, les taxes sur plus-values ou le précompte mobilier.
- La fiscalité des plus-values et autres règles applicables en 2026 ne sont pas incluses. Ce calculateur ne représente donc pas une estimation de l'impôt global sur un trade.
- Avant une opération réelle, vérifier la fiche exacte de l'instrument, les règles en vigueur et le relevé fiscal du courtier.

## Décision de conception

La V1 ne pré-remplit jamais un taux TOB à partir d'un ticker. Le champ démarre sur « À confirmer ». Les taux et plafonds sont documentés et proposés à la sélection manuelle, mais l'utilisateur doit vérifier le classement de l'ETF concerné.