const $ = s => document.querySelector(s);
function node(tag, text, cls) { const el = document.createElement(tag); if (text !== undefined) el.textContent = text; if (cls) el.className = cls; return el; }
let state;
async function refresh() {
  const response = await fetch('/api/state');
  if (!response.ok) throw new Error('Não foi possível carregar os dados.');
  state = await response.json();
  $('#count-opportunities').textContent = state.opportunities.length;
  $('#count-evidence').textContent = state.evidence.length;
  $('#count-observed').textContent = new Set(state.evidence.filter(e => e.kind === 'observado').map(e => e.url)).size;
  const cards = $('#opportunities'); cards.replaceChildren();
  if (!state.opportunities.length) cards.append(node('p', 'Seu laboratório está pronto. Cadastre a primeira hipótese e comece pela coleta de fontes.', 'empty'));
  for (const item of state.opportunities) {
    const card = node('article', undefined, 'card');
    card.append(node('span', `${item.country} · ${item.language}`, 'badge'), node('h3', item.title), node('p', item.problem), node('div', item.score === null ? 'Sem avaliação' : `${item.score} / 100`, 'score'), node('p', `${item.observed_sources} fonte(s) observada(s) · ${item.confidence}`, 'muted'));
    if (item.rationale) card.append(node('p', item.rationale));
    cards.append(card);
  }
  for (const select of document.querySelectorAll('select[name="opportunity_id"]')) {
    const previous = select.value;
    select.replaceChildren(new Option('Selecione uma hipótese', ''));
    state.opportunities.forEach(o => select.add(new Option(o.title, o.id)));
    select.value = previous;
  }
  const list = $('#evidence'); list.replaceChildren();
  if (!state.evidence.length) list.append(node('p', 'Nenhuma evidência cadastrada. Nenhum preço ou resultado de mercado foi presumido.', 'empty'));
  state.evidence.forEach(e => {
    const item = node('article', undefined, 'evidence-item');
    const opportunity = state.opportunities.find(o => o.id === e.opportunity_id);
    item.append(node('span', e.kind, 'badge'), node('h3', opportunity?.title || 'Oportunidade'), node('p', e.note));
    const link = node('a', e.url); link.href = e.url; link.target = '_blank'; link.rel = 'noopener noreferrer';
    item.append(link, node('br'), node('small', `Registrado em ${new Date(e.created_at).toLocaleString('pt-BR')} · verificação manual`));
    list.append(item);
  });
}
for (const [id, resource] of [['opportunity-form', 'opportunities'], ['evidence-form', 'evidence'], ['assessment-form', 'assessments']]) {
  $(`#${id}`).addEventListener('submit', async event => {
    event.preventDefault(); const form = event.currentTarget; const button = form.querySelector('button'); button.disabled = true;
    const data = Object.fromEntries(new FormData(form));
    if (data.opportunity_id) data.opportunity_id = Number(data.opportunity_id);
    if (resource === 'assessments') { data.scores = {}; Object.keys(state.weights).forEach(k => { data.scores[k] = Number(data[k]); delete data[k]; }); }
    try {
      const response = await fetch(`/api/${resource}`, { method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(data) });
      if (!response.ok) throw new Error((await response.json()).error);
      form.reset(); await refresh(); $('#status').textContent = 'Registro salvo no banco local.';
    } catch (error) { $('#status').textContent = error.message; }
    finally { button.disabled = false; }
  });
}
refresh().catch(error => { $('#status').textContent = error.message; });
