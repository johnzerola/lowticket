/* Local-only interactive companions. No analytics, purchases, remote APIs or account claims. */
(() => {
  'use strict';
  const book=JSON.parse(document.getElementById('book-data').textContent);
  const $=id=>document.getElementById(id);
  const key='brandos:collection-v'+(book.edition||'1.0').split('.')[0]+':'+book.slug;
  const days=['Segunda','Terça','Quarta','Quinta','Sexta','Sábado','Domingo'];
  const expected=[6,12,18,24,30,36,36,36,36,36,36,36,36];
  let selected=0,storageAvailable=true,initialMessage='';
  const str=(v,max=8000)=>typeof v==='string'?v.slice(0,max):'';
  const number=(v,min,max,fallback)=>typeof v==='number'&&Number.isFinite(v)?Math.min(max,Math.max(min,Math.trunc(v))):fallback;
  const fresh=()=>({responses:{},profile:{goal:'',minutes:'10',material:'',notes:''},support:{},home:{},craft:{row:1,points:0,log:{}},week:Array.from({length:7},()=>[null,null]),multiplier:1,shoppingChecks:{}});
  function sanitize(payload){
    if(!payload||payload.schema!==1||payload.product!==book.slug||!payload.data||typeof payload.data!=='object')throw new Error('A cópia não pertence a este produto ou está em formato incompatível.');
    const raw=payload.data,result=fresh();
    for(let i=0;i<book.chapters.length;i++){
      const r=raw.responses?.[i];if(!r||typeof r!=='object')continue;
      result.responses[i]={done:r.done===true,fields:{}};
      book.chapters[i].fields.forEach((_,j)=>result.responses[i].fields[j]=str(r.fields?.[j]));
    }
    for(const name of ['goal','minutes','material','notes'])result.profile[name]=str(raw.profile?.[name],name==='minutes'?4:2000);
    (book.planner_fields||[]).forEach((_,i)=>result.support[i]=str(raw.support?.[i],2000));
    for(const task of book.house_tasks||[]){const r=raw.home?.[task.id]||{};result.home[task.id]={owner:str(r.owner,200),day:str(r.day,200),done:r.done===true};}
    result.craft.row=number(raw.craft?.row,1,13,1);result.craft.points=number(raw.craft?.points,0,10000,0);
    for(let i=1;i<=13;i++)if(typeof raw.craft?.log?.[i]==='number')result.craft.log[i]=number(raw.craft.log[i],0,10000,0);
    for(let i=0;i<7;i++)for(let j=0;j<2;j++){const v=raw.week?.[i]?.[j];result.week[i][j]=typeof v==='number'&&Number.isInteger(v)&&v>=0&&v<(book.recipes?.length||0)?v:null;}
    result.multiplier=number(raw.multiplier,1,3,1);
    for(const recipe of book.recipes||[])for(const item of recipe.ingredients){const id=item.name+'|'+item.unit;result.shoppingChecks[id]=raw.shoppingChecks?.[id]===true;}
    return result;
  }
  let state=fresh();
  try{const saved=localStorage.getItem(key);if(saved)state=sanitize(JSON.parse(saved));}
  catch(e){if(e.name==='SecurityError'){storageAvailable=false;initialMessage='O navegador restringiu o armazenamento. Exporte seus registros antes de fechar a página.';}else initialMessage='Não foi possível carregar uma cópia anterior. Nenhum arquivo foi enviado.';}
  const payload=()=>({schema:1,product:book.slug,savedAt:new Date().toISOString(),data:state});
  function save(){
    try{localStorage.setItem(key,JSON.stringify(payload()));storageAvailable=true;$('saved').textContent='Registro salvo neste navegador.';}
    catch(_){storageAvailable=false;$('saved').textContent='Não foi possível salvar no navegador. Exporte seus registros para não perdê-los.';}
  }
  function el(tag,attrs={},text){const n=document.createElement(tag);for(const [k,v]of Object.entries(attrs)){if(k==='class')n.className=v;else n.setAttribute(k,v);}if(text!==undefined)n.textContent=text;return n;}
  function addField(parent,label,value,onChange,kind='textarea'){
    const wrap=el('label',{class:'field'},label),input=el(kind==='textarea'?'textarea':'input');
    if(kind!=='textarea')input.type=kind;input.value=value;input.maxLength=8000;
    input.addEventListener('input',()=>{onChange(input.value);save();});wrap.append(input);parent.append(wrap);return input;
  }
  function response(i){return state.responses[i]||(state.responses[i]={fields:{},done:false});}
  const counted=book.chapters.map((ch,i)=>({ch,i})).filter(x=>book.kind==='daily'?x.ch.day:true);
  function progress(){
    const done=counted.filter(x=>state.responses[x.i]?.done).length;
    $('progressText').textContent=`${done} de ${counted.length} ${book.kind==='daily'?'dias registrados como concluídos':'etapas concluídas'}`;
    $('progress').value=counted.length?Math.round(done/counted.length*100):0;
    [...$('chapters').children].forEach((button,i)=>{button.classList.toggle('completed',!!state.responses[i]?.done);button.setAttribute('aria-current',String(i===selected));});
  }
  function renderChapter(focus=false){
    const ch=book.chapters[selected],r=response(selected);
    $('chapterMeta').textContent=ch.day?`DIA ${ch.day} DE 21`:`LEITURA ${selected+1} DE ${book.chapters.length}`;
    $('chapterTitle').textContent=ch.title;
    // HTML is produced from the project's own manuscripts at build time, never from imported records.
    $('chapterBody').innerHTML=ch.html;
    $('fields').replaceChildren();
    ch.fields.forEach((q,j)=>{const input=addField($('fields'),q,r.fields[j]||'',v=>r.fields[j]=v);input.dataset.question=String(j);});
    $('responses').querySelector('h3').hidden=!ch.fields.length;
    $('done').checked=r.done;$('saved').textContent=storageAvailable?'Registros ficam somente neste navegador.':'Armazenamento indisponível: exporte antes de sair.';
    $('prev').disabled=selected===0;$('next').disabled=selected===book.chapters.length-1;progress();
    if(focus)$('reader').focus({preventScroll:true});
  }
  function select(i){selected=i;show('read');renderChapter(true);$('reader').scrollIntoView({block:'start'});}
  function navigation(){
    $('chapters').replaceChildren();book.chapters.forEach((ch,i)=>{const button=el('button',{type:'button'},ch.title);button.addEventListener('click',()=>select(i));$('chapters').append(button);});
  }
  function show(mode){const read=mode==='read';$('reader').hidden=!read;$('tools').hidden=read;$('readTab').setAttribute('aria-pressed',String(read));$('toolTab').setAttribute('aria-pressed',String(!read));if(!read)renderTools();}
  function renderDaily(parent){
    $('toolsTitle').textContent=book.slug==='rotina21'?'Meu plano de 21 dias':'Meu percurso de reflexão';
    addField(parent,book.slug==='rotina21'?'Uma mudança que desejo acompanhar':'Uma intenção para esta caminhada',state.profile.goal,v=>state.profile.goal=v,'text');
    const minutes=addField(parent,'Tempo que posso reservar, em minutos',state.profile.minutes,v=>state.profile.minutes=v,'number');minutes.min='1';minutes.max='240';
    parent.append(el('p',{class:'notice'},'Você pode pausar, editar e retomar. A conclusão é marcada por você; não é preciso recuperar dias perdidos.'));
    const grid=el('div',{class:'calendar'});
    for(const {ch,i}of counted){const button=el('button',{type:'button',class:state.responses[i]?.done?'completed':''},`Dia ${ch.day}${state.responses[i]?.done?' ✓':''}`);button.addEventListener('click',()=>select(i));grid.append(button);}
    parent.append(grid);
  }
  function renderHouse(parent){
    $('toolsTitle').textContent='Meu planejador doméstico';
    parent.append(el('p',{},'Escolha dias e responsáveis conforme sua casa. A lista é um ponto de partida; não define frequência sanitária universal.'));
    for(const task of book.house_tasks){
      const r=state.home[task.id]||(state.home[task.id]={owner:'',day:'',done:false});
      const row=el('div',{class:'tool-row'});row.append(el('h3',{},task.label),el('p',{class:'eyebrow'},task.frequency));
      const fields=el('div',{class:'row-fields'});addField(fields,'Responsável ou apoio',r.owner,v=>r.owner=v,'text');addField(fields,'Dia ou próximo momento',r.day,v=>r.day=v,'text');row.append(fields);
      const label=el('label',{class:'check'}),check=el('input',{type:'checkbox'});check.checked=r.done;check.addEventListener('change',()=>{r.done=check.checked;save();});label.append(check,document.createTextNode('Concluída neste planejamento'));row.append(label);parent.append(row);
    }
    addField(parent,'Acordos e ajustes da semana',state.profile.notes,v=>state.profile.notes=v);
  }
  function renderCraft(parent){
    $('toolsTitle').textContent='Meu caderno de crochê';
    parent.append(el('p',{class:'notice'},'Contador manual: ele registra seus cliques e não verifica a peça. O molde ainda depende de execução e revisão prática.'));
    addField(parent,'Fio, agulha e material utilizado',state.profile.material,v=>state.profile.material=v,'text');
    const heading=el('h3',{},`Volta ${state.craft.row} de 13 · esperado: ${expected[state.craft.row-1]} pontos`),counter=el('p',{class:'counter','aria-live':'polite'},String(state.craft.points));parent.append(heading,counter);
    const controls=el('div',{class:'counter-controls'});
    for(const [text,delta]of [['− 1 ponto',-1],['+ 1 ponto',1]]){const b=el('button',{type:'button'},text);b.addEventListener('click',()=>{state.craft.points=Math.max(0,state.craft.points+delta);counter.textContent=String(state.craft.points);save();});controls.append(b);}
    const next=el('button',{type:'button'},'Registrar e avançar volta');next.disabled=state.craft.row>=13;
    next.addEventListener('click',()=>{state.craft.log[state.craft.row]=state.craft.points;state.craft.row=Math.min(13,state.craft.row+1);state.craft.points=0;save();renderTools();});controls.append(next);parent.append(controls);
    const rowLabel=el('label',{class:'field'},'Voltar a uma volta para conferir'),selectRow=el('select');
    for(let i=1;i<=13;i++){const op=el('option',{value:String(i)},`Volta ${i} · ${expected[i-1]} pontos`);op.selected=state.craft.row===i;selectRow.append(op);}selectRow.addEventListener('change',()=>{state.craft.log[state.craft.row]=state.craft.points;state.craft.row=Number(selectRow.value);state.craft.points=state.craft.log[state.craft.row]||0;save();renderTools();});rowLabel.append(selectRow);parent.append(rowLabel);
    addField(parent,'O que observei e onde vou retomar',state.profile.notes,v=>state.profile.notes=v);
  }
  function shoppingEntries(){
    const items=new Map();
    for(const meals of state.week)for(const index of meals){if(index===null)continue;for(const i of book.recipes[index].ingredients){if(i.name==='água')continue;const name=i.name.replace(' ralada',''),id=name+'|'+i.unit;const r=items.get(id)||{id,name,unit:i.unit,quantity:0};r.quantity+=i.quantity*state.multiplier;items.set(id,r);}}
    return [...items.values()].sort((a,b)=>a.name.localeCompare(b.name,'pt-BR'));
  }
  function renderShopping(container){
    container.replaceChildren();const entries=shoppingEntries();
    if(!entries.length){container.append(el('p',{},'Escolha pelo menos uma receita no cardápio para montar a lista.'));return;}
    const ul=el('ul',{class:'shopping'});
    for(const i of entries){const li=el('li'),label=el('label'),check=el('input',{type:'checkbox'});check.checked=!!state.shoppingChecks[i.id];check.addEventListener('change',()=>{state.shoppingChecks[i.id]=check.checked;save();});label.append(check,el('span',{},`${i.quantity.toLocaleString('pt-BR')} ${i.unit} · ${i.name}`));li.append(label);ul.append(li);}
    container.append(ul);
  }
  function renderRecipes(parent){
    $('toolsTitle').textContent='Meu cardápio e lista de compras';
    parent.append(el('p',{class:'notice'},'Cada seleção é um novo preparo. Repetir a mesma receita em dois espaços soma ingredientes duas vezes. Para aproveitar uma sobra, deixe o segundo espaço vazio e registre a intenção nas observações. Tempos e rendimentos aguardam teste em cozinha.'));
    const scaleLabel=el('label',{class:'field'},'Porções estimadas de cada preparo'),scale=el('select');
    for(let i=1;i<=3;i++){const op=el('option',{value:String(i)},`${i*2} porções`);op.selected=state.multiplier===i;scale.append(op);}scaleLabel.append(scale);parent.append(scaleLabel);
    const shop=el('div',{id:'shoppingList'});
    scale.addEventListener('change',()=>{state.multiplier=Number(scale.value);save();renderShopping(shop);});
    for(let day=0;day<7;day++){
      const row=el('div',{class:'week-day'});row.append(el('strong',{},days[day]));
      const fields=el('div',{class:'row-fields'});
      for(let meal=0;meal<2;meal++){
        const label=el('label',{},meal===0?'Primeiro preparo':'Segundo preparo'),select=el('select');
        select.append(el('option',{value:''},'Sem preparo planejado'));
        book.recipes.forEach((r,i)=>{const op=el('option',{value:String(i)},r.title);op.selected=state.week[day][meal]===i;select.append(op);});
        if(state.week[day][meal]===null)select.value='';select.dataset.day=String(day);select.dataset.meal=String(meal);
        select.addEventListener('change',()=>{state.week[day][meal]=select.value===''?null:Number(select.value);save();renderShopping(shop);});label.append(select);fields.append(label);
      }
      row.append(fields);parent.append(row);
    }
    parent.append(el('h3',{},'Lista para conferir antes de comprar'),shop);renderShopping(shop);
    parent.append(el('p',{},'A lista não verifica seu estoque, não transforma pesos cozidos em crus e não arredonda para embalagens. Confira os nomes e unidades; ajustes de quantidade também podem mudar o tempo e a panela necessários.'));
    addField(parent,'Observações, sobras planejadas e testes culinários',state.profile.notes,v=>state.profile.notes=v);
  }
  function renderSupport(parent){
    $('toolsTitle').textContent=book.kind==='care'?'Perguntas e rede de cuidado':'Meu plano de apoio à participação';
    parent.append(el('p',{class:'notice'},'Use este espaço como lembrete para conversas. Ele não avalia saúde, desenvolvimento ou tratamentos. Evite nome completo, documentos, laudos e informações íntimas de crianças. Os registros não são criptografados neste navegador nem na cópia exportada.'));
    if(book.kind==='care'){
      const alert=el('p',{class:'notice'});alert.append(el('strong',{},'Sinais de alerta: '),document.createTextNode('dificuldade importante para respirar, coloração azulada, falta de resposta ou convulsão exigem ajuda imediata. Em emergência no Brasil, SAMU 192. Bebê com menos de três meses e temperatura de 38 °C ou mais precisa de avaliação médica urgente. Consulte o capítulo de sinais de alerta.'));parent.append(alert);
    }
    (book.planner_fields||[]).forEach((label,i)=>{const input=addField(parent,label,state.support[i]||'',v=>state.support[i]=v);input.maxLength=2000;});
    parent.append(el('p',{},'Revise os acordos com a equipe responsável. Concluir uma leitura indica apenas seu percurso no livro; não mede o desenvolvimento de uma criança.'));
  }
  function renderTools(){const parent=$('toolContent');parent.replaceChildren();if(book.kind==='daily')renderDaily(parent);else if(book.kind==='household')renderHouse(parent);else if(book.kind==='crochet')renderCraft(parent);else if(['care','education'].includes(book.kind))renderSupport(parent);else renderRecipes(parent);}
  function download(){const blob=new Blob([JSON.stringify(payload(),null,2)],{type:'application/json'}),url=URL.createObjectURL(blob),a=el('a',{href:url,download:book.slug+'-registros.json'});document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);$('backupStatus').textContent='Cópia preparada para download. Guarde o arquivo em um lugar privado.';}
  $('book-data').remove();
  document.documentElement.style.setProperty('--ink',book.theme.ink);document.documentElement.style.setProperty('--paper',book.theme.paper);document.documentElement.style.setProperty('--accent',book.theme.accent);
  document.documentElement.style.setProperty('--heading',book.theme.heading_font==='Fraunces 72pt'?'BrandFraunces, Georgia, serif':book.theme.heading_font==='DejaVu Sans'?'BrandSans, system-ui, sans-serif':'Georgia, serif');
  $('subtitle').textContent=book.subtitle;$('validation').textContent=book.validation;
  $('responses').addEventListener('submit',e=>e.preventDefault());
  $('done').addEventListener('change',()=>{response(selected).done=$('done').checked;save();progress();});
  $('prev').addEventListener('click',()=>select(Math.max(0,selected-1)));$('next').addEventListener('click',()=>select(Math.min(book.chapters.length-1,selected+1)));
  $('readTab').addEventListener('click',()=>show('read'));$('toolTab').addEventListener('click',()=>show('tool'));
  $('export').addEventListener('click',download);
  $('import').addEventListener('change',async()=>{
    const file=$('import').files[0];if(!file)return;
    try{if(file.size>2*1024*1024)throw new Error('O arquivo é grande demais para uma cópia desta edição.');const nextState=sanitize(JSON.parse(await file.text()));state=nextState;save();navigation();renderChapter();if(!$('tools').hidden)renderTools();$('backupStatus').textContent='Cópia importada para este produto.';}
    catch(e){$('backupStatus').textContent='Não foi possível importar: '+e.message;}
    $('import').value='';
  });
  $('clear').addEventListener('click',()=>{
    if(!confirm('Apagar os registros deste produto neste navegador? Exporte uma cópia antes, se quiser preservar.'))return;
    state=fresh();try{localStorage.removeItem(key);}catch(_){}navigation();renderChapter();if(!$('tools').hidden)renderTools();$('backupStatus').textContent='Registros deste produto apagados deste navegador.';
  });
  navigation();renderChapter();$('backupStatus').textContent=initialMessage;
})();
