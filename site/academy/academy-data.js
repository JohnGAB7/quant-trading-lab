const ACADEMY_DATA = {
  "paths": [
    {
      "id": "foundations",
      "title": "Foundations",
      "subtitle": "Probability, statistics, returns and mathematical building blocks",
      "category": "Rendements & statistiques",
      "icon": "◉",
      "desc": "Build intuition for financial returns, distributions, uncertainty and dependence."
    },
    {
      "id": "econometrics",
      "title": "Econometrics",
      "subtitle": "Inference, regression, diagnostics and model assumptions",
      "category": "Économétrie",
      "icon": "⌁",
      "desc": "Understand statistical inference and the assumptions behind empirical models."
    },
    {
      "id": "time-series",
      "title": "Time Series",
      "subtitle": "Temporal dependence, stationarity and forecasting",
      "category": "Séries temporelles",
      "icon": "↝",
      "desc": "Explore how observations evolve through time and how temporal structure is modeled."
    },
    {
      "id": "technical-analysis",
      "title": "Technical Analysis",
      "subtitle": "Trend, momentum, volatility and price-derived indicators",
      "category": "Séries temporelles & indicateurs",
      "icon": "⌖",
      "desc": "Learn to interpret technical indicators as descriptive tools—not standalone signals."
    },
    {
      "id": "machine-learning",
      "title": "Machine Learning",
      "subtitle": "Features, validation, model complexity and learning",
      "category": "Machine Learning",
      "icon": "⌘",
      "desc": "Apply predictive modeling while managing leakage, overfitting and validation."
    },
    {
      "id": "portfolio-risk",
      "title": "Portfolio & Risk",
      "subtitle": "Diversification, drawdown, volatility and risk measures",
      "category": "Risque & portefeuille",
      "icon": "◇",
      "desc": "Measure risk and portfolio interactions beyond single-asset returns."
    },
    {
      "id": "research",
      "title": "Research & Backtesting",
      "subtitle": "Experiment design, backtests, robustness and costs",
      "category": "Backtesting & validation",
      "icon": "⚗",
      "desc": "Design credible quantitative experiments and validate them chronologically."
    }
  ],
  "topics": [
    {
      "category": "Séries temporelles & indicateurs",
      "title": "Moyenne mobile simple (SMA)",
      "formula": "SMAₙ(t)=1/n Σᵢ₌₀ⁿ⁻¹ P(t−i)",
      "intuition": "Lisse le bruit en donnant le même poids aux n dernières observations. La SMA est retardée.",
      "application": "Le scanner compare le cours aux SMA20, SMA50 et SMA200. Distinguer prix au-dessus des moyennes et alignement SMA20>SMA50>SMA200.",
      "limitations": "Retard, faux signaux dans les marchés latéraux; le choix de fenêtre influence les résultats.",
      "python": "close.rolling(20,min_periods=20).mean()"
    },
    {
      "category": "Séries temporelles & indicateurs",
      "title": "EMA (moyenne exponentielle)",
      "formula": "EMAₜ=αPₜ+(1−α)EMAₜ₋₁ ; α=2/(n+1)",
      "intuition": "Donne davantage de poids aux observations récentes; plus réactive qu'une SMA comparable.",
      "application": "Comparer les tendances, calculer MACD.",
      "limitations": "Initialisation et paramètre sensibles; reste un indicateur retardé.",
      "python": "close.ewm(span=20,adjust=False).mean()"
    },
    {
      "category": "Séries temporelles & indicateurs",
      "title": "Rolling mean / median / std",
      "formula": "Statistique calculée sur une fenêtre mobile de n observations.",
      "intuition": "Décrit l'évolution locale d'une statistique plutôt que l'échantillon complet.",
      "application": "Rolling mean, median, quantiles et volatilité pour suivre les régimes.",
      "limitations": "Fenêtres courtes = bruit; fenêtres longues = retard.",
      "python": "close.rolling(20).median()"
    },
    {
      "category": "Séries temporelles & indicateurs",
      "title": "Croisements & alignement SMA",
      "formula": "SMA20>SMA50>SMA200; condition prix>SMA20,50,200 séparée.",
      "intuition": "Ordre des moyennes et croisements décrivent tendances à différents horizons.",
      "application": "Améliorer la mesure du trend en séparant alignement, pente et position du prix.",
      "limitations": "Signaux tardifs, whipsaws; ne pas en faire des ordres autonomes.",
      "python": ""
    },
    {
      "category": "Séries temporelles & indicateurs",
      "title": "Momentum & ROC",
      "formula": "ROCₙ=Pₜ/Pₜ₋ₙ−1",
      "intuition": "Mesure la performance passée sur un horizon.",
      "application": "Le score utilise momentum 3 et 6 mois; scanner affiche 1/3/6/12 mois.",
      "limitations": "Momentum peut se retourner; paramètres à valider hors échantillon.",
      "python": "close.pct_change(63)"
    },
    {
      "category": "Séries temporelles & indicateurs",
      "title": "RSI (Wilder)",
      "formula": "RSI=100−100/(1+RS), RS=avg gains/avg losses",
      "intuition": "Compare l'ampleur des gains et pertes récents; varie de 0 à 100.",
      "application": "Contextualiser momentum, pullback ou extension; RSI élevé peut persister en tendance.",
      "limitations": "70/30 ne sont pas universels; RSI seul ne détecte pas un plafond.",
      "python": "Calculer avec moyennes lissées de Wilder."
    },
    {
      "category": "Séries temporelles & indicateurs",
      "title": "MACD",
      "formula": "MACD=EMA12−EMA26; signal=EMA9(MACD); histogramme=MACD−signal",
      "intuition": "Compare deux dynamiques exponentielles et leur évolution.",
      "application": "Explorer accélération/décélération du momentum.",
      "limitations": "Retard, faux croisements et paramètres sensibles.",
      "python": ""
    },
    {
      "category": "Séries temporelles & indicateurs",
      "title": "Bollinger Bands",
      "formula": "SMAₙ ± k·σₙ (souvent n=20, k=2)",
      "intuition": "Enveloppe qui s'élargit ou se contracte avec la dispersion récente.",
      "application": "Compression de volatilité et position relative du cours.",
      "limitations": "Sortie de bande n'est pas automatiquement retournement; normalité pas garantie.",
      "python": ""
    },
    {
      "category": "Séries temporelles & indicateurs",
      "title": "ATR & True Range",
      "formula": "TR=max(H−L,|H−Cₜ₋₁|,|L−Cₜ₋₁|); ATR=lissage TR",
      "intuition": "Amplitude de mouvement, incluant les gaps, sans direction.",
      "application": "Comparer amplitude; ATR%=ATR/P pour comparaison entre ETF.",
      "limitations": "ATR brut est exprimé en prix; le choix du lissage varie.",
      "python": ""
    },
    {
      "category": "Rendements & statistiques",
      "title": "Rendement simple",
      "formula": "Rₜ=Pₜ/Pₜ₋₁−1",
      "intuition": "Variation relative entre deux périodes.",
      "application": "Rendements journaliers, mensuels, cumulés et win rate.",
      "limitations": "Ne s'additionne pas exactement dans le temps; dividendes et ajustements à considérer.",
      "python": "close.pct_change()"
    },
    {
      "category": "Rendements & statistiques",
      "title": "Rendement logarithmique",
      "formula": "rₜ=ln(Pₜ/Pₜ₋₁)",
      "intuition": "Les log-rendements s'additionnent dans le temps et sont pratiques en modélisation.",
      "application": "Analyse statistique et volatilité.",
      "limitations": "Diffère du rendement simple pour fortes variations.",
      "python": "np.log(close/close.shift(1))"
    },
    {
      "category": "Rendements & statistiques",
      "title": "Rendement composé & annualisation",
      "formula": "Rcum=Π(1+Rₜ)−1; CAGR=(1+Rcum)^(N/T)−1",
      "intuition": "Le compounding multiplie les facteurs de rendement.",
      "application": "Comparer horizons, mais annualiser avec une fréquence et durée explicites.",
      "limitations": "Annualiser une courte période peut être trompeur.",
      "python": ""
    },
    {
      "category": "Rendements & statistiques",
      "title": "Moyenne, médiane & quantiles",
      "formula": "Moyenne=Σxᵢ/n; médiane=quantile 0.5",
      "intuition": "Moyenne utilise toutes les observations; médiane résiste davantage aux extrêmes.",
      "application": "Décrire distributions de rendements et mois typiques.",
      "limitations": "La moyenne est sensible aux outliers et queues lourdes.",
      "python": "series.mean(); series.median()"
    },
    {
      "category": "Rendements & statistiques",
      "title": "Variance & écart-type",
      "formula": "s²=Σ(xᵢ−x̄)²/(n−1); s=√s²",
      "intuition": "Dispersion autour de la moyenne.",
      "application": "Volatilité réalisée; annualisation conventionnelle daily σ×√252.",
      "limitations": "Risque symétrique; annualisation dépend de l'hypothèse de dépendance.",
      "python": "returns.std()"
    },
    {
      "category": "Rendements & statistiques",
      "title": "Skewness & kurtosis",
      "formula": "Moments centrés d'ordre 3 et 4 standardisés",
      "intuition": "Décrivent asymétrie et poids des queues.",
      "application": "Diagnostiquer distributions et risque extrême.",
      "limitations": "Instables sur petits échantillons; préciser kurtosis vs excess kurtosis.",
      "python": "returns.skew(); returns.kurt()"
    },
    {
      "category": "Rendements & statistiques",
      "title": "Z-score & standardisation",
      "formula": "z=(x−μ)/σ",
      "intuition": "Exprime une observation en écarts-types par rapport à une référence.",
      "application": "Comparer extension du prix à son historique ou standardiser features.",
      "limitations": "Outliers, changements de régime et non-normalité fragilisent l'interprétation.",
      "python": "(x-x.mean())/x.std()"
    },
    {
      "category": "Rendements & statistiques",
      "title": "Covariance & corrélation",
      "formula": "ρxy=Cov(X,Y)/(σxσy), −1≤ρ≤1",
      "intuition": "Mesure co-mouvement linéaire, pas causalité.",
      "application": "Diversification, overlap et dépendance entre ETFs/holdings.",
      "limitations": "Instable selon régime; ne décrit pas bien dépendance dans les queues.",
      "python": "returns.corr()"
    },
    {
      "category": "Rendements & statistiques",
      "title": "Bootstrap & intervalles de confiance",
      "formula": "Rééchantillonner pour approximer la distribution d'une statistique.",
      "intuition": "Approche empirique de l'incertitude sans forte hypothèse paramétrique.",
      "application": "IC de moyenne, Sharpe ou écarts; blocs pour données temporelles.",
      "limitations": "Bootstrap iid détruit autocorrélation; régime non stationnaire reste problématique.",
      "python": ""
    },
    {
      "category": "Économétrie",
      "title": "Régression linéaire & OLS",
      "formula": "y=Xβ+ε; β̂=(X'X)⁻¹X'y",
      "intuition": "OLS minimise la somme des carrés des résidus.",
      "application": "Estimer facteurs, beta ou relations entre variables.",
      "limitations": "Causalité exige conditions fortes; spécification et erreurs standards comptent.",
      "python": "statsmodels.OLS(y,X).fit()"
    },
    {
      "category": "Économétrie",
      "title": "Gauss–Markov",
      "formula": "Linéarité, rang complet, exogénéité, homoscédasticité, erreurs non corrélées.",
      "intuition": "Sous ces conditions OLS est BLUE; normalité non nécessaire pour ce résultat.",
      "application": "Diagnostiquer les conditions d'interprétation.",
      "limitations": "Séries financières peuvent violer hétéroscédasticité/dépendance; exogénéité délicate.",
      "python": ""
    },
    {
      "category": "Économétrie",
      "title": "Multicolinéarité & VIF",
      "formula": "VIFⱼ=1/(1−Rⱼ²)",
      "intuition": "Redondance entre features augmente incertitude sur coefficients.",
      "application": "Diagnostiquer features corrélées (momentums, indicateurs prix).",
      "limitations": "Ne biaise pas automatiquement OLS, mais rend coefficients instables.",
      "python": ""
    },
    {
      "category": "Économétrie",
      "title": "Hétéroscédasticité: BP & White",
      "formula": "Var(εₜ|Xₜ) non constante",
      "intuition": "La variance des erreurs dépend du temps ou des covariables.",
      "application": "Tests diagnostiques, SE robustes, modèle de variance.",
      "limitations": "Tests sensibles; dépendance temporelle et spécification comptent.",
      "python": ""
    },
    {
      "category": "Économétrie",
      "title": "Autocorrélation & Durbin–Watson",
      "formula": "DW≈2(1−ρ̂₁)",
      "intuition": "Erreurs peuvent être dépendantes d'une période à l'autre.",
      "application": "Diagnostics de résidus; compléter par ACF et tests adaptés.",
      "limitations": "Restrictions du DW; ne couvre pas toutes les dépendances.",
      "python": ""
    },
    {
      "category": "Économétrie",
      "title": "Newey–West (HAC)",
      "formula": "Covariance robuste à hétéroscédasticité et autocorrélation jusqu'à un lag.",
      "intuition": "Ajuste les erreurs standards pour la dépendance temporelle.",
      "application": "Inference sur régressions rendements/facteurs.",
      "limitations": "Bandwidth, taille échantillon; ne corrige pas modèle mal spécifié.",
      "python": ""
    },
    {
      "category": "Économétrie",
      "title": "Tests, t-stat & p-values",
      "formula": "t=β̂/SE; p-value sous H₀ pour résultat aussi extrême",
      "intuition": "Compatibilité des données avec H₀ sous conditions du test.",
      "application": "Mesurer incertitude, distinguer significance et importance économique.",
      "limitations": "P-value n'est pas P(H₀ vraie); tests multiples augmentent faux positifs.",
      "python": ""
    },
    {
      "category": "Séries temporelles",
      "title": "Stationnarité",
      "formula": "E(Xₜ)=μ; Var(Xₜ)=σ²; Cov(Xₜ,Xₜ₋ₖ)=γ(k) pour stationnarité faible",
      "intuition": "Moments et autocovariance ne dépendent pas du temps.",
      "application": "Examiner rendements, prix, résidus et stabilité.",
      "limitations": "Prix souvent non stationnaires; rendements peuvent changer de régime.",
      "python": ""
    },
    {
      "category": "Séries temporelles",
      "title": "ACF & PACF",
      "formula": "ACF(k)=Corr(Xₜ,Xₜ₋ₖ); PACF relation lag k après contrôle des lags intermédiaires",
      "intuition": "Visualisent dépendance temporelle.",
      "application": "Identification exploratoire AR/MA et diagnostics résidus.",
      "limitations": "Multiple lags et bandes approximatives; pas un substitut à validation.",
      "python": ""
    },
    {
      "category": "Séries temporelles",
      "title": "ADF & KPSS",
      "formula": "ADF H₀: racine unitaire; KPSS H₀: stationnarité",
      "intuition": "Tests complémentaires avec hypothèses nulles opposées.",
      "application": "Explorer stationnarité avant modélisation.",
      "limitations": "Puissance faible, ruptures et choix de constante/tendance influencent conclusions.",
      "python": ""
    },
    {
      "category": "Séries temporelles",
      "title": "AR, MA, ARMA & ARIMA",
      "formula": "AR dépend de lags; MA de chocs passés; ARIMA(p,d,q) ajoute différenciation",
      "intuition": "Modèles linéaires de dépendance et prévision.",
      "application": "Baselines à comparer; validation temporelle.",
      "limitations": "Marchés difficiles à prévoir; vérifier résidus et out-of-sample.",
      "python": ""
    },
    {
      "category": "Séries temporelles",
      "title": "Cointégration & ECM",
      "formula": "Combinaison de séries I(1) stationnaire ⇒ relation long terme potentielle",
      "intuition": "Séries non stationnaires peuvent partager une relation d'équilibre.",
      "application": "Relations long terme entre actifs/facteurs; Engle–Granger/Johansen.",
      "limitations": "Pas causalité; relation peut se rompre; cadre de test strict.",
      "python": ""
    },
    {
      "category": "Séries temporelles",
      "title": "ARCH & GARCH",
      "formula": "GARCH(1,1): σₜ²=ω+αεₜ₋₁²+βσₜ₋₁²",
      "intuition": "Modélise clustering de volatilité.",
      "application": "Forecast volatility et comparer à rolling vol.",
      "limitations": "Distribution, asymétrie, paramètres et changements de régime.",
      "python": ""
    },
    {
      "category": "Machine Learning",
      "title": "Feature engineering & leakage",
      "formula": "Feature à t ne doit utiliser que l'information disponible à t",
      "intuition": "Variables informatives; leakage produit performances artificielles.",
      "application": "Rolling features, labels, scalers et sélection avec alignement temporel strict.",
      "limitations": "Leakage peut venir labels, preprocessing, univers survivant ou révisions.",
      "python": ""
    },
    {
      "category": "Machine Learning",
      "title": "Train/validation/test temporel",
      "formula": "Train → validation → test dans l'ordre chronologique",
      "intuition": "Évalue généralisation vers le futur, pas interpolation.",
      "application": "Walk-forward ou expanding window.",
      "limitations": "Holdout unique peut être un régime; garder test final intact.",
      "python": ""
    },
    {
      "category": "Machine Learning",
      "title": "Ridge & Lasso",
      "formula": "Ridge: RSS+λΣβ²; Lasso: RSS+λΣ|β|",
      "intuition": "Pénalise complexité; Ridge shrinkage, Lasso sélection partielle.",
      "application": "Features nombreuses/corrélées; λ par validation chronologique.",
      "limitations": "Standardiser; ne jamais choisir λ sur test; coefficients modifiés.",
      "python": ""
    },
    {
      "category": "Machine Learning",
      "title": "Random Forest & Gradient Boosting",
      "formula": "Ensembles d'arbres: bagging ou boosting séquentiel",
      "intuition": "Capturent interactions et non-linéarités.",
      "application": "Benchmark ML après baseline simple.",
      "limitations": "Overfit, stabilité, calibration, petit dataset et leakage.",
      "python": ""
    },
    {
      "category": "Machine Learning",
      "title": "SHAP & importance",
      "formula": "Attributions de contribution inspirées des valeurs de Shapley",
      "intuition": "Explique contribution de features à une prédiction.",
      "application": "Diagnostic modèle et stabilité des explications.",
      "limitations": "Importance ≠ causalité; corrélations/background affectent attribution.",
      "python": ""
    },
    {
      "category": "Risque & portefeuille",
      "title": "Maximum Drawdown",
      "formula": "DDₜ=Pₜ/peakₜ−1; MDD=min DDₜ",
      "intuition": "Perte depuis sommet antérieur jusqu'au creux.",
      "application": "Drawdown scanner/backtest; analyser durée de récupération.",
      "limitations": "Sample-dependent; ne prédit pas la perte maximale future.",
      "python": ""
    },
    {
      "category": "Risque & portefeuille",
      "title": "Sharpe, Sortino & Calmar",
      "formula": "Sharpe=(Rp−Rf)/σ; Sortino=excess/downside deviation; Calmar=CAGR/|MDD|",
      "intuition": "Performance rapportée à différentes mesures de risque.",
      "application": "Comparer stratégies nettes de coûts et sur périodes comparables.",
      "limitations": "Sample, annualisation, Rf, autocorrélation et distributions non normales.",
      "python": ""
    },
    {
      "category": "Risque & portefeuille",
      "title": "VaR & Expected Shortfall",
      "formula": "VaRα=quantile des pertes; ESα=moyenne pertes au-delà de VaR",
      "intuition": "VaR seuil; ES gravité moyenne de la queue.",
      "application": "Comparer distributions de pertes et scénarios.",
      "limitations": "VaR ne décrit pas taille des pertes extrêmes; estimation dépend du modèle.",
      "python": ""
    },
    {
      "category": "Risque & portefeuille",
      "title": "Beta, tracking error & diversification",
      "formula": "β=Cov(Ri,Rm)/Var(Rm); TE=std(Rp−Rb)",
      "intuition": "Sensibilité au benchmark et dispersion relative; diversification dépend co-mouvements.",
      "application": "Overlap, exposition marché et contribution risque.",
      "limitations": "Corrélations/beta changent; labels géographiques ne garantissent pas diversification.",
      "python": ""
    },
    {
      "category": "Backtesting & validation",
      "title": "Backtest sans look-ahead",
      "formula": "Signal après clôture t; exécution simulée au plus tôt t+1",
      "intuition": "Respect de disponibilité de l'information et faisabilité.",
      "application": "Lab: signal daily close, next session, coûts/spread/slippage/taxes.",
      "limitations": "Prix simplifié, survivorship, data revisions, liquidité et gaps.",
      "python": ""
    },
    {
      "category": "Backtesting & validation",
      "title": "Coûts, spread & slippage",
      "formula": "Rnet≈Rgross−commissions−spread−slippage−taxes",
      "intuition": "Un signal brut peut devenir non rentable après coûts.",
      "application": "Scénarios base/conservateur/stress, turnover et liquidité ETF.",
      "limitations": "Coûts varient venue, taille, volatilité, devise et fiscalité.",
      "python": ""
    },
    {
      "category": "Backtesting & validation",
      "title": "Walk-forward & robustness",
      "formula": "Fit sur passé → test sur période suivante → décaler fenêtre",
      "intuition": "Teste stabilité et régimes différents.",
      "application": "Valider scores, seuils extension et features.",
      "limitations": "Multiples essais = overfit; documenter et garder holdout.",
      "python": ""
    },
    {
      "category": "Backtesting & validation",
      "title": "Biais de sélection & tests multiples",
      "formula": "Nombre de tests ↑ ⇒ faux positifs potentiels ↑; contrôler FDR (BH)",
      "intuition": "Résultat choisi parmi nombreux essais peut être dû au hasard.",
      "application": "Seasonality: p-values brutes/ajustées; journal des expérimentations.",
      "limitations": "Correction ne supprime data snooping, dépendance ou survivorship.",
      "python": ""
    }
  ]
};
