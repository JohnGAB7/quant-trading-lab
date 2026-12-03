# Méthodologie — estimation de TOB belge dans le Trading Workbench

Vérification documentaire : 3 décembre 2026.

## Sources officielles

- [Wikifin / FSMA — Les taxes sur vos investissements belges](https://www.wikifin.be/fr/impots-emploi-et-revenus/declaration-dimpots/vos-revenus-mobiliers/les-taxes-sur-vos) — page indiquant une mise à jour au 27 janvier 2026.
- [SPF Finances — Taxe sur les opérations de bourse](https://finances.belgium.be/fr/experts_partenaires/investisseurs/taxe-sur-les-op%C3%A9rations-de-bourse) — assujettissement, redevables et plafonds.
- [FSMA](https://www.fsma.be/fr) — listes des organismes de placement collectif et compartiments.

## Taux généraux et plafonds repris dans le prototype

| Taux | Plafond par opération |
|---:|---:|
| 0,12 % | 1 300 € |
| 0,35 % | 1 600 € |
| 1,32 % | 4 000 € |

Le plafond s'applique par opération taxable ; achat et vente sont donc calculés séparément.

## Classification des SICAV et FCP cotés

Selon le tableau Wikifin/FSMA consulté :
- SICAV cotée inscrite sur la liste FSMA ou auprès d'un autre régulateur EEE : parts de distribution 0,12 % ; parts de capitalisation figurant sur la liste FSMA 1,32 % ; parts de capitalisation relevant d'un autre régulateur EEE 0,12 %, à l'achat comme à la vente.
- SICAV cotée non inscrite sur la liste FSMA ou d'un autre régulateur EEE : 0,35 % pour les parts de distribution et de capitalisation, à l'achat comme à la vente.
- FCP coté inscrit sur la liste FSMA ou auprès d'un autre régulateur EEE : 0,12 % ; FCP coté non inscrit : 0,35 %, à l'achat comme à la vente.
- Les ETF sont traités selon leur forme juridique (SICAV ou FCP) ; il faut donc consulter le régime correspondant.

**Aucun taux n'est déduit automatiquement du ticker, du domicile du fonds, du listing ou du seul suffixe Acc/Dist.** La classification doit être confirmée pour le compartiment et la classe de parts exacts, à partir de la documentation du fonds et des listes FSMA, et si nécessaire auprès du courtier.

## Comportement du prototype

- L'utilisateur saisit le taux et le plafond ou utilise un préréglage indicatif (0,12 % / 1 300 €, 0,35 % / 1 600 €, 1,32 % / 4 000 €).
- Le préréglage ne vaut pas confirmation. La case de confirmation reste décochée après sélection.
- La TOB est incluse uniquement si l'utilisateur coche explicitement la confirmation après vérification de l'instrument.
- Si elle n'est pas confirmée, le résultat est intitulé « avant TOB » et la cible +5 % net n'est pas considérée comme validée.
- Le calcul s'applique séparément à l'achat et à la vente, avec le plafond correspondant.

## Limites

Le calculateur n'est pas un moteur fiscal certifié. Il n'identifie pas la forme juridique, la classe de parts, le statut d'enregistrement FSMA/EEE, ni l'application effective par le broker. Il ne calcule pas l'imposition éventuelle des plus-values, le précompte mobilier, les frais de change ou les taxes non saisies. Les paramètres du courtier doivent être confirmés avant toute opération réelle.