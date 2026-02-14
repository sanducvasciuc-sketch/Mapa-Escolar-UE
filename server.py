#!/usr/bin/env python3
"""
================================================================================
Servidor Local para la Aplicación de Mapa de Instituciones Escolares
================================================================================

Este script inicia un servidor HTTP local en el puerto 8000.

USO:
    python server.py

Luego abre en tu navegador:
    http://localhost:8000

Presiona Ctrl+C para detener el servidor.
"""

import http.server
import socketserver
import os
import webbrowser
from pathlib import Path

# Puerto del servidor
PORT = 8000

# Obtener la ruta del directorio actual
BASE_DIR = Path(__file__).parent

class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Manejador de solicitudes HTTP personalizado"""
    
    def do_GET(self):
        """Manejar solicitudes GET"""
        # Si se solicita la raíz, servir index.html
        if self.path == '/':
            self.path = '/index.html'
        
        return http.server.SimpleHTTPRequestHandler.do_GET(self)
    
    def end_headers(self):
        """Agregar headers personalizados"""
        # Agregar headers para evitar problemas de caché
        self.send_header('Cache-Control', 'no-store, no-cache, must-revalidate')
        self.send_header('Access-Control-Allow-Origin', '*')
        return http.server.SimpleHTTPRequestHandler.end_headers(self)

def main():
    """Función principal"""
    # Cambiar al directorio de la aplicación
    os.chdir(BASE_DIR)
    
    # Crear el servidor
    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print("=" * 70)
        print("🚀 Servidor de Instituciones Escolares - Mapa Interactivo UE")
        print("=" * 70)
        print(f"\n✓ Servidor iniciado en: http://localhost:{PORT}")
        print(f"✓ Directorio: {BASE_DIR}")
        print(f"\n📝 Nota: Presiona Ctrl+C para detener el servidor\n")
        
        # Intentar abrir el navegador automáticamente
        try:
            webbrowser.open(f'http://localhost:{PORT}')
            print("✓ Navegador abierto automáticamente")
        except:
            print("ℹ️  Abre tu navegador y ve a: http://localhost:{PORT}")
        
        print("\n" + "=" * 70)
        
        # Servir archivos
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n✓ Servidor detenido correctamente")
            print("=" * 70)

if __name__ == '__main__':
    main()
