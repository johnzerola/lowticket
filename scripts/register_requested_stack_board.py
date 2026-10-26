"""Register completed setup evidence and remaining work in local Paperclip only."""
import json
from pathlib import Path
from scripts.seed_editorial_orchestrator import request

ROOT=Path(__file__).resolve().parents[1]

def main():
    health=request('/health')
    if health.get('deploymentMode')!='local_trusted':raise SystemExit('Esta integração é somente para o Paperclip local trusted.')
    company=next(x for x in request('/companies') if x['name']=='BrandOS — Editorial');cid=company['id']
    agents=request(f'/companies/{cid}/agents')
    if agents:raise SystemExit('Há agentes conectados. O registro automático de tarefas exige revisar os gatilhos antes de criar trabalho.')
    projects=request(f'/companies/{cid}/projects');issues=request(f'/companies/{cid}/issues');created_projects=0;created_issues=0
    def project(name,description):
        nonlocal created_projects
        found=next((x for x in projects if x['name']==name),None)
        if not found:
            found=request(f'/companies/{cid}/projects',{'name':name,'description':description,'status':'backlog'});projects.append(found);created_projects+=1
        return found
    def issue(p,title,description,status='backlog'):
        nonlocal created_issues
        if any(x['title']==title for x in issues):return
        found=request(f'/companies/{cid}/issues',{'projectId':p['id'],'title':title,'description':description,'status':status,'priority':'medium'});issues.append(found);created_issues+=1
    p=project('Stack local — BrandOS','21 fontes por commit, sete adaptadores e runtimes locais. Perfis Docker preparados, sem implantação completa. Sem contas externas ou modelos conectados.')
    for title,description,state in [
        ('Stack · Fontes e licenças registradas','21 arquivos de fonte com commits e hashes conferidos. Brandy permanece referência isolada. Evidência: tooling/requested-stack-sources.lock.json.','done'),
        ('Stack · Sete adaptadores ligados ao pipeline','Adaptadores e referências em .agents/skills; proveniência em tooling/requested-stack-skills.lock.json. Sem publicação automática.','done'),
        ('Stack · Runtimes locais verificados','abook offline, Swipefile demo, Astro, painel e n8n. Workflow manual leu contexto real sem chamada paga. Evidências: .data/stack/n8n-workflow-smoke.json e .data/qa/requested-stack/browser-report.json.','done'),
        ('Stack · Implantar serviços de servidor','Postiz, Mautic, GrowthBook e PostHog exigem host adequado e teste de instalação. Downloads Docker excederam o disco de 32 GiB. Configurações preparadas; não tratar como runtimes funcionando. Veja docs/REQUESTED_STACK_SETUP.md.','blocked'),
        ('Stack · Configurar conexões comerciais','Meta/Instagram, checkout Cakto/Kiwify, SMTP e destino de analytics sem conexão. Não publicar, enviar mensagens ou gastar para fechar esta tarefa sem a autorização e os dados aplicáveis.','backlog'),
    ]:issue(p,title,description,state)
    for slug in ['primeiros-dias','cada-crianca']:
        b=json.loads((ROOT/'products/collection-v2'/slug/'book.json').read_text());p=project(b['title'],b['validation'])
        issue(p,b['title']+' · Arquivos educativos gerados','PDF/EPUB/DOCX, capa, caderno e complemento local produzidos; verificações técnicas registradas na coleção 2.0. Não é revisão clínica ou validação comercial.','done')
        issue(p,b['title']+' · Revisão especializada',b['validation']+' Revisão real por profissional habilitado e participação de leitores continuam pendentes.')
    selected=[{'id':x['id'],'title':x['title'],'status':x['status']} for x in issues if x['title'].startswith('Stack ·') or x['title'].startswith(('Primeiros Dias ·','Cada Criança, Um Caminho ·'))]
    report={'company_id':cid,'new_projects':created_projects,'new_issues':created_issues,'projects_total':len(projects),'registered_requested_issues':selected,'agents_connected':0,'paid_model_calls':0,'publication_triggered':False}
    (ROOT/'.data/stack/paperclip-registration.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps(report,ensure_ascii=False))

if __name__=='__main__':main()
