#!/usr/bin/env python3
"""Aplicación completa: cámara -> YOLO -> resultado -> pantalla/captura.

Ejemplo:
    python main.py --camara csi --modelo modelos/mi_modelo.onnx
    python main.py --camara usb --indice-usb 0
    python main.py --imagen pruebas/manzana.jpg --salida resultado.jpg
"""
import argparse
from datetime import datetime
from pathlib import Path
import sys
import time

import cv2

from src.camaras import Camara
from src.detector import Detector
from src.interfaz import dibujar

def opciones():
    parser = argparse.ArgumentParser(
        description="Detección de frutas en Raspberry Pi con YOLO."
    )
    parser.add_argument("--modelo", default="yolo11n.pt",
                        help="Ruta al modelo .pt o .onnx compatible con Ultralytics.")
    parser.add_argument("--camara", choices=["auto", "csi", "usb"], default="auto")
    parser.add_argument("--indice-usb", type=int, default=0)
    parser.add_argument("--confianza", type=float, default=0.35)
    parser.add_argument("--tamano", type=int, default=640)
    parser.add_argument("--ancho", type=int, default=640)
    parser.add_argument("--alto", type=int, default=480)
    parser.add_argument("--imagen", type=Path,
                        help="Detecta una imagen en lugar de usar la cámara.")
    parser.add_argument("--salida", type=Path,
                        help="Archivo JPG o PNG de salida (con --imagen).")
    parser.add_argument("--sin-ventana", action="store_true",
                        help="No mostrar la ventana (ideal para SSH y pruebas).")
    return parser.parse_args()

def guardar(imagen, ruta):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    if not cv2.imwrite(str(ruta), imagen):
        raise RuntimeError(f"No fue posible guardar la imagen: {ruta}")
    print(f"Imagen guardada: {ruta.resolve()}")

def ejecutar():
    args = opciones()
    detector = Detector(args.modelo, args.confianza, args.tamano)
    if args.imagen:
        imagen = cv2.imread(str(args.imagen))
        if imagen is None:
            raise FileNotFoundError(f"No se puede leer {args.imagen}")
        detecciones = detector.detectar(imagen)
        resultado = dibujar(imagen, detecciones, camara="Archivo")
        print("Frutas:", [d["nombre"] for d in detecciones])
        if args.salida or args.sin_ventana:
            guardar(resultado, args.salida or Path("capturas/resultado.jpg"))
        if not args.sin_ventana:
            cv2.imshow("Reconocimiento de frutas", resultado)
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        return

    camara = None
    ultimo = time.perf_counter()
    try:
        camara = Camara(args.camara, args.indice_usb, args.ancho, args.alto)
        print(f"Cámara {camara.tipo} lista. Tecla S: guardar; Q: salir.")
        print("NOTA: El modelo general reconoce manzana, banano y naranja; "
              "para limón se requiere un modelo personalizado.")
        while True:
            imagen = camara.leer()
            detecciones = detector.detectar(imagen)
            ahora = time.perf_counter()
            fps = 1.0 / max(ahora - ultimo, 1e-6)
            ultimo = ahora
            resultado = dibujar(imagen, detecciones, fps, camara.tipo)

            if args.sin_ventana:
                # Para pruebas en SSH: una captura sin necesidad de escritorio.
                ruta = Path("capturas") / f"prueba_{datetime.now():%Y%m%d_%H%M%S}.jpg"
                guardar(resultado, ruta)
                print("Frutas:", [d["nombre"] for d in detecciones])
                break

            cv2.imshow("Reconocimiento de frutas | Raspberry Pi", resultado)
            tecla = cv2.waitKey(1) & 0xFF
            if tecla in (ord("q"), 27):
                break
            if tecla == ord("s"):
                ruta = Path("capturas") / f"fruta_{datetime.now():%Y%m%d_%H%M%S_%f}.jpg"
                guardar(resultado, ruta)
    finally:
        if camara:
            camara.cerrar()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    try:
        ejecutar()
    except (RuntimeError, FileNotFoundError, ValueError, ImportError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
