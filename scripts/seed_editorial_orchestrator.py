"""Cria projetos/tarefas locais no Paperclip sem cadastrar ou acordar agentes."""
import json,urllib.request
from pathlib import Path
BASE='http://127.0.0.1:3100/api'
def request(path,data=None):
 req=urllib.request.Request(BASE+path,data=json.dumps(data).encode() if data is not None else None,headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(req,timeout=20) as r:return json.load(r)
def main():
 health=request('/health');assert health['status']=='ok' and health['deploymentMode']=='local_trusted'
 companies=request('/companies');company=next((x for x in companies if x['name']=='BrandOS — Editorial'),None)
 if not company:company=request('/companies',{'name':'BrandOS — Editorial','description':'Laboratório local de produtos. Pesquisa, conteúdo, direção visual e revisão. Sem agentes ou modelos conectados.','budgetMonthlyCents':0})
 cid=company['id'];projects=request(f'/companies/{cid}/projects');issues=request(f'/companies/{cid}/issues');created=0
 catalog=json.loads(Path('products/catalog.json').read_text());ids=[]
 for p in catalog:
  project=next((x for x in projects if x['name']==p['name']),None)
  if not project:
   project=request(f'/companies/{cid}/projects',{'name':p['name'],'description':p['description'],'status':'backlog','idempotencyKey':'brandos-product-'+p['slug']});projects.append(project)
  for title,description in [('Concluir conteúdo do produto',p['review']),('Diagramar e revisar a entrega','Aplicar design/DESIGN.md e testar PDF, mobile e amostra. Sem prometer acabamento pronto antes da inspeção.'),('Preparar acesso e condições de venda','Checkout, email e condições reais ainda não conectados. Não publicar ou cobrar por esta tarefa.')]:
   full=p['name']+' · '+title
   issue=next((x for x in issues if x['title']==full),None)
   if not issue:
    issue=request(f'/companies/{cid}/issues',{'title':full,'description':description+'\n\nProduto: '+p['slug']+'\nEstado: planejado. Não representa trabalho já executado por agente.','projectId':project['id'],'status':'backlog','priority':'medium'});issues.append(issue);created+=1
   ids.append(issue['id'])
 agents=request(f'/companies/{cid}/agents');assert not agents
 result={'company_id':cid,'project_count':len(catalog),'pipeline_task_count':len(ids),'new_tasks_created':created,'agents_connected':0,'model_calls_triggered':0,'base_url':'http://127.0.0.1:3100','task_states':'backlog'}
 Path('market_research/2026-10-21/design_orchestration/paperclip_seed.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
if __name__=='__main__':main()
