# 🗺️ Mapa de Instituciones Escolares de la UE

Una aplicación web interactiva que muestra todas las instituciones escolares e infantiles de países miembros de la Unión Europea.

## 🚀 Características

✅ **Mapa Interactivo** - Visualiza instituciones en un mapa de toda Europa
✅ **Filtros Avanzados** - Busca por país, tipo de institución o nombre
✅ **Búsqueda en Tiempo Real** - Localiza rápidamente lo que buscas
✅ **Lista Sincronizada** - La lista lateral se sincroniza con el mapa
✅ **Información Detallada** - Acceso a teléfono, email y sitio web de cada institución
✅ **Diseño Responsivo** - Funciona perfectamente en PC, tablet y móvil
✅ **Interfaz Intuitiva** - Fácil de usar para cualquier usuario

## 📋 Tipos de Instituciones

- 🏫 Educación Infantil
- 📚 Educación Primaria
- 🎓 Educación Secundaria
- 🏛️ Universidad
- 💼 Centro Especial

## 📁 Estructura de Archivos

```
Web escuelas UE/
├── index.html          # Página principal
├── style.css           # Estilos CSS
├── script.js           # Lógica JavaScript
├── data.json           # Base de datos de instituciones
└── README.md          # Este archivo
```

## 🌍 Países Incluidos

Actualmente, la aplicación incluye instituciones de:

- 🇪🇸 España
- 🇫🇷 Francia
- 🇩🇪 Alemania
- 🇮🇹 Italia
- 🇳🇱 Países Bajos
- 🇵🇹 Portugal
- 🇵🇱 Polonia
- 🇦🇹 Austria
- 🇸🇪 Suecia
- 🇩🇰 Dinamarca

*Puedes agregar más instituciones editando el archivo `data.json`*

## 💻 Cómo Usar

### 1. **Abrir la Aplicación**
   - Abre `index.html` en tu navegador web favorito

### 2. **Buscar Instituciones**
   - Usa el campo de búsqueda superior para encontrar por nombre, ciudad o país
   - La búsqueda es en tiempo real

### 3. **Filtrar por País**
   - Selecciona un país del menú desplegable
   - Solo verás instituciones de ese país

### 4. **Filtrar por Tipo**
   - Selecciona el tipo de institución (Infantil, Primaria, etc.)
   - Combina filtros para búsquedas más precisas

### 5. **Interactuar con el Mapa**
   - **Hacer zoom**: Rueda del ratón o botones +/-
   - **Mover**: Arrastra el mapa
   - **Información**: Haz clic en un marcador para ver detalles

### 6. **Lista de Instituciones**
   - Haz clic en cualquier institución en la lista lateral
   - Se resaltará y se centrará en el mapa

## 📊 Formato de Datos (data.json)

Cada institución debe tener la siguiente estructura:

```json
{
  "id": 1,
  "nombre": "Nombre de la institución",
  "ciudad": "Ciudad",
  "país": "País",
  "latitud": 40.4168,
  "longitud": -3.7038,
  "tipo": "Educación Primaria",
  "teléfono": "+34 91 234 5678",
  "email": "info@ejemplo.es",
  "sitio_web": "https://www.ejemplo.es"
}
```

## 🔧 Agregar Nuevas Instituciones

1. Abre el archivo `data.json`
2. Agrega un nuevo objeto a la matriz "instituciones"
3. Asegúrate de:
   - Usar un ID único
   - Proporcionar coordenadas válidas (latitud, longitud)
   - Usar uno de los tipos predefinidos
   - Guardar el archivo

Ejemplo:

```json
{
  "id": 21,
  "nombre": "Escuela Nueva Generación",
  "ciudad": "Bruselas",
  "país": "Bélgica",
  "latitud": 50.8503,
  "longitud": 4.3517,
  "tipo": "Educación Primaria",
  "teléfono": "+32 2 123 4567",
  "email": "info@nuevageneracion.be",
  "sitio_web": "https://www.nuevageneracion.be"
}
```

## 🎨 Personalización

### Cambiar Colores

Edita las variables CSS en `style.css`:

```css
:root {
    --primary-color: #3b82f6;      /* Azul principal */
    --secondary-color: #10b981;    /* Verde secundario */
    --danger-color: #ef4444;       /* Rojo */
}
```

### Cambiar Colores de Marcadores

En `script.js`, modifica el objeto `typeColors`:

```javascript
const typeColors = {
    'Educación Infantil': '#ef4444',
    'Educación Primaria': '#f97316',
    // ... más tipos
};
```

## 🌐 Tecnologías Utilizadas

- **HTML5** - Estructura
- **CSS3** - Diseño y estilos
- **JavaScript Vanilla** - Lógica interactiva
- **Leaflet.js** - Mapas interactivos
- **OpenStreetMap** - Datos del mapa

## 📱 Compatibilidad

✅ Chrome/Edge (recomendado)
✅ Firefox
✅ Safari
✅ Navegadores móviles
✅ Internet Explorer 11+ (parcial)

## ⚡ Requisitos

- Navegador moderno con JavaScript habilitado
- Conexión a Internet (para cargar mapas y tiles)
- Resolución mínima: 320px de ancho

## 📝 Notas

- Los datos de instituciones son de ejemplo. Actualízalos con información real.
- La aplicación funciona completamente en el cliente (sin servidor necesario)
- Los cambios en `data.json` se reflejan al recargar la página

## 🤝 Contribuciones

Para agregar más instituciones o mejorar la aplicación:

1. Edita `data.json` con nuevas instituciones
2. Verifica que las coordenadas sean correctas
3. Prueba el archivo en tu navegador

## 📞 Soporte

Si encontras problemas:

1. Verifica que `data.json` esté en el mismo directorio que `index.html`
2. Recarga la página (Ctrl+F5)
3. Abre la consola del navegador (F12) para ver errores
4. Verifica que data.json tenga formato JSON válido

## 📄 Licencia

Esta aplicación es de código abierto y puede ser modificada libremente.

---

**Creado:** Febrero 2026  
**Última actualización:** Febrero 2026
