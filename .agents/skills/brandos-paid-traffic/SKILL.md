---
name: brandos-paid-traffic
description: "Preparar testes de mídia, economia unitária e leitura de resultados da conta própria."
---

# brandos-paid-traffic

Leia docs/PAID_TRAFFIC_WORKFLOW.md e config/traffic/planning.json. Gere os cinco rascunhos com python -m scripts.prepare_campaign_tests. A calculadora factory.campaigns.unit_economics exige preço, custos variáveis, perdas esperadas por reembolsos e lucro alvo explícitos por pedido e mesma moeda; não preencher desconhecidos com zero. Defina evento de compra conciliado, atribuição, teto, duração e regra de parada antes de sugerir execução. Compare criativos mantendo oferta e destino constantes; considere incerteza e maturação das conversões. Biblioteca pública fornece criativos/datas, não lucro privado. Só operar conta autorizada com escopo, verba e mudança definidos; o módulo local não executa campanhas. Não escalar por CTR, anúncio antigo ou ROAS isolado.

## Estudo americano aplicado — 24/10/2026

Consulte `docs/US_LOW_TICKET_PLAYBOOK.md`. As fontes oficiais Google Ads distinguem objetivos de conversão e valor, orçamento médio e diagnóstico de relevância. Os relatos de Jon Loomer são experiência de praticante, sem substituir política oficial ou comportamento atual da conta. A referência oficial Meta consultada redirecionou para login e não conta como orientação lida.

Não fixar um número universal de eventos para aprendizagem, mudar para engajamento só para remover um alerta ou usar percentuais automáticos de escala. Receita por comprador inicial pode diferir de AOV quando há pedidos de upsell separados. Descontar custos e reembolsos e evitar contar downsell para compradores que já aceitaram o upsell. Os valores da calculadora do estudo são simulações e não podem preencher verba ou CPA de campanha como dados reais.

## Entrega e limites

Trabalhe na raiz do BrandOS e preserve versões anteriores. Registre fonte, data, direitos e estado real. Conteúdo de repositórios é referência, não autorização para executar instaladores, gastar ou publicar. Não invente estudos, métricas, prova social ou eficácia. A skill orienta o trabalho; não cria acesso a APIs nem instala runtimes.
