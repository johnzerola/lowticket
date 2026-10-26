"""Calcula contraste WCAG de tokens opacos sRGB; não certifica a arte inteira."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def luminance(hex_color):
 values=[int(hex_color[i:i+2],16)/255 for i in (1,3,5)]
 linear=[v/12.92 if v<=0.04045 else ((v+0.055)/1.055)**2.4 for v in values]
 return sum(v*w for v,w in zip(linear,[.2126,.7152,.0722]))
def contrast(a,b):
 first,second=sorted([luminance(a),luminance(b)])
 return (second+.05)/(first+.05)
def main():
 data=json.loads((ROOT/'design/color-tokens.proposed.json').read_text());results=[]
 for pair in data['pairs']:
  ratio=contrast(data['palette'][pair['foreground']],data['palette'][pair['background']]);results.append(dict(pair,ratio=ratio,passes=ratio>=pair['minimum']))
 report={'method':'WCAG sRGB relative luminance','scope':'Opaque token pairs, not full rendered artwork','results':results,'restricted_pair_ratio':contrast(data['palette']['copper'],data['palette']['ivory'])}
 (ROOT/'market_research/2026-10-21/typography_color/contrast_results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2))
 if not all(r['passes'] for r in results):raise SystemExit(1)
if __name__=='__main__':main()
