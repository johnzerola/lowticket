# Acesso individual aos produtos

Decisão: **autenticação sem senha por e-mail**, com direito de acesso separado da identidade. O comprador não precisa criar uma senha nem preencher um segundo cadastro. Um registro interno de usuário continua necessário para sincronizar dados, recuperar acesso e identificar quem pode usar cada produto.

## Fluxo de produção proposto

1. A página pública em Astro mostra oferta, amostra, preço total e condições reais.
2. O checkout contratado confirma pagamento. O redirecionamento “obrigado”, um parâmetro `paid=true` ou o ID digitado pelo navegador nunca concede acesso.
3. Um endpoint backend recebe webhook e verifica a autenticação exigida pelo provedor escolhido, produto, moeda, valor e identificação da compra. **Ainda não existe adaptador de webhook implementado.** Não assumir que todo provedor usa a mesma assinatura HMAC ou o mesmo corpo.
4. Registrar evento de forma idempotente e consultar estado autoritativo da compra quando houver conflito, reordenação ou dúvida. Reembolso/chargeback revogam o direito; um evento antigo de pagamento não pode restaurá-lo por acidente. Isolar direitos por produto e considerar a compra válida remanescente quando houver múltiplas compras.
5. O backend cria/associa a identidade gerenciada do comprador e concede entitlement. O serviço de autenticação envia link para o e-mail da compra, com validade curta. Usar provedor de e-mail transacional configurado; os custos/limites ainda não foram cotados.
6. A pessoa abre o e-mail e inicia sessão. Um link pode ser interceptado por scanners; usar o fluxo recomendado pelo provedor e confirmação de ação quando necessário. Rotas de retorno precisam de allowlist e proteção contra redirecionamento aberto.
7. Toda leitura/gravação verifica identidade e entitlement ativo. No Supabase, aplicar RLS; arquivos pagos ficam em bucket privado com URLs temporárias, não na pasta pública do Astro.
8. Acesso revogado deve interromper novas consultas, inclusive de sessões existentes. Uma cópia já baixada não pode ser “desbaixada”; não prometer DRM perfeito.

Não criar um site ou banco separado por comprador. Um aplicativo compartilha código e separa os registros por `buyer_id` + `product_id`. Cada marca pode ter domínio/identidade próprios; o backend pode ser comum com segregação de marca e produto.

## Opções comparadas

| Modelo | Facilidade | Controle de acesso | Decisão |
|---|---|---|---|
| URL pública permanente | Muito fácil | Quem recebe a URL pode usar; recuperação e revogação limitadas | Só amostra gratuita, não área privada |
| Link secreto permanente | Fácil | Funciona como credencial compartilhável; pode vazar em logs/analytics | Não adotar como solução principal |
| Link de e-mail de uso único + sessão | Fácil, sem senha | Identidade verificável, revogação e sincronização | Recomendado |
| Login com senha | Cadastro e recuperação | Adequado com provedor confiável | Opcional futuro |
| PIN/código por e-mail | Pequeno passo adicional | Alternativa ao link para abrir em outro dispositivo | Avaliar com usuários |

## Prova local entregue

`factory/app.py` é um servidor **somente de loopback**, separado do Lab existente. SQLite, geração de tokens por `secrets`, hashes SHA-256 no banco, resgate de uso único em transação, link de 15 minutos e sessão de sete dias em cookie HttpOnly/SameSite=Strict. Nenhuma identificação de outro comprador vinda do frontend é usada para escolher os registros.

O link coloca o token no fragmento da URL; o navegador remove esse fragmento antes do resgate, feito por POST. Isso reduz exposição no request/referrer, mas o link ainda é uma credencial sensível. Não copiá-lo para relatórios, analytics, histórico de tarefas ou git. Não há envio de e-mail, compra ou alegação de segurança de produção. Cookies não têm Secure porque esta demonstração usa HTTP local; produção exige HTTPS e configurações do provedor gerenciado.

```bash
python -m factory.app serve --port 8001
python -m factory.app grant --buyer teste@example.test --port 8001
python -m factory.app revoke --buyer teste@example.test
python -m unittest tests.test_factory -v
```

A emissão manual concede **acesso de teste**, não confirma venda. Os testes cobrem uso único, validade, hash, isolamento, origem, persistência e revogação. O navegador confirmou persistência e separação entre dois usuários sintéticos. Só Rotina21 tem planner funcional nesta fase.

## Caminho para produção

Reutilizar Supabase Auth e SDK oficial (snapshots baixados), PostgreSQL/RLS e storage privado. Não publicar a autenticação artesanal do protótipo. `config/supabase/buyer-access.example.sql` é uma proposta **não executada**; faltam testes em PostgreSQL/Supabase, eventos de compra, reconciliação, políticas de storage, limitação de tentativas, email, backups, exportação/exclusão de dados, monitoramento e recuperação de conta. Não há serviço externo provisionado ou chave configurada.

Referências oficiais acessadas: [passwordless](https://supabase.com/docs/guides/auth/auth-email-passwordless), [RLS](https://supabase.com/docs/guides/database/postgres/row-level-security), [storage](https://supabase.com/docs/guides/storage/security/access-control). Status em `market_research/2026-10-21/factory_stack/access_documentation.json`.
