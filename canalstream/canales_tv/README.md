## 🗂️ Origen del JSON

- **URL original del dataset:** [https://github.com/pandasoli/tvchile/blob/main/canales.json](https://github.com/pandasoli/tvchile/blob/main/canales.json)

**Modificaciones realizadas al JSON:**
- Se añadieron canales internacionales (RT Español, France 24, BBC News, Sky News, ABC News, CBS News, Bloomberg, Al Jazeera, etc.)
- Se añadieron canales religiosos (Vatican News en múltiples idiomas)
- Se normalizó el campo `categoria` para todos los registros
- Se añadió el campo `id` dinámicamente en la aplicación (índice del array)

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

## ☁️ Despliegue en Render

`[https://canalstream.onrender.com](https://proyecto-flask-jicf.onrender.com/)`

---

## 👤 Autor

Pablo Villalón Alfaro
