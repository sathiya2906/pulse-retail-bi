fetch('./data.json').then((r) => r.json()).then((d) => {
  document.getElementById('kpis').innerHTML = `
    <div class="kpi"><div class="val">$${d.kpis.total_mrr.toLocaleString()}</div><div class="lbl">Cumulative MRR</div></div>
    <div class="kpi"><div class="val">${d.kpis.invoices.toLocaleString()}</div><div class="lbl">Invoices Analyzed</div></div>
    <div class="kpi"><div class="val">$${d.kpis.avg_arpu}</div><div class="lbl">Avg Invoice ARPU</div></div>
    <div class="kpi"><div class="val">${d.kpis.churn_pct}%</div><div class="lbl">Churn Rate</div></div>
  `;
  const maxMrr = Math.max(...d.monthly.map((m) => m.mrr));
  document.getElementById('monthlyChart').innerHTML = d.monthly.map((m) => `
    <div class="bar-col" title="${m.month}: $${m.mrr.toLocaleString()} (${m.churn_rate}% churn)">
      <div class="bar" style="height:${Math.round((m.mrr / maxMrr) * 100)}%"></div>
      <span class="bar-lbl">${m.month.slice(5)}</span>
    </div>
  `).join('');
  document.getElementById('planTable').innerHTML =
    '<tr><th>Plan</th><th>MRR</th><th>Count</th><th>Churn</th></tr>' +
    d.by_plan.map((p) => `<tr><td>${p.plan}</td><td>$${p.mrr.toLocaleString()}</td><td>${p.count}</td><td>${p.churn_rate}%</td></tr>`).join('');
  document.getElementById('regionTable').innerHTML =
    '<tr><th>Region</th><th>MRR</th><th>Invoices</th></tr>' +
    d.by_region.map((r) => `<tr><td>${r.region}</td><td>$${r.mrr.toLocaleString()}</td><td>${r.count}</td></tr>`).join('');
});
