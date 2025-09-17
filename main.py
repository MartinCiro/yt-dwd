#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import yt_dlp
import sys
from typing import List, Optional

class VideoDownloader:
    """Clase para descargar videos en máxima calidad usando yt-dlp"""
    
    def __init__(self, output_format: str = "mkv"):
        """
        Inicializa el descargador de videos
        
        Args:
            output_format: Formato de salida ("mkv", "mp4", "webm")
        """
        self.output_format = output_format
        self.ydl_opts = {
            'format': 'bestvideo+bestaudio/best',
            'merge_output_format': output_format,
            'outtmpl': '%(title)s.%(ext)s',
            'quiet': False,
            'no_warnings': False,
            'progress_hooks': [self._progress_hook],
        }
    
    def _progress_hook(self, d: dict) -> None:
        """Maneja el progreso de la descarga"""
        if d['status'] == 'downloading':
            porcentaje = d.get('_percent_str', '0%')
            velocidad = d.get('_speed_str', 'N/A')
            tiempo_restante = d.get('_eta_str', 'N/A')
            
            print(f"\r📥 Progreso: {porcentaje} | Velocidad: {velocidad} | ETA: {tiempo_restante}", 
                  end='', flush=True)
        
        elif d['status'] == 'finished':
            print(f"\n🔄 Combinando streams...")
    
    def _get_video_info(self, url: str) -> Optional[dict]:
        """Obtiene información del video"""
        try:
            with yt_dlp.YoutubeDL({'quiet': True}) as ydl:
                return ydl.extract_info(url, download=False)
        except Exception as e:
            print(f"❌ Error al obtener información: {e}")
            return None
    
    def download_video(self, url: str) -> bool:
        """
        Descarga un video en máxima calidad
        
        Args:
            url: URL del video a descargar
            
        Returns:
            bool: True si la descarga fue exitosa, False en caso contrario
        """
        info = self._get_video_info(url)
        if not info:
            return False
        
        print(f"🚀 Descargando: {info.get('title', 'Video')}")
        print(f"📊 Formato: {self.output_format.upper()} | Calidad: Máxima")
        
        try:
            with yt_dlp.YoutubeDL(self.ydl_opts) as ydl:
                ydl.download([url])
            
            print(f"✅ Descarga completada: {info.get('title', 'Video')}")
            return True
            
        except Exception as e:
            print(f"❌ Error durante la descarga: {e}")
            return False
    
    def download_multiple(self, urls: List[str]) -> None:
        """
        Descarga múltiples videos
        
        Args:
            urls: Lista de URLs a descargar
        """
        total = len(urls)
        for i, url in enumerate(urls, 1):
            print(f"\n{'='*50}")
            print(f"📋 Video {i}/{total}")
            print(f"{'='*50}")
            self.download_video(url)
        
        print(f"\n🎉 Todas las descargas completadas! ({total} videos)")

def main():
    """Función principal"""
    if len(sys.argv) < 2:
        print("Uso: python descargar_videos.py <URL1> <URL2> ...")
        print("Ejemplo: python descargar_videos.py https://youtube.com/watch?v=abc123")
        sys.exit(1)
    
    # Crear instancia del descargador (MKV por defecto)
    downloader = VideoDownloader(output_format="mkv")
    
    # Obtener URLs de los argumentos
    urls = sys.argv[1:]
    
    # Descargar
    if len(urls) == 1:
        downloader.download_video(urls[0])
    else:
        downloader.download_multiple(urls)

if __name__ == "__main__":
    # Verificar dependencias
    try:
        import yt_dlp
    except ImportError:
        print("❌ yt-dlp no está instalado. Instálalo con:")
        print("pip install yt-dlp")
        sys.exit(1)
    
    main()