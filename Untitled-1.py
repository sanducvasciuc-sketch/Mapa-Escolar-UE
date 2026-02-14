"""
================================================================================
    MAPA DE INSTITUCIONES ESCOLARES DE LA UE
    Aplicación Web Interactiva
================================================================================

INSTRUCCIONES DE USO:

1. ABRIR LA APLICACIÓN:
   - Abre el archivo 'index.html' en tu navegador web
   - Se cargará automáticamente el mapa con todas las instituciones

2. CARACTERÍSTICAS PRINCIPALES:
   ✓ Mapa interactivo de Europa con instituciones educativas
   ✓ Búsqueda en tiempo real por nombre, ciudad o país
   ✓ Filtros por país y tipo de institución
   ✓ Lista sincronizada de instituciones
   ✓ Información completa: teléfono, email, sitio web
   ✓ Interfaz responsiva para PC, tablet y móvil

3. ARCHIVOS INCLUIDOS:
   - index.html      → Página principal
   - style.css       → Estilos y diseño
   - script.js       → Lógica interactiva
   - data.json       → Base de datos de instituciones
   - README.md       → Documentación completa

4. AGREGAR MÁS INSTITUCIONES:
   - Edita el archivo 'data.json'
   - Agrega un nuevo objeto con la estructura:
     {
       "id": número único,
       "nombre": "Nombre",
       "ciudad": "Ciudad",
       "país": "País",
       "latitud": número,
       "longitud": número,
       "tipo": "Tipo de institución",
       "teléfono": "+XX XXX XXXX",
       "email": "correo@ejemplo.com",
       "sitio_web": "https://..."
     }
   - Recarga la página para ver los cambios

5. REQUISITOS:
   - Navegador web moderno (Chrome, Firefox, Edge, Safari)
   - JavaScript habilitado
   - Conexión a Internet

6. PERSONALIZACIÓN:
   - Colores: Edita el archivo 'style.css'
   - Marcadores: Modifica 'script.js' (objeto typeColors)
   - Datos: Actualiza 'data.json'

================================================================================
¡LA APLICACIÓN ESTÁ LISTA PARA USAR!
================================================================================
"""
