"""Supplied production-cost calculator and order source for the stand."""


def estimate_production_cost(recipe):
    """Return the ingredient and preparation cost for one recipe.

    :param recipe: dict - ingredient-name/cost pairs and a preparation_cost.
    :return: int - the total nonnegative cost for one recipe.

    This small model stands in for the stand's production-cost calculator.
    It does not check ingredient availability or change the recipe.
    """
    return sum(recipe["ingredients"].values()) + recipe["preparation_cost"]


class OrderSource:
    """Supply orders one at a time without requiring students to build a source."""

    def __init__(self, orders):
        """Keep a cursor over the supplied orders without modifying them."""
        self._orders = iter(orders)

    def next_order(self):
        """Return the next order, or None when no orders remain."""
        return next(self._orders, None)
