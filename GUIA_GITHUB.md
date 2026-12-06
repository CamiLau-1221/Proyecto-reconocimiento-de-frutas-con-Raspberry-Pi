# Guía para publicar el proyecto

## 1. Extraer el ZIP en Raspberry Pi

Copia la carpeta `reconocimiento-frutas-raspberry` a tu directorio personal.
No copies contraseñas ni tokens dentro del repositorio.

## 2. Revisar qué se publicará

```bash
cd ~/reconocimiento-frutas-raspberry
git init
git branch -M main
git add .
git status
```

Los entornos virtuales, capturas y archivos de modelo están excluidos.
Revisa el resultado de `git status` antes de hacer público el proyecto.

## 3. Configurar la identidad de Git

```bash
git config --global user.name "TU_USUARIO_DE_GITHUB"
git config --global user.email "TU_CORREO_DE_GITHUB"
```

## 4. Instalar e iniciar sesión

```bash
sudo apt update
sudo apt install -y git gh
gh auth login
```

Escoge GitHub.com, HTTPS y "Login with a web browser".
No pegues tu contraseña en ninguna conversación.

## 5. Publicar

```bash
git commit -m "Primera versión del detector de frutas"
gh repo create reconocimiento-frutas-raspberry --private --source=. --remote=origin --push
```

## 6. Modificar y volver a publicar

```bash
git add .
git commit -m "Mejoras de la interfaz"
git push
```

## 7. Hacerlo público más adelante

Desde GitHub -> repositorio -> Settings -> General -> Danger Zone ->
Change repository visibility. Revisa primero licencias y datos privados.
