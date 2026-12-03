(() => {
  const $ = id => document.getElementById(id);
  const fields = ["ticker","currency","entry","quantity","target","stop","buy-fee","sell-fee","tob-rate","slippage","target-net","risk-budget"];
  const money = (value, currency) => new Intl.NumberFormat("fr-BE",{style:"currency",currency,maximumFractionDigits:2}).format(value);
  const pct = value => new Intl.NumberFormat("fr-BE",{style:"percent",minimumFractionDigits:2,maximumFractionDigits:2}).format(value);
  const number = id => Number($(id).value);
  const capForRate = rate => rate === 0.0012 ? 1300 : rate === 0.0035 ? 1600 : rate === 0.0132 ? 4000 : Infinity;
  const tax = (notional, rate) => rate === "unknown" ? null : Math.min(notional * Number(rate), capForRate(Number(rate)));
  function calculate(event) {
    if (event) event.preventDefault();
    const entry=number("entry"), qty=number("quantity"), target=number("target"), stop=number("stop");
    const buyFee=number("buy-fee"), sellFee=number("sell-fee"), slip=number("slippage")/10000;
    const rate=$("tob-rate").value, currency="EUR";
    const targetNet=number("target-net")/100, riskBudget=number("risk-budget");
    if (![entry,qty,target,stop,buyFee,sellFee,slip,targetNet,riskBudget].every(Number.isFinite) || entry<=0 || qty<=0 || target<=0 || stop<=0 || buyFee<0 || sellFee<0 || target<=entry || stop>=entry || slip<0) {
      $("eligibility").textContent="Vérifie les niveaux : scénario long attendu avec stop < entrée < objectif.";
      return;
    }
    const buyExec=entry*(1+slip), targetExec=target*(1-slip), stopExec=stop*(1-slip);
    const buyGross=entry*qty, buyNotional=buyExec*qty, targetNotional=targetExec*qty, stopNotional=stopExec*qty;
    const buySlippage=buyNotional-buyGross, targetSlippage=(target-targetExec)*qty, stopSlippage=(stop-stopExec)*qty;
    const buyTob=tax(buyNotional,rate), sellTob=tax(targetNotional,rate), stopTob=tax(stopNotional,rate);
    const taxKnown=buyTob!==null && sellTob!==null;
    const stopTaxKnown=buyTob!==null && stopTob!==null;
    const invested=buyNotional+buyFee+(buyTob??0);
    const exitNet=targetNotional-sellFee-(sellTob??0);
    const netPnl=exitNet-invested;
    const provisionalReturn=netPnl/invested;
    const totalCosts=buyFee+sellFee+buySlippage+targetSlippage+(buyTob??0)+(sellTob??0);
    const stopExit=stopNotional-sellFee-(stopTob??0);
    const stopPnl=stopExit-invested;
    const stopLoss=Math.max(0,-stopPnl);
    const netKnown=taxKnown;
    $("net-return").textContent=pct(provisionalReturn)+(netKnown?"":"*");
    $("net-return").className="wb-big "+(provisionalReturn>=targetNet?"positive":provisionalReturn>=0?"":"negative");
    $("net-pnl").textContent=money(netPnl,currency)+(netKnown?"":"*");
    $("total-costs").textContent=money(totalCosts,currency)+(netKnown?"":"*");
    $("capital").textContent=money(invested,currency)+(netKnown?"":"*");
    $("stop-loss").textContent=money(stopLoss,currency)+(stopTaxKnown?"":"*");
    const targetReached=provisionalReturn>=targetNet;
    let status;
    if(!netKnown) status="TOB à confirmer : rendement affiché provisoire, cible non validable.";
    else if(!targetReached) status="La cible de rendement net n'est pas atteinte.";
    else if(stopLoss>riskBudget) status="Cible atteinte, mais risque au stop supérieur au budget.";
    else status="Cible atteinte sur hypothèses ; scénario à valider, pas un signal.";
    $("eligibility").textContent=status;
    $("cost-breakdown").innerHTML=[
      ["Slippage achat",money(buySlippage,currency)],
      ["Commission achat",money(buyFee,currency)],
      ["TOB achat",buyTob===null?"À confirmer":money(buyTob,currency)],
      ["Slippage sortie objectif",money(targetSlippage,currency)],
      ["Commission vente",money(sellFee,currency)],
      ["TOB vente",sellTob===null?"À confirmer":money(sellTob,currency)],
      ["Total des coûts connus",money(totalCosts,currency)]
    ].map(([label,value])=>"<div><span>"+label+"</span><strong>"+value+"</strong></div>").join("");
    const rr=stopLoss>0?netPnl/stopLoss:null;
    const lines=[
      "<p><strong>"+$("ticker").value.toUpperCase()+"</strong> · achat "+qty+" unités.</p>",
      "<p>Exécution achat modélisée : "+money(buyExec,currency)+" ; sortie objectif : "+money(targetExec,currency)+" ; sortie stop : "+money(stopExec,currency)+".</p>",
      "<p>Rendement net estimé : <strong>"+pct(provisionalReturn)+"</strong>"+(netKnown?"":" avant TOB confirmée")+".</p>",
      "<p>Perte estimée au stop : <strong>"+money(stopLoss,currency)+"</strong> ; budget saisi : "+money(riskBudget,currency)+".</p>",
      "<p>Ratio gain net / perte au stop : <strong>"+(rr===null?"—":rr.toFixed(2)+"x")+"</strong>.</p>",
      "<p>"+(stopLoss>riskBudget?"Le risque dépasse le budget saisi.":"Le risque estimé reste dans le budget saisi.")+"</p>",
      "<p>Ce résultat ne prend pas en compte le risque de gap, la liquidité réelle, ni les autres taxes non saisies.</p>"
    ];
    $("scenario-review").innerHTML=lines.join("");
  }
  $("trade-form").addEventListener("submit",calculate);
  $("trade-form").addEventListener("reset",()=>setTimeout(()=>{ $("net-return").textContent="—";$("eligibility").textContent="Complète les paramètres TOB pour calculer.";$("cost-breakdown").textContent="Renseigne les paramètres pour afficher le détail.";$("scenario-review").textContent="L'analyse apparaîtra après calcul.";["net-pnl","total-costs","capital","stop-loss"].forEach(id=>$(id).textContent="—");},0));
  fields.forEach(id=>$(id).addEventListener("change",()=>{if($("net-return").textContent!=="—")calculate()}));
})();