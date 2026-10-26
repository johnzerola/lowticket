-- PROPOSTA para revisão e teste em Supabase. Não foi executada nesta sessão.
-- O protótipo local usa outro schema. Este arquivo não conecta pagamentos.
create table public.product_entitlements (
  id uuid primary key default gen_random_uuid(),
  buyer_id uuid not null references auth.users(id) on delete cascade,
  product_id text not null,
  active boolean not null default false,
  unique (buyer_id, product_id)
);
create table public.planner_entries (
  buyer_id uuid not null references auth.users(id) on delete cascade,
  product_id text not null,
  day integer not null check (day between 1 and 21),
  priority text not null check (length(priority) <= 300),
  note text not null default '' check (length(note) <= 3000),
  done boolean not null default false,
  primary key (buyer_id, product_id, day),
  foreign key (buyer_id, product_id) references public.product_entitlements(buyer_id, product_id)
);
alter table public.product_entitlements enable row level security;
alter table public.planner_entries enable row level security;
revoke all on public.product_entitlements, public.planner_entries from anon, authenticated;
grant select on public.product_entitlements to authenticated;
grant select, insert, update, delete on public.planner_entries to authenticated;
grant all on public.product_entitlements, public.planner_entries to service_role;
create policy "buyer sees own entitlement" on public.product_entitlements for select to authenticated
using (buyer_id = (select auth.uid()));
create policy "active buyer owns planner" on public.planner_entries for all to authenticated
using (buyer_id = (select auth.uid()) and exists (
 select 1 from public.product_entitlements e where e.buyer_id = (select auth.uid()) and e.product_id = planner_entries.product_id and e.active
))
with check (buyer_id = (select auth.uid()) and exists (
 select 1 from public.product_entitlements e where e.buyer_id = (select auth.uid()) and e.product_id = planner_entries.product_id and e.active
));
-- Somente serviço backend verificado concede/revoga entitlement.
-- Não enviar service_role ao navegador. Testar RLS com dois usuários reais antes de implantação.
