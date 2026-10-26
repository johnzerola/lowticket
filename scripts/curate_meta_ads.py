"""Seleção revisada de evidências; relevância é interpretação, não desempenho."""
import json
from pathlib import Path
FOLDER=Path('market_research/2026-10-21/browser_ads_audit')
SELECTION=[
 ('1628952544326973','pets','pt-BR','Curso/treinamento especializado, não kit de organização','Anúncio voltado à chegada e educação de filhotes de Border Collie; oferece treinamento e promoção. Grupo de criativos informado pela biblioteca.'),
 ('1373486638228744','pets','en','Lead magnet gratuito','Anuncia e-book gratuito para novos tutores, com tópicos de cuidados e treinamento; não é evidência de venda de e-book pago.'),
 ('2893390087662502','pets','en','Serviço de treinamento','Programa de treinamento presencial com e-book como bônus. Oferta de serviço, não produto digital low ticket isolado.'),
 ('2114090716187744','pets','en','Escola online/serviço','Anuncia ajuda em treinamento de filhotes e escola online; formato e preço final não foram auditados nesta rodada.'),
 ('1114472224635890','pets','es','Serviço/curso personalizado','Criativo em espanhol propõe formação de vínculo com filhotes e diagnóstico agendado; usa WhatsApp, sem preço final verificado.'),
 ('3164662433707525','pets','es','Aplicativo','Anuncia aplicativo de treinamento canino; é alternativa digital adjacente, não valida a compra de um PDF.'),
 ('2117420505769469','familia','en','Aplicativo de agenda','Anuncia agenda digital com personalização visual e integração à rotina de calendário; oferta de app, não planner PDF confirmado.'),
 ('1729605724962641','familia','es','Planner anunciado','Criativo em espanhol anuncia planner de limpeza doméstica. Formato de entrega, preço e qualidade não foram verificados.'),
 ('1489273678708727','casais','en','Aplicativo de relacionamento','Anuncia um espaço digital de conexão cotidiana para casais. Adjacente a diários/perguntas, sem conversões conhecidas.'),
 ('837009402541873','casais','es','Jogo comercial; indícios de produto físico','Anuncia perguntas e desafios para casais e disponibilidade em varejistas. A afirmação de liderança em vendas é do anunciante, sem verificação independente.'),
 ('1970905833593529','casais','pt-BR','Jogo físico anunciado','Criativo descreve tabuleiro, lousa, fichas e perguntas. Não é comparável direto a PDF de perguntas; promoção não comprova conversão.'),
 ('2093043224667874','rotina','es','Material imprimível anunciado','Anuncia painéis de rotinas visuais com materiais prontos para imprimir. Alegações sobre comportamento/desenvolvimento não foram validadas.'),
 ('1083156244464292','rotina','es','Pack educativo imprimível anunciado','Oferta de atividades adaptadas para professores, com recursos visuais e listas para impressão. Conteúdo e alegações pedagógicas não foram auditados.'),
 ('4255123188073706','rotina','en','Tablet/aparelho, não low ticket','Anuncia dispositivo dedicado a rotinas por etapas. Serve como referência adjacente de problema, não comparação direta de formato/preço.'),
 ('3199797616896961','devocional','es','Devocional/percurso anunciado','Criativo em espanhol propõe percurso religioso para casais via WhatsApp. Promessas de melhora conjugal e entrega não foram verificadas.'),
 ('1093221876653249','devocional','pt-BR','Conteúdo devocional; produto pago não confirmado','Anuncia reflexão de série devocional para casais. Não concluir que se trata de e-book pago ou campanha rentável.'),
 ('4701890056706437','devocional','pt-BR','Livro/devocional; formato não confirmado','Anuncia devocionais e preço promocional no próprio criativo. Preço anunciado e alegações editoriais não equivalem a checkout ou vendas verificados.'),
 ('1394905582280235','casais','es','Jogo adjacente; domínio compartilhado','Criativo em espanhol remete ao mesmo domínio Intimoos e destaca entrega. Não contar como negócio independente sem verificar a relação entre páginas.')]

def main():
 source=json.loads((FOLDER/'ad_observations.json').read_text())
 by_id={a['ad_id']:a for a in source['observations']}
 selected=[]
 for ad_id,key,language,kind,summary in SELECTION:
  if ad_id not in by_id:raise RuntimeError('ID selecionado não está nas observações: '+ad_id)
  selected.append(dict(by_id[ad_id],opportunity_key=key,language_reviewed_from_creative=language,offer_type_review=kind,original_summary=summary,review_status='Curadoria de relevância baseada no trecho público, não revisão do produto ou de resultados'))
 (FOLDER/'reviewed_ads.json').write_text(json.dumps(selected,ensure_ascii=False,indent=2),encoding='utf-8')
 print(len(selected),'cards selecionados; nenhuma métrica financeira inferida.')
if __name__=='__main__':main()
