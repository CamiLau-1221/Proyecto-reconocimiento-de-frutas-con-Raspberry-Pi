# Modelos

El modelo general `yolo11n.pt` se descarga automáticamente al ejecutar por primera
vez `python main.py` con internet.

También puedes colocar aquí un modelo de detección YOLO personalizado y ejecutar:

```bash
python main.py --modelo modelos/mi_modelo.onnx --camara csi
```

Para modelos ONNX instala primero `python -m pip install onnxruntime`.
Comprueba la compatibilidad de tu arquitectura Python/ARM con ONNX Runtime.

**Importante**: si el modelo no fue entrenado para reconocer limón, no podrá
identificarlo de forma confiable. El código traduce la etiqueta, pero no crea
clases nuevas.
