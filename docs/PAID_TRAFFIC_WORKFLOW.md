# Laboratório de tráfego pago

O ambiente pesquisa anúncios públicos e prepara testes. Não está conectado ao Gerenciador de Anúncios da conta do usuário. Nenhuma campanha foi publicada, orçamento alterado ou gasto realizado.

`python -m scripts.prepare_campaign_tests` gera cinco arquivos JSON em `.data/campaign-drafts/`: Crochê do Zero, Rainha da Casa, Receitas Fáceis, Rotina Blindada e 21 Dias com Deus. Cada um tem duas hipóteses de criativo, destino compatível com o storefront, objetivo, métricas e pendências. Não são anúncios aprovados nem produtos prontos para cobrança.

O módulo `factory/campaigns.py` calcula economia unitária com valores explícitos na mesma moeda por pedido pago. Margem antes de mídia = preço − custos variáveis − perdas esperadas com reembolsos. CPA de equilíbrio = essa margem, quando positiva. CPA alvo = margem − lucro desejado. ROAS bruto de equilíbrio = preço / margem positiva. Incluir taxas, impostos e entrega nos custos; incluir reversões/perdas coerentes nos reembolsos, sem dupla contagem. Valores desconhecidos permanecem desconhecidos. O exemplo matemático dos testes não é previsão comercial.

O arquivo `config/traffic/planning.json` contém dados ainda ausentes: conta autorizada, entrega, checkout, tracking, orçamento, janela, duração e condição de parada. O compilador declara `DRAFT_ONLY` mesmo com os campos preenchidos; ele não possui transporte de API. `planning_inputs_complete` significa apenas que os campos básicos existem, não validação de datas, permissões, políticas ou prontidão de lançamento.

Para testar: terminar e revisar a entrega; validar acesso e checkout; reconciliar o evento de compra com pagamento; definir moeda, janela, teto total/diário, duração, variável e critério de análise. Testar os dois ângulos mantendo oferta, preço e página constantes. Registrar variações reais de entrega e incerteza; não declarar vencedor cedo por CTR. Acompanhar compras maduras, reembolsos e contribuição após mídia. Escala depende de repetição do resultado, margem, capacidade de suporte e verba definida; não existe percentual universal para aumentar orçamento.

## Ferramentas e acessos

| Necessidade | Componente | Estado |
|---|---|---|
| Pesquisa pública de concorrentes | Playwright MCP + scripts Meta existentes | Navegação e pesquisas verificadas em rodada anterior |
| Métricas da nossa conta | SDK oficial `facebook-python-business-sdk` / Synero | Fontes já baixadas; sem conta/token conectado |
| MCP de conta Meta | Pipeboard / alternativas no inventário | Avaliação, sem runtime ativo ou escrita; licença deve ser conferida |
| Segurança de operações | MetaDS Handbrake como referência | Não conectado; não substituir escopo/teto por hooks de outro cliente |
| Estudos e criação de variações | Skills próprias + referências marketing MIT | Locais; não dão acesso à conta nem garantem desempenho |

Preferir leitura de conta própria com menor permissão necessária e secrets fora de Git/logs. Ferramenta que oferece criação de anúncios não recebe autorização automática para gastar. Antes de uma operação futura, preparar mudança e teto concretos dentro da autorização do usuário. Não usar token de conta própria para presumir acesso ao resultado privado de concorrentes.
