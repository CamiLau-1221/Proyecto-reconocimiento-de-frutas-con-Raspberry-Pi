# 🍎 Reconocimiento de frutas con Raspberry Pi y YOLO

Proyecto educativo para **Raspberry Pi 4 (4 GB)** con Raspberry Pi OS de
64 bits, cámara CSI (Picamera2) o cámara USB, Python, OpenCV y YOLO de
[Ultralytics](https://docs.ultralytics.com/).

## ¿Qué hace?

1. Abre una cámara o una imagen.
2. Pasa el fotograma por un modelo YOLO.
3. Filtra las detecciones para mostrar únicamente frutas.
4. Dibuja el rectángulo, el nombre traducido y la confianza.
5. Permite guardar capturas presionando **S** y salir con **Q**.

### Qué reconoce realmente

Con el modelo **general COCO** (`yolo11n.pt`), las clases de frutas disponibles
son **manzana, banano y naranja**. **Limón NO forma parte de COCO**.
Para reconocer limón, necesitarás un modelo entrenado para esa clase.
El modelo no está incluido en este repositorio: se descarga en el primer uso.

La calidad de los resultados depende de la iluminación, cámara, distancia,
imagen y modelo. No está validado aún en una Raspberry Pi específica.

## 1. Conectar la cámara

- **CSI**: apaga la Raspberry, conecta el cable a CSI y enciéndela.
  Verifica con `rpicam-hello`.
- **USB**: conecta la webcam y revisa con `v4l2-ctl --list-devices`
  (instala `v4l-utils` si no existe).

Se necesita Raspberry Pi OS **con escritorio** para la ventana de OpenCV.

## 2. Instalar todo (terminal de Raspberry Pi)

```bash
sudo apt update
sudo apt install -y git
git clone https://github.com/TU_USUARIO/reconocimiento-frutas-raspberry.git
cd reconocimiento-frutas-raspberry
bash instalar_raspberry.sh
```

Si copiaste la carpeta del ZIP en lugar de clonar, simplemente entra a ella:

```bash
cd ~/reconocimiento-frutas-raspberry
bash instalar_raspberry.sh
```

**Nota:** El primer arranque puede descargar bibliotecas grandes y el modelo.
Se requiere internet y espacio en la microSD. Versiones de PyTorch/Ultralytics
pueden presentar incompatibilidades en determinadas versiones de Raspberry Pi OS.

## 3. Ejecutar con cámara CSI

```bash
source .venv/bin/activate
python main.py --camara csi
```

## 4. Ejecutar con webcam USB

```bash
source .venv/bin/activate
python main.py --camara usb --indice-usb 0
```

## 5. Probar una fotografía, sin cámara

```bash
python main.py --imagen ruta/a/manzana.jpg --salida resultado.jpg --sin-ventana
```

## 6. Usar un modelo YOLO personalizado (.onnx)

Si ya tienes un archivo como `yolo26n_detect.onnx`:

```bash
python -m pip install onnxruntime
mkdir -p modelos
cp /RUTA/REAL/yolo26n_detect.onnx modelos/
python main.py --camara csi --modelo modelos/yolo26n_detect.onnx
```

No copies literalmente `/RUTA/REAL`: reemplázalo por la ubicación auténtica.
Los modelos ONNX deben ser compatibles con la interfaz de detección de
Ultralytics y disponer de metadatos de clases correctos; no todos los ONNX
son directamente intercambiables. **No se ha verificado ese modelo concreto.**

## 7. Uso

| Tecla | Acción |
|---|---|
| `S` | Guarda la imagen anotada en `capturas/` |
| `Q` o `Esc` | Cierra la aplicación |

Para SSH sin ventana, puedes usar:

```bash
python main.py --camara csi --sin-ventana
```

En este modo guarda una imagen y termina la ejecución.

## Estructura

```text
reconocimiento-frutas-raspberry/
├── main.py                    # Programa principal
├── src/
│   ├── camaras.py             # Webcam / Picamera2
│   ├── detector.py            # Inferencia YOLO
│   ├── interfaz.py            # Recuadros, texto y FPS
│   └── frutas.py              # Clases y traducciones
├── modelos/                   # Modelos personalizados (ignorados por Git)
├── capturas/                  # Fotos de prueba (ignoradas por Git)
├── tests/test_frutas.py       # Pruebas unitarias
├── instalar_raspberry.sh      # Instalación guiada
├── requirements.txt
├── .gitignore
└── README.md
```

## Pruebas sin hardware

```bash
python -m unittest discover -s tests -v
python -m compileall -q main.py src tests
```

## Subir a GitHub

**No compartas tu contraseña**. En la Raspberry Pi, instala la CLI de GitHub:

```bash
sudo apt install -y git gh
gh auth login
```

Entra a la carpeta del proyecto, revisa que no haya secretos y ejecuta:

```bash
git init
git branch -M main
git add .
git status
git commit -m "Proyecto de reconocimiento de frutas con Raspberry Pi"
gh repo create reconocimiento-frutas-raspberry --private --source=. --remote=origin --push
```

Puedes cambiar `--private` por `--public` cuando hayas revisado el código y
quieras hacerlo público. Si Git solicita identidad, usa:

```bash
git config --global user.name "TU_USUARIO_DE_GITHUB"
git config --global user.email "TU_CORREO_DE_GITHUB"
```

## Errores frecuentes

- `No module named picamera2`: instala `python3-picamera2` con apt y crea
  el entorno virtual con `--system-site-packages`.
- `No module named ultralytics`: activa `.venv` e instala requirements.
- `No se pudo abrir una cámara`: revisa conexiones, otros procesos que la usan,
  el índice USB y `rpicam-hello`.
- Ventana no abre: usa Raspberry Pi OS con escritorio o `--sin-ventana`.
- No reconoce limón: necesitas entrenar o suministrar un modelo con clase limón.
- Modelo ONNX falla: comprueba compatibilidad, metadatos y `onnxruntime`.

## Créditos y licencias

La implementación del proyecto se entrega como material educativo.
Ultralytics YOLO posee sus propias condiciones de licencia; revisa la licencia
del modelo y de Ultralytics antes de distribuir o comercializar una solución.
