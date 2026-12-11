import logging
from fastapi import Request


async def entrada_invalida(request, exc: RequestValidationError):
    """
    422: la petición/consulta no cumple con la estructura de Pydantic
    """
    campos = []
    for e in exc.errors():
        # e["loc"] trae algo como ('body', 'pregunta') o ('path', 'pedido_id').
        # [1:] quita 'body'/'path', e isinstance(p, str) ignora números si el JSON venía roto.
        partes = [p for p in e["loc"][1:] if isinstance(p, str)]
        campos.append(
            {
                "campo": ".".join(partes) or "cuerpo",
                "problema": e["msg"],
                # NOTA DE PRIVACIDAD: No incluimos e["input"] para no devolver ni loguear datos sensibles
            }
        )
        #campos = [ {"campo": "pedido_id", "problema": "String should match pattern '^PED-\\d{4}$'"} ]
    return error(
        422,
        "entrada_invalida",
        "La peticion no cumple el formato esperado.",
        campos=campos,
    )
async def consulta_bloqueada(request, exc: IntentoDeInyeccionError):
    """
    403: la petición/consulta contiene un intento de inyección de prompt
    """
    return error(
        403,
        "consulta_bloqueada",
        "La consulta fue bloqueada por contener un intento de inyección de prompt.",
        detalle=str(exc),
    )

async def entrada_invalida(request, exc: RequestValidationError):
    """
    422: la petición/consulta no cumple con la estructura de Pydantic
    """
    campos = []
    for e in exc.errors():
        # e["loc"] trae algo como ('body', 'pregunta') o ('path', 'pedido_id').
        # [1:] quita 'body'/'path', e isinstance(p, str) ignora números si el JSON venía roto.
        partes = [p for p in e["loc"][1:] if isinstance(p, str)]
        campos.append(
            {
                "campo": ".".join(partes) or "cuerpo",
                "problema": e["msg"],
                # NOTA DE PRIVACIDAD: No incluimos e["input"] para no devolver ni loguear datos sensibles
            }
        )
    #campos = [ {"campo": "pedido_id", "problema": "String should match pattern '^PED-\\d{4}$'"} ]
    return error(
        422,
        "entrada_invalida",
        "La peticion no cumple el formato esperado.",
        campos=campos,
    )

async def consulta_bloqueada(request, exc: IntentoDeInyeccionError):
    #400: Capa 3 detectó un posible prompt injection
    logger.warning("Consulta bloqueada por posible prompt injection")
    return error(400, "consulta_bloqueada", str(exc))

