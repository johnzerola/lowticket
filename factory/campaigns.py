"""Local campaign planning and unit economics; no platform writes or credentials."""
from decimal import Decimal, InvalidOperation


def money(value):
    if value is None or isinstance(value, bool):
        raise ValueError("Informe um valor monetário explícito.")
    try:
        number = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError("Valor monetário inválido.") from exc
    if not number.is_finite() or number < 0:
        raise ValueError("Valores precisam ser finitos e não negativos.")
    return number


def unit_economics(price, variable_cost, refund_loss, target_profit):
    """Inputs in the same currency, per paid order; refund_loss includes reversals.

    Costs must cover platform/payment fees, taxes and variable fulfillment.
    This is a planning model, not a forecast or platform-attributed ROAS.
    """
    price, cost, loss, profit = map(money, (price, variable_cost, refund_loss, target_profit))
    if price == 0:
        raise ValueError("Preço deve ser maior que zero.")
    contribution = price - cost - loss
    target_cpa = contribution - profit
    return {
        "contribution_before_ads": str(contribution),
        "break_even_cpa": str(contribution) if contribution > 0 else None,
        "target_cpa": str(target_cpa) if target_cpa > 0 else None,
        "break_even_gross_roas": str(price / contribution) if contribution > 0 else None,
        "viable_before_ads": contribution > 0,
        "target_profit_feasible": target_cpa > 0,
    }


def readiness(config):
    """Require explicit readiness inputs; never infer readiness from copy or ad age."""
    missing = []
    for field in ("account_authorized", "product_deliverable", "checkout_verified", "tracking_verified"):
        if config.get(field) is not True:
            missing.append(field)
    if not isinstance(config.get("currency"), str) or len(config["currency"]) != 3 or not config["currency"].isascii() or not config["currency"].isalpha() or not config["currency"].isupper():
        missing.append("currency")
    for field in ("total_budget", "daily_budget", "target_cpa"):
        try:
            if money(config.get(field)) <= 0:
                missing.append(field)
        except ValueError:
            missing.append(field)
    try:
        if money(config.get("daily_budget")) > money(config.get("total_budget")):
            missing.append("daily_budget_exceeds_total")
    except ValueError:
        pass
    for field in ("start_at", "end_at", "attribution_window", "stop_rule"):
        if not isinstance(config.get(field), str) or not config[field].strip():
            missing.append(field)
    return {"planning_inputs_complete": not missing, "missing": missing,
            "execution_supported": False, "status": "DRAFT_ONLY"}


def draft(product, config):
    return {
        "product": product["slug"], "name": product["name"],
        "market": "BR", "language": "pt-BR", "objective": "purchase",
        "state": readiness(config), "configuration": config,
        "offer_status": product["status"],
        "hypothesis": "Mostrar a tarefa e a amostra pode melhorar a compreensão da oferta.",
        "test": {"variable": "creative_angle", "fixed": ["offer", "landing_page", "price", "audience"],
                 "allocation": "Definir distribuição e duração antes do teste; evitar ajustes diários pelo CTR.",
                 "primary_metric": "Custo por compra paga, conciliada e elegível à janela definida.",
                 "secondary_metrics": ["visita qualificada", "início de checkout", "reembolso", "margem após mídia"],
                 "interpretation": "Separar atribuição da plataforma e venda conciliada; amostra pequena é inconclusiva."},
        "creatives": [
            {"variant": "A", "angle": "tarefa concreta", "headline": product["variants"][0],
             "visual": "Demonstração da página ou atividade real do produto, com texto legível.",
             "cta": "Veja a amostra", "destination": f"/produto/{product['slug']}/"},
            {"variant": "B", "angle": "método e escopo", "headline": product["variants"][1],
             "visual": "Uma etapa do método em contexto; usar apenas ativos produzidos e revisados.",
             "cta": "Conheça o material", "destination": f"/produto/{product['slug']}/"},
        ],
        "review_before_launch": [product["review"], "Conferir correspondência entre anúncio, preço, página e entrega.",
                                  "Adaptar linguagem ao mercado; revisar políticas atuais da plataforma.",
                                  "Não alegar atributos pessoais sensíveis nem resultados garantidos."],
        "scaling": "Sem regra percentual automática. Avaliar compras maduras, margem, reembolsos, capacidade e novo teto autorizado.",
        "competitor_performance": "UNKNOWN — biblioteca pública não revela ROI ou vendas privadas.",
    }
