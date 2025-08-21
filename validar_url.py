"""
    Retorna True si:
    - Empieza con http:// o https://
    - Tiene un dominio con al menos un punto y partes no vacías
    """


def validar_url(url: str) -> bool:

    # Validar protocolo
    if not (url.startswith("http://") or url.startswith("https://")):
        return False

    # Quitar el protocolo
    resto = url.split("://", 1)[1]

    # Obtener el host
    host = resto.split("/", 1)[0]

    # Validar dominio
    if "." not in host:
        return False

    partes = host.split(".")
    if any(p == "" for p in partes):
        return False

    return True



