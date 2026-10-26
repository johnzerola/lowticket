#set document(title: "Rotina Blindada — amostra editorial", author: "BrandOS")
#set text(font: "DejaVu Sans", size: 10.5pt, lang: "pt", fill: rgb("163D36"))
#set page(paper: "a5", margin: (x: 16mm, y: 18mm), footer: context [
  #text(size: 7pt)[AMOSTRA EDITORIAL] #h(1fr) #text(size: 7pt)[#counter(page).display()]
])
#set par(justify: false, leading: 0.65em)
#set heading(numbering: none)
#show heading.where(level: 1): it => {
  pagebreak(weak: true)
  block(below: 8mm)[#text(font: "Fraunces 72pt", size: 24pt, weight: "regular", it.body)]
}
#page(width: 148mm, height: 222mm, margin: 0mm, footer: none)[
  #image("cover.png", width: 100%, height: 100%)
]
{{BODY}}
