"""Abre una cámara CSI (Picamera2) o una cámara USB (OpenCV)."""
import time
import cv2

class Camara:
    """Interfaz común para ambas clases de cámara."""

    def __init__(self, origen="auto", indice_usb=0, ancho=640, alto=480):
        self.picam = None
        self.usb = None
        self.tipo = ""
        self.ancho, self.alto = ancho, alto

        if origen in ("auto", "csi"):
            try:
                from picamera2 import Picamera2  # Instalado por apt en Raspberry Pi OS
                self.picam = Picamera2()
                configuracion = self.picam.create_preview_configuration(
                    main={"size": (ancho, alto), "format": "RGB888"}
                )
                self.picam.configure(configuracion)
                self.picam.start()
                time.sleep(1)
                self.tipo = "CSI"
                return
            except Exception as exc:
                if self.picam is not None:
                    try:
                        self.picam.close()
                    except Exception:
                        pass
                self.picam = None
                if origen == "csi":
                    raise RuntimeError(f"No fue posible iniciar la cámara CSI: {exc}") from exc

        if origen in ("auto", "usb"):
            self.usb = cv2.VideoCapture(indice_usb, cv2.CAP_V4L2)
            if not self.usb.isOpened():
                self.usb.release()
                raise RuntimeError(
                    "No se pudo abrir ninguna cámara. Prueba --camara csi, "
                    "--camara usb o --indice-usb 1."
                )
            self.usb.set(cv2.CAP_PROP_FRAME_WIDTH, ancho)
            self.usb.set(cv2.CAP_PROP_FRAME_HEIGHT, alto)
            self.tipo = "USB"
            return

        raise ValueError("La cámara debe ser auto, csi o usb.")

    def leer(self):
        """Devuelve fotograma BGR (compatible con OpenCV/Ultralytics)."""
        if self.picam is not None:
            # RGB888 de Picamera2 suele llegar en orden BGR a OpenCV.
            # Capturamos el arreglo sin convertir para el pipeline OpenCV.
            imagen = self.picam.capture_array()
            return imagen
        ok, imagen = self.usb.read()
        if not ok:
            raise RuntimeError("La cámara USB dejó de entregar imágenes.")
        return imagen

    def cerrar(self):
        """Libera los recursos incluso si se produce un error."""
        if self.picam is not None:
            self.picam.stop()
            self.picam.close()
            self.picam = None
        if self.usb is not None:
            self.usb.release()
            self.usb = None
