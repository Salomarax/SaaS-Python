import xml.etree.ElementTree as ET


# Parsea el XML de una norma BCN y extrae datos básicos
def parse_norma_xml(xml: str) -> dict:
    """
    Recibe el XML del BCN y extrae información básica:
    - Tipo
    - Número
    - Título
    - Organismo (Entidad)
    """

    try:
        # Convierte el string XML en un árbol navegable
        root = ET.fromstring(xml)

        # Función auxiliar para buscar texto por múltiples posibles etiquetas
        # Usa endswith para ignorar namespaces del XML
        def find_text(tag_names):
            for elem in root.iter():
                if elem.tag.lower().endswith(tuple(tag.lower() for tag in tag_names)):
                    if elem.text and elem.text.strip():
                        return elem.text.strip()
            return None

        # Extrae los campos principales
        tipo = find_text(["Tipo", "TipoNorma"])
        numero = find_text(["Numero", "NumeroNorma"])
        titulo = find_text(["TituloNorma", "Titulo"])
        organismo = find_text(["Organismo", "Entidad"])

        # Retorna un diccionario con la información
        return {
            "tipo": tipo,
            "numero": numero,
            "titulo": titulo,
            "entidad": organismo,
        }

    except ET.ParseError:
        # Manejo de error si el XML está mal formado
        return {
            "error": "XML inválido",
        }


# Parsea los artículos (items) de la norma desde el XML
def parse_articulos(xml_string):
    # Convierte el XML en árbol
    root = ET.fromstring(xml_string)

    articulos = []

    # Recorre todos los nodos del XML
    for elem in root.iter():
        # Busca estructuras funcionales (donde están los artículos)
        # endswith permite ignorar namespaces
        if elem.tag.endswith("EstructuraFuncional"):
            tipo = elem.attrib.get("tipoParte")

            # Filtra solo los que son artículos
            if tipo == "Artículo":
                numero = None
                texto = None

                # Recorre hijos del artículo
                for child in elem:
                    # Obtiene el texto del artículo
                    if child.tag.endswith("Texto"):
                        texto = child.text

                    # Busca metadatos para obtener el número del artículo
                    if child.tag.endswith("Metadatos"):
                        for meta in child:
                            if meta.tag.endswith("NombreParte"):
                                numero = meta.text

                # Agrega el artículo a la lista
                articulos.append(
                    {
                        "numero": numero.strip() if numero else "",
                        "contenido": texto.strip() if texto else "",
                    },
                )

    return articulos
