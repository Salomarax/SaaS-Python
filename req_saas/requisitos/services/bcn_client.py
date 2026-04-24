import requests

# URL base del sitio de la Biblioteca del Congreso Nacional (BCN)
BASE_URL = "https://www.leychile.cl/"


# Obtiene el XML de una norma desde la API de BCN
def get_norma_xml(id_norma: int) -> str | None:
    """
    Función que consulta la API de BCN y devuelve el XML de una norma.

    Parámetros:
    - id_norma: ID numérico de la norma en BCN (ej: 21663)

    Retorna:
    - string con el XML si la consulta es exitosa
    - None si ocurre un error o la respuesta no es válida
    """

    # Construye la URL de consulta
    # Ejemplo:
    # https://www.leychile.cl/Consulta/obtxml?opt=7&idNorma=21663
    url = f"{BASE_URL}Consulta/obtxml?opt=7&idNorma={id_norma}"

    try:
        # Realiza la petición HTTP GET
        # timeout evita bloqueos si el servidor no responde
        response = requests.get(url, timeout=15)

        # Verifica que la respuesta sea exitosa (HTTP 200)
        if response.status_code != 200:
            return None

        # Validación adicional: asegura que la respuesta sea XML
        # (BCN a veces responde HTML en errores o bloqueos)
        if "xml" not in response.headers.get("Content-Type", "").lower():
            return None

        # Retorna el contenido XML en formato texto
        return response.text

    except requests.RequestException:
        # Captura errores de red:
        # - sin conexión
        # - timeout
        # - error DNS
        # - servidor caído
        return None
