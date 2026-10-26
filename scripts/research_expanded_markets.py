"""Consultas públicas da rodada ampliada. Execute da raiz; não é monitor contínuo."""
import asyncio,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import scripts.research_meta_markets as r
r.FOLDER=Path('market_research/2026-10-21/expanded_study')
queries={
'BR':('pt-BR',['planejamento de refeições','organização financeira familiar','limpeza da casa planner','inglês para viagem','horta em apartamento','organização casa pequena','organização digital','checklist viagem','crochê iniciantes','receitas air fryer','pilates em casa','fotografia celular','currículo entrevista','estudo concurso','adestramento filhote']),
'US':('en-US',['meal planning printable','family budget planner','cleaning schedule printable','travel language guide','balcony gardening','small space organizing','digital declutter','travel packing checklist','beginner crochet','air fryer recipes ebook','home pilates beginners','smartphone photography course','resume interview guide','study planner','puppy training guide']),
'MX':('es-MX',['planificador comidas','presupuesto familiar','planificador limpieza','inglés para viajar','huerto en casa','organizar espacios pequeños','organización digital','lista equipaje viaje','crochet principiantes','recetas freidora aire','pilates en casa','fotografía celular','currículum entrevista','planificador estudio','adiestramiento cachorro']),
'ES':('es-ES',['planificador comidas','presupuesto familiar','planificador limpieza','inglés para viajar','huerto urbano','organizar espacios pequeños','organización digital','lista equipaje viaje','crochet principiantes','recetas freidora aire','pilates en casa','fotografía móvil','currículum entrevista','planificador estudio','adiestramiento cachorro']),
'PL':('pl-PL',['planer posiłków','szydełkowanie dla początkujących','szkolenie szczeniaka']),
'DE':('de-DE',['Wochenplan Essen','Häkeln Anfänger','Welpentraining']),
'AT':('de-AT',['Wochenplan Essen','Häkeln Anfänger','Welpentraining'])}
import json
if __name__ == '__main__':
    r.FOLDER.mkdir(parents=True,exist_ok=True)
    (r.FOLDER/'query_plan.json').write_text(json.dumps(queries,ensure_ascii=False,indent=2))
    asyncio.run(r.main(queries,'queries.json','expanded-'))
