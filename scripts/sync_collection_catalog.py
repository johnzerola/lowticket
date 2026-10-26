"""Update local proposal pages to match the actual delivered collection, without enabling sales."""
import json
import shutil
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
ITEMS={
 'rotina21':['Guia desenvolvido com 21 dias de prática','Planner digital com registros e progresso neste navegador','PDF, EPUB, Word e caderno PDF preenchível'],
 'rainha-da-casa':['Guia de organização e divisão de tarefas','Planejador digital com dias, responsáveis e conclusão','PDF, EPUB, Word e caderno PDF preenchível'],
 '21-dias-com-deus':['21 reflexões originais com propostas de oração','Diário digital e referências para leitura bíblica','PDF, EPUB, Word e caderno PDF preenchível'],
 'croche-do-zero':['Guia de materiais, correntinhas e ponto baixo','Projeto escrito de um cesto, com execução prática pendente','Contador manual de pontos e voltas e caderno preenchível'],
 'receitas-faceis':['20 formulações culinárias completas para testar','Cardápio digital e lista de compras com escala','PDF, EPUB, Word e caderno de testes culinários']
}


def main():
    p=ROOT/'products/catalog.json';catalog=json.loads(p.read_text())
    assets=ROOT/'sites/storefront/public/covers';assets.mkdir(parents=True,exist_ok=True)
    for item in catalog:
        slug=item['slug'];book=json.loads((ROOT/'products'/slug/'book.json').read_text())
        item['items']=ITEMS[slug];item['status']='Edição 1.0 produzida em arquivos e complemento local. '+book['validation']
        item['cover']='/covers/'+slug+'.png';item['theme']=book['theme'];item['edition']='1.0';item['checkout_available']=False
        item['sample']=book['chapters'][1]['body'].split('\n\n')[0]
        shutil.copy2(ROOT/'.data/artifacts/collection-v1'/slug/'cover.png',assets/(slug+'.png'))
    p.write_text(json.dumps(catalog,ensure_ascii=False,indent=2)+'\n')
    print('Five local proposals updated; no checkout enabled.')


if __name__=='__main__':main()
