from .models import Product


def recommend_for(user, limit=6):
    """Ordenamiento de contenido explicable usando intereses y disponibilidad."""
    products = Product.objects.filter(available=True, store__active=True).select_related("store")
    interests = {word.strip().casefold() for word in (getattr(user, "interests", "") or "").split(",") if word.strip()}
    ranked = []
    for product in products:
        category = product.category.casefold()
        text = f"{product.name} {product.description}".casefold()
        matched = next((term for term in interests if term == category or term in text or term in category), None)
        ranked.append((2 if matched else 0, product.created_at, product, matched))
    ranked.sort(key=lambda row: (row[0], row[1]), reverse=True)
    return [(product, f"Coincide con tu interés en {matched}." if matched else "Producto disponible de un comercio local.")
            for _, _, product, matched in ranked[:limit]]
