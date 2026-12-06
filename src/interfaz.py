"""Superpone recuadros y un panel informativo al fotograma."""
import cv2
from .frutas import resumen

def dibujar(imagen, detecciones, fps=0.0, camara=""):
    """Dibuja cajas y etiquetas; devuelve una copia del fotograma."""
    salida = imagen.copy()
    for item in detecciones:
        x1, y1, x2, y2 = item["caja"]
        cv2.rectangle(salida, (x1, y1), (x2, y2), (0, 205, 0), 2)
        etiqueta = f'{item["nombre"]} {item["confianza"]:.0%}'
        y = max(20, y1 - 10)
        cv2.putText(salida, etiqueta, (x1, y),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 240, 0), 2)
    conteos = resumen(detecciones)
    titulo = ", ".join(f"{nombre}: {n}" for nombre, n in conteos.items())
    if not titulo:
        titulo = "Sin frutas detectadas"
    # Banda informativa para mostrar el estado de la detección.
    cv2.rectangle(salida, (0, 0), (salida.shape[1], 52), (30, 30, 30), -1)
    cv2.putText(salida, titulo[:65], (10, 21),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)
    cv2.putText(salida, f"{camara} | FPS: {fps:.1f} | S: foto | Q: salir",
                (10, 43), cv2.FONT_HERSHEY_SIMPLEX, 0.47,
                (200, 200, 200), 1)
    return salida
