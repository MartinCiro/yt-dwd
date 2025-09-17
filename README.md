# Video Downloader - yt-dlp Class

Una clase Python para descargar videos en máxima calidad usando yt-dlp.

## 📋 Requisitos Previos

- Python 3.7+
- pip (gestor de paquetes de Python)

## 🚀 Instalación y Configuración

### 1. Clonar o descargar el proyecto

```bash
git clone https://github.com/MartinCiro/yt-dwd
cd video-downloader
```

### 2. Crear y activar entorno virtual (venv)

**Activar venv:**

```bash
# Linux/MacOS
python -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

**Desactivar venv:**

```bash
deactivate
```

### 3. Instalar dependencias

```bash
# Instalar desde requirements.txt
pip install -r requirements.txt

# O instalar yt-dlp directamente
pip install yt-dlp
```

### 4. Actualizar requirements.txt

```bash
# Generar/actualizar requirements.txt
pip freeze > requirements.txt

# Instalar nuevas dependencias y actualizar
pip install <nueva-dependencia>
pip freeze > requirements.txt
```

## 🎯 Uso Básico

### Descargar un video

```bash
python descargar_videos.py https://youtube.com/watch?v=ejemplo
```

### Descargar múltiples videos

```bash
python descargar_videos.py url1 url2 url3
```

### Usar la clase en otro script

```python
from video_downloader import VideoDownloader

downloader = VideoDownloader(output_format="mkv")
downloader.download_video("https://youtube.com/watch?v=ejemplo")
```

## ⚙️ Configuración de la Clase

### Parámetros de inicialización

```python
downloader = VideoDownloader(
    output_format="mkv"  # "mkv", "mp4", o "webm"
)
```

## ✅ **Lo que SÍ puede hacer:**

### Formatos y Calidad

- ✅ Descargar en **máxima calidad disponible** automáticamente
- ✅ Combinar mejor video + mejor audio
- ✅ Soporte para formatos: **MKV, MP4, WebM**
- ✅ Detección automática de formatos disponibles

### Plataformas Soportadas

- ✅ YouTube
- ✅ Vimeo  
- ✅ Dailymotion
- ✅ Twitter
- ✅ Instagram
- ✅ Facebook
- ✅ TikTok
- ✅ +1000 sitios más (todos los soportados por yt-dlp)

### Características Técnicas

- ✅ Progreso de descarga en tiempo real
- ✅ Descarga múltiple de videos
- ✅ Nombres de archivo automáticos (título del video)
- ✅ Manejo robusto de errores
- ✅ Información de metadatos del video

## ❌ **Lo que NO puede hacer:**

### Limitaciones Técnicas

- ❌ Descargar videos premium/privados que requieran login
- ❌ Sortear paywalls o suscripciones
- ❌ Descargar listas de reproducción privadas
- ❌ Conversión de formatos (solo descarga y merge)
- ❌ Edición o procesamiento de video

### Limitaciones Legales

- ❌ Descargar contenido con restricciones DRM
- ❌ Sortear region blocks o georestricciones
- ❌ Descargar contenido privado sin permisos

### Limitaciones de Plataforma

- ❌ Netflix, Amazon Prime, HBO Max (DRM protegido)
- ❌ Plataformas con autenticación compleja
- ❌ Sitios con captchas o verificación humana

## 🛠️ Comandos Útiles

### Verificar instalación

```bash
python -c "import yt_dlp; print('yt-dlp instalado correctamente')"
```

### Ver versión de yt-dlp

```bash
python -c "import yt_dlp; print(yt_dlp.version.__version__)"
```

### Ejecutar tests básicos

```bash
python -c "
from video_downloader import VideoDownloader
downloader = VideoDownloader()
print('✅ Clase importada correctamente')
"
```

## 🔧 Troubleshooting

### Error: "ModuleNotFoundError: No module named 'yt_dlp'"

```bash
# Reactivar venv y reinstalar
deactivate
source venv/bin/activate  # o venv\Scripts\activate en Windows
pip install yt-dlp
```

### Error: "Unable to download webpage"

- Verificar conexión a internet
- Comprobar que la URL es válida y pública

### Error: "Video unavailable"

- El video puede haber sido eliminado
- Puede tener restricciones de región

## 📝 Notas Importantes

1. **Uso responsable**: Solo descargar contenido con permisos adecuados
2. **Calidad variable**: Depende de lo disponible en la plataforma origen
3. **Velocidad**: Depende de tu conexión y servidores origen
4. **Actualizaciones**: yt-dlp se actualiza frecuentemente para mantener compatibilidad

## 📜 Licencia

Este proyecto es para uso educativo. Verifica las políticas de uso de cada plataforma antes de descargar contenido.

---

**Última actualización**: yt-dlp soporta la mayoría de plataformas, pero algunas pueden requerir configuraciones adicionales o no ser compatibles.
