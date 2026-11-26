"""Motor local de recomendaciones: funciona sin claves ni servicios de pago."""

import re
import unicodedata


STOP_WORDS = {
    "a", "al", "algun", "alguna", "algo", "algunos", "con", "de", "del", "el", "en",
    "esta", "este", "estoy", "la", "las", "lo", "los", "me", "mi", "para", "por",
    "que", "quiero", "quisiera", "recomienda", "recomiendame", "busco", "buscar", "un",
    "una", "unos", "unas", "necesito", "hay", "tienes", "tienen", "dame", "mas", "menos",
    "barato", "barata", "economico", "economica", "pesos", "cop", "hasta", "maximo", "maxima",
}


def normalize(value):
    normalized = unicodedata.normalize("NFD", value.casefold())
    return "".join(char for char in normalized if unicodedata.category(char) != "Mn")


def tokens(value):
    return {word for word in re.findall(r"[a-z0-9]+", normalize(value)) if len(word) > 2 and word not in STOP_WORDS}


def budget_limit(question):
    normalized = normalize(question)
    match = re.search(r"(?:menos de|por debajo de|hasta|maximo|maxima|tope de|no mas de)\s*\$?\s*([\d.,]+)", normalized)
    if not match:
        return None
    digits = re.sub(r"\D", "", match.group(1))
    return int(digits) if digits else None


def format_cop(value):
    return f"${int(value):,}".replace(",", ".")


def recommend_locally(question, user, products, limit=3):
    """Return an explainable catalog answer with name, category, preference and budget matches."""
    query_terms = tokens(question)
    interest_terms = tokens(getattr(user, "interests", "") or "")
    maximum = budget_limit(question)
    ranked = []

    for product in products:
        price = int(product.price)
        if maximum is not None and price > maximum:
            continue
        name_terms = tokens(product.name)
        category_terms = tokens(product.category)
        description_terms = tokens(product.description or "")
        store_terms = tokens(product.store.name)
        name_matches = query_terms & name_terms
        category_matches = query_terms & category_terms
        detail_matches = query_terms & (description_terms | store_terms)
        preference_matches = interest_terms & (name_terms | category_terms | description_terms)
        score = 6 * len(name_matches) + 4 * len(category_matches) + len(detail_matches) + 2 * len(preference_matches)
        ranked.append((score, price, product, name_matches | category_matches | detail_matches, preference_matches))

    ranked.sort(key=lambda row: (-row[0], row[1], row[2].name.casefold()))
    matches = [row for row in ranked if row[0] > 0]
    if not matches:
        matches = ranked

    if not matches:
        answer = "Todavía no hay productos disponibles en el catálogo. Vuelve a consultar cuando los comercios publiquen sus productos."
        if maximum is not None:
            answer = f"No encontré productos disponibles por debajo de {format_cop(maximum)}. {answer}"
        return {"answer": answer, "provider": "MercadoLocal", "model": "Recomendador local por contenido"}

    selected = matches[:limit]
    if selected[0][0] > 0:
        intro = "Encontré estas opciones que coinciden con tu búsqueda:"
    elif interest_terms:
        intro = "No encontré una coincidencia exacta. Según tus intereses, puedes mirar estas opciones:"
    else:
        intro = "No encontré una coincidencia exacta. Estas son algunas opciones disponibles:"

    lines = []
    for _, _, product, matched_terms, preference_matches in selected:
        location = product.store.name
        if product.store.neighborhood:
            location += f" · {product.store.neighborhood}"
        reasons = []
        if matched_terms:
            reasons.append("coincide con " + ", ".join(sorted(matched_terms)))
        if preference_matches:
            reasons.append("relacionado con tus intereses")
        reason = f" ({'; '.join(reasons)})" if reasons else ""
        lines.append(f"• {product.name} — {format_cop(product.price)} en {location}{reason}")

    suffix = f"\nFiltré por un presupuesto de hasta {format_cop(maximum)}." if maximum is not None else ""
    return {
        "answer": intro + "\n" + "\n".join(lines) + suffix + "\nConfirma la disponibilidad directamente con el comercio.",
        "provider": "MercadoLocal",
        "model": "Recomendador local por contenido",
    }
