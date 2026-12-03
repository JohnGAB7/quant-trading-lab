(() => {
  "use strict";
  const STORAGE_KEY = "qtl.marketIntelligence.events.v1";
  const mechanisms = {
    rates: [
      ["Discount rate","Une baisse des taux attendus peut soutenir les valorisations, surtout celles des actifs à duration longue ; une hausse peut peser sur leurs multiples."],
      ["Courbe & crédit","Les taux souverains influencent le coût du financement, les marges bancaires et l'attrait relatif des obligations. La pente de courbe compte autant que le niveau."],
      ["Change & flux","Un différentiel de taux peut influencer les devises et les flux internationaux, mais le mouvement dépend aussi des anticipations déjà intégrées."]
    ],
    inflation: [
      ["Pouvoir d'achat & marges","Une inflation supérieure aux attentes peut comprimer le revenu réel ou augmenter les coûts ; le pouvoir de fixation des prix des entreprises change l'effet."],
      ["Réaction des banques centrales","Une surprise inflationniste peut modifier les anticipations de taux, les rendements obligataires et les multiples actions."],
      ["Composition","Énergie, services, salaires et biens n'ont pas les mêmes implications. Comparer inflation globale, sous-jacente et dynamique séquentielle."]
    ],
    growth: [
      ["Bénéfices","Une croissance plus forte peut soutenir les revenus et bénéfices, mais une économie trop robuste peut aussi repousser les baisses de taux."],
      ["Emploi & consommation","L'emploi influence les revenus des ménages et la demande ; surveiller salaires, heures travaillées et révisions, pas seulement le taux de chômage."],
      ["Régime macro","Distinguer croissance qui accélère avec inflation maîtrisée et croissance qui réaccélère avec pression sur les prix."]
    ],
    energy: [
      ["Inflation & coûts","Une hausse de l'énergie peut soutenir certains producteurs mais peser sur transport, industrie et consommation via les coûts."],
      ["Termes de l'échange","Les importateurs et exportateurs d'énergie peuvent réagir différemment ; l'exposition géographique des ETF est déterminante."],
      ["Offre, demande, stocks","Distinguer choc d'offre, demande cyclique, décisions de production et niveaux de stocks avant d'interpréter le mouvement."]
    ],
    geopolitics: [
      ["Prime de risque","Une escalade peut augmenter l'incertitude et la prime de risque, mais les réactions varient selon la durée, la zone et l'exposition réelle."],
      ["Commerce & chaînes d'approvisionnement","Tarifs, sanctions et restrictions peuvent redistribuer coûts et parts de marché entre régions et secteurs."],
      ["Réponse politique","Budgets, sanctions, subventions et réglementation peuvent modifier les gagnants et perdants ; suivre les textes adoptés, pas uniquement les annonces."]
    ],
    earnings: [
      ["Résultats vs attentes","Le marché réagit souvent à l'écart par rapport au consensus et aux perspectives, pas seulement au bénéfice publié."],
      ["Guidance & marges","Prévisions, carnet de commandes, coûts, marges et génération de trésorerie peuvent compter davantage que le chiffre d'affaires."],
      ["Diffusion sectorielle","Un résultat individuel n'est pas automatiquement représentatif d'un secteur ; vérifier poids de l'entreprise et concentration de l'ETF."]
    ],
    currency: [
      ["Traduction des rendements","Une devise de cotation différente de la devise d'exposition peut modifier le rendement de l'investisseur non couvert."],
      ["Compétitivité & bénéfices","Une devise plus faible peut aider certains exportateurs et augmenter le coût des importations ; l'effet varie par entreprise."],
      ["Taux & risque","Le change réagit aux différentiels de taux, à la croissance relative et aux flux de refuge. Un mouvement peut avoir plusieurs causes simultanées."]
    ]
  };
  const $ = id => document.getElementById(id);
  const esc = value => String(value ?? "").replace(/[&<>"']/g, ch => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[ch]));
  const read = () => { try { const v=JSON.parse(localStorage.getItem(STORAGE_KEY)||"[]"); return Array.isArray(v)?v:[]; } catch { return []; } };
  const write = events => localStorage.setItem(STORAGE_KEY,JSON.stringify(events));
  const renderMechanism = () => {
    const key=$("mechanism-select").value;
    $("mechanism-panel").innerHTML=mechanisms[key].map(([title,body],i)=>`<article class="mechanism-card"><small>Canal 0${i+1}</small><h3>${esc(title)}</h3><p>${esc(body)}</p></article>`).join("");
  };
  const renderEvents = () => {
    const category=$("filter-category").value, query=$("filter-text").value.trim().toLocaleLowerCase("fr");
    const rows=read().filter(e=>(category==="all"||e.category===category)&&(!query||[e.fact,e.interpretation,e.assets,e.region,e.category].join(" ").toLocaleLowerCase("fr").includes(query)));
    if(!rows.length){$("event-list").innerHTML='<p class="mi-empty">Aucun événement ne correspond au filtre. Les données restent locales à ce navigateur.</p>';return;}
    $("event-list").innerHTML=rows.sort((a,b)=>b.createdAt.localeCompare(a.createdAt)).map(e=>`<article class="event-card" data-id="${esc(e.id)}"><header><div><h3>${esc(e.category)} · ${esc(e.region)}</h3><div class="event-meta">Publié le ${esc(e.publishedAt.replace("T"," "))} · Enregistré le ${esc(e.createdAt.replace("T"," ").slice(0,16))}</div></div><span class="event-tag">${esc(e.impact)} · ${esc(e.confidence)}</span></header><p class="fact"><strong>Fait :</strong> ${esc(e.fact)}</p>${e.actual||e.consensus?`<p><strong>Publié / consensus :</strong> ${esc(e.actual||"—")} / ${esc(e.consensus||"—")}</p>`:""}<p class="interpretation"><strong>Interprétation :</strong> ${esc(e.interpretation||"Non renseignée")}</p><p><strong>Actifs :</strong> ${esc(e.assets||"À déterminer")} · <strong>Horizon :</strong> ${esc(e.horizon)}</p><p><strong>Contre-argument :</strong> ${esc(e.counter||"Non renseigné")}</p><footer><a href="${esc(e.source)}" target="_blank" rel="noopener noreferrer">Ouvrir la source ↗</a><button type="button" class="event-delete" data-delete="${esc(e.id)}">Supprimer</button></footer></article>`).join("");
  };
  $("mechanism-select").addEventListener("change",renderMechanism);
  $("filter-category").addEventListener("change",renderEvents);
  $("filter-text").addEventListener("input",renderEvents);
  $("event-form").addEventListener("submit",event=>{
    event.preventDefault();
    const f=new FormData(event.currentTarget), entry=Object.fromEntries(f.entries());
    const date=new Date(entry.publishedAt);
    if(!Number.isFinite(date.getTime())){$("event-feedback").textContent="Date de publication invalide.";return;}
    let sourceUrl;
    try { sourceUrl=new URL(entry.source); } catch { $("event-feedback").textContent="URL source invalide."; return; }
    if(!["https:","http:"].includes(sourceUrl.protocol)){$("event-feedback").textContent="La source doit utiliser HTTP ou HTTPS.";return;}
    entry.source=sourceUrl.href;
    const item={...entry,id:globalThis.crypto?.randomUUID?.()||String(Date.now()),createdAt:new Date().toISOString()};
    try {const events=read();events.push(item);write(events);event.currentTarget.reset();$("event-feedback").textContent="Événement enregistré sur cet appareil.";renderEvents();}
    catch {$("event-feedback").textContent="Stockage indisponible : exporte ou vérifie les paramètres du navigateur.";}
  });
  $("event-list").addEventListener("click",event=>{
    const button=event.target.closest("[data-delete]");if(!button)return;
    write(read().filter(e=>e.id!==button.dataset.delete));renderEvents();
  });
  $("export-events").addEventListener("click",()=>{
    const blob=new Blob([JSON.stringify({exportedAt:new Date().toISOString(),events:read()},null,2)],{type:"application/json"});
    const url=URL.createObjectURL(blob),a=document.createElement("a");a.href=url;a.download="quant-trading-market-events.json";a.click();URL.revokeObjectURL(url);
  });
  $("clear-events").addEventListener("click",()=>{
    if(!read().length)return;
    if(window.confirm("Effacer tous les événements enregistrés sur cet appareil ? Cette action est irréversible sans export.")){write([]);renderEvents();}
  });
  renderMechanism();renderEvents();
})();