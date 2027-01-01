"""Proposed tools for the Awkward Ice-Cream Stand."""

from stand_support import estimate_production_cost


def prepare_flavor_labels(suggestions):
    """Clean suggested labels and keep each distinct result once.

    :param suggestions: list[str] - proposed flavor labels.
    :return: list[str] - nonempty, title-cased labels in first-seen order.
    """
    labels = []
    for suggestion in suggestions:
        if (label := suggestion.strip(" ~-.;").title()) and label not in labels:
            labels.append(label)
    return labels


def check_ingredient_stock(recipes, available_ingredients):
    """Report which recipes can be made and what the others are missing.

    :param recipes: list[dict] - records with unique names and ingredient dicts.
    :param available_ingredients: set[str] - ingredients currently in stock.
    :return: dict - ready names and missing ingredients grouped by flavor.
    """
    ready = []
    missing_by_flavor = {}
    for recipe in recipes:
        if missing := set(recipe["ingredients"]) - available_ingredients:
            missing_by_flavor[recipe["name"]] = missing
        else:
            ready.append(recipe["name"])
    return {"ready": ready, "missing": missing_by_flavor}


def create_tasting_shortlist(recipes, spending_limit):
    """Select affordable recipes and calculate their remaining allowances.

    :param recipes: list[dict] - names, ingredient costs, and preparation costs.
    :param spending_limit: int - nonnegative allowance for each recipe.
    :return: list[tuple[str, int]] - names and remaining allowances, in order.
    """
    shortlist = []
    for recipe in recipes:
        if (cost := estimate_production_cost(recipe)) <= spending_limit:
            shortlist.append((recipe["name"], spending_limit - cost))
    return shortlist


def find_supplier(ingredient, suppliers):
    """Find the first supplier offering a quote for an ingredient.

    :param ingredient: str - the missing ingredient to source.
    :param suppliers: list[dict] - name/price-list records, in preference order.
    :return: tuple[str, int] or None - supplier name and quote, if available.
    """
    for supplier in suppliers:
        if (quote := supplier["prices"].get(ingredient)) is not None:
            return supplier["name"], quote
    return None


def build_preparation_queue(order_source):
    """Tally scoops for active orders until the supplied source is exhausted.

    :param order_source: OrderSource - supplies orders through next_order().
    :return: dict[str, int] - total scoops required for each active flavor.
    """
    queue = {}
    while (order := order_source.next_order()) is not None:
        if not order["cancelled"]:
            flavor = order["flavor"]
            queue[flavor] = queue.get(flavor, 0) + order["scoops"]
    return queue
