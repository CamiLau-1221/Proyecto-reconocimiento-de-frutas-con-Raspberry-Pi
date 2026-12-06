"""Traducción y filtrado de las clases que reconoce el modelo."""
from collections import Counter

# Los modelos generales COCO detectan manzanas, bananos y naranjas.
# Un modelo personalizado puede incorporar limón u otras frutas.
TRADUCCIONES = {
    "apple": "Manzana", "banana": "Banano", "orange": "Naranja",
    "lemon": "Limón", "lime": "Lima", "mango": "Mango",
    "pear": "Pera", "pineapple": "Piña", "grape": "Uva",
    "strawberry": "Fresa", "watermelon": "Sandía",
    "manzana": "Manzana", "banano": "Banano",
    "platano": "Plátano", "plátano": "Plátano",
    "naranja": "Naranja", "limon": "Limón", "limón": "Limón",
    "mango": "Mango", "pera": "Pera",
}
PERMITIDAS = set(TRADUCCIONES)

def traducir(nombre: str) -> str:
    """Obtiene la etiqueta en español cuando existe traducción."""
    clave = str(nombre).strip().lower()
    return TRADUCCIONES.get(clave, str(nombre))

def es_fruta(nombre: str) -> bool:
    """Filtra objetos que NO son frutas, por ejemplo personas."""
    return str(nombre).strip().lower() in PERMITIDAS

def resumen(detecciones: list[dict]) -> dict[str, int]:
    """Cuenta las detecciones de la imagen actual, NO el total histórico."""
    return dict(Counter(d["nombre"] for d in detecciones))
