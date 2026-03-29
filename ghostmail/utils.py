import re

def extrair_link(texto):
    if not texto:
        return None

    links = re.findall(r'https?://[^\s"]+', texto)

    for link in links:
        if any(p in link.lower() for p in ["verify", "confirm", "activate"]):
            return link

    return links[0] if links else None