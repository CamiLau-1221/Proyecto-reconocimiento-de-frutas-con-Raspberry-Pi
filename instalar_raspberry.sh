#!/usr/bin/env bash
# Preparación inicial para Raspberry Pi OS 64 bits con escritorio.
set -euo pipefail

sudo apt update
sudo apt install -y git python3 python3-pip python3-venv \
  python3-opencv python3-numpy python3-picamera2 python3-libcamera

# Necesario para que el entorno vea Picamera2 y OpenCV instalados por apt.
python3 -m venv --system-site-packages .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

echo ""
echo "Instalación finalizada. Activa el entorno con:"
echo "  source .venv/bin/activate"
echo "Ejecuta con:"
echo "  python main.py --camara csi"
