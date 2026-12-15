from .models import Product


class Cart:
    """سبد خرید مبتنی بر session."""

    def __init__(self, request):
        self.session = request.session
        self.data = self.session.setdefault("cart", {})

    def _save(self):
        self.session.modified = True

    def add(self, product, quantity=1, override=False):
        key = str(product.id)
        current = 0 if override else self.data.get(key, 0)
        qty = max(0, min(current + quantity, product.stock))
        if qty == 0:
            self.data.pop(key, None)
        else:
            self.data[key] = qty
        self._save()

    def remove(self, product):
        self.data.pop(str(product.id), None)
        self._save()

    def clear(self):
        self.session["cart"] = {}
        self._save()

    def __iter__(self):
        products = Product.objects.filter(id__in=self.data.keys()).select_related("category")
        for product in products:
            qty = self.data[str(product.id)]
            yield {"product": product, "quantity": qty, "total": product.price * qty}

    def __len__(self):
        return sum(self.data.values())

    @property
    def total(self):
        return sum(item["total"] for item in self)
