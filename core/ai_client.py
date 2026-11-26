import json
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from django.conf import settings


class AIServiceError(Exception):
    """Safe, user-facing error raised when the Node AI service is unavailable."""


def generate_assistant_answer(question, user, products):
    payload = {
        "question": question,
        "preferences": getattr(user, "interests", "") or "",
        "products": [
            {
                "id": product.pk,
                "name": product.name,
                "category": product.category,
                "description": product.description[:300],
                "price": str(product.price),
                "store": product.store.name,
                "neighborhood": product.store.neighborhood,
            }
            for product in products
        ],
    }
    node_base_url = settings.NODE_SERVICE_URL.rstrip("/")
    if not node_base_url.startswith(("http://", "https://")):
        node_base_url = f"http://{node_base_url}"
    request = Request(
        f"{node_base_url}/api/v1/assistant/recommendations",
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={"Content-Type": "application/json", "X-Internal-Token": settings.NODE_INTERNAL_TOKEN},
        method="POST",
    )
    try:
        with urlopen(request, timeout=35) as response:
            result = json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        try:
            detail = json.loads(error.read().decode("utf-8")).get("error", "")
        except (json.JSONDecodeError, UnicodeDecodeError):
            detail = ""
        if error.code == 503:
            raise AIServiceError("La IA generativa todavía no está configurada. Se necesita una clave API en el servicio Node.") from error
        if error.code == 401:
            raise AIServiceError("La conexión segura entre Django y Node no está configurada correctamente.") from error
        if error.code == 429:
            raise AIServiceError("El servicio está ocupado. Espera un minuto e inténtalo de nuevo.") from error
        raise AIServiceError(detail or "El servicio de IA no pudo responder.") from error
    except (URLError, TimeoutError, json.JSONDecodeError, UnicodeDecodeError) as error:
        raise AIServiceError("No fue posible conectar con el servicio de IA. Comprueba que Node esté iniciado.") from error

    answer = result.get("answer")
    if not isinstance(answer, str) or not answer.strip():
        raise AIServiceError("El servicio de IA devolvió una respuesta vacía.")
    return {"answer": answer.strip(), "model": result.get("model", ""), "provider": result.get("provider", "")}
