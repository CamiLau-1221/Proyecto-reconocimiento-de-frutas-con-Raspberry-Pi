"""Detección de objetos con YOLO: admite .pt y modelos ONNX compatibles."""
from pathlib import Path
from .frutas import es_fruta, traducir

class Detector:
    def __init__(self, archivo_modelo="yolo11n.pt", confianza=0.35, tamano=640):
        from ultralytics import YOLO
        if not (0.0 < confianza <= 1.0):
            raise ValueError("La confianza debe estar entre 0 y 1.")
        self.ruta_modelo = archivo_modelo
        self.modelo = YOLO(archivo_modelo, task="detect")
        self.confianza = confianza
        self.tamano = tamano

    def detectar(self, imagen):
        """Retorna una lista de detecciones filtradas a frutas."""
        predicciones = self.modelo.predict(
            source=imagen, conf=self.confianza, imgsz=self.tamano,
            verbose=False, device="cpu"
        )
        resultado = predicciones[0]
        nombres = resultado.names
        detecciones = []
        if resultado.boxes is None:
            return detecciones
        for caja in resultado.boxes:
            indice = int(caja.cls.item())
            nombre_original = nombres[indice]
            if not es_fruta(nombre_original):
                continue
            x1, y1, x2, y2 = [int(v) for v in caja.xyxy[0].tolist()]
            detecciones.append({
                "nombre": traducir(nombre_original),
                "original": nombre_original,
                "confianza": float(caja.conf.item()),
                "caja": (x1, y1, x2, y2),
            })
        return detecciones
