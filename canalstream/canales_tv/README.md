# 📺 CanalStream — Directorio de Canales en Vivo

Aplicación web desarrollada con **Flask** que permite visualizar, buscar y filtrar canales de televisión y radio en vivo a partir de un dataset JSON.

---

## 📋 Descripción

CanalStream es un directorio interactivo de canales en vivo (TV y radio) de Chile e internacionales. Permite buscar por nombre, filtrar por categoría y país, y ver el detalle de cada canal con sus distintas señales disponibles (YouTube, Twitch, iFrame, M3U8/HLS).

---

## 🗂️ Origen del JSON

- **URL original del dataset:** [https://github.com/pandasoli/tvchile/blob/main/canales.json](https://github.com/pandasoli/tvchile/blob/main/canales.json)

**Modificaciones realizadas al JSON:**
- Se añadieron canales internacionales (RT Español, France 24, BBC News, Sky News, ABC News, CBS News, Bloomberg, Al Jazeera, etc.)
- Se añadieron canales religiosos (Vatican News en múltiples idiomas)
- Se normalizó el campo `categoria` para todos los registros
- Se añadió el campo `id` dinámicamente en la aplicación (índice del array)

---

## 🚀 Instalación local

```bash
# 1. Clonar el repositorio
git clone https://github.com/TU_USUARIO/canalstream.git
cd canalstream

# 2. Crear entorno virtual
python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Ejecutar la app
python app.py
```

Visita: [http://localhost:5000](http://localhost:5000)

---

## 📁 Estructura del proyecto

```
canalstream/
├── app.py                  # Aplicación Flask principal
├── requirements.txt        # Dependencias Python
├── Procfile                # Configuración para despliegue (gunicorn)
├── .gitignore
├── data/
│   └── canales.json        # Dataset de canales
├── static/
│   └── css/
│       └── style.css       # Hoja de estilos personalizada
└── templates/
    ├── base.html           # Plantilla base con herencia
    ├── index.html          # Página principal
    ├── canales.html        # Listado y búsqueda (/canales)
    ├── detalle.html        # Vista de detalle (/canal/<id>)
    └── 404.html            # Página de error 404
```

---

## 🔍 Funcionalidades

- **Página principal** (`/`) con logo animado y acceso al directorio
- **Listado y búsqueda** (`/canales`):
  - Búsqueda parcial por nombre (insensible a mayúsculas y acentos)
  - Filtro dinámico por categoría (`<select>`)
  - Filtro dinámico por país (`<select>`)
  - Ordenación A→Z / Z→A
  - Formulario persistente (recuerda los valores tras cada búsqueda)
- **Vista de detalle** (`/canal/<id>`):
  - Toda la información del canal
  - Señales: YouTube, Twitch, iFrame, M3U8/HLS
  - Enlace de vuelta al listado
  - Error 404 si el ID no existe

---

## ☁️ Despliegue en Render

### Paso 1: Subir el código a GitHub

```bash
git init
git add .
git commit -m "Initial commit: proyecto Flask CanalStream"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/canalstream.git
git push -u origin main
```

### Paso 2: Crear servicio en Render

1. Ve a [https://render.com](https://render.com) y regístrate (gratis con GitHub)
2. Click en **"New +"** → **"Web Service"**
3. Conecta tu repositorio de GitHub
4. Configura el servicio:
   - **Name:** canalstream (o el que prefieras)
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
5. Click en **"Create Web Service"**

Render desplegará automáticamente y te dará una URL del tipo:  
`https://canalstream.onrender.com`

### Despliegues automáticos

Cada vez que hagas `git push` a `main`, Render redesplega automáticamente.

---

## 🛠️ Tecnologías

- **Backend:** Python 3, Flask 3
- **Frontend:** HTML5, CSS3 personalizado (sin frameworks)
- **Tipografías:** Bebas Neue + DM Sans (Google Fonts)
- **Despliegue:** Render (PaaS gratuito), Gunicorn

---

## 📸 Capturas

_(Añadir capturas de pantalla aquí tras el despliegue)_

---

## 👤 Autor

Proyecto académico desarrollado para la asignatura de Desarrollo Web con Flask.
