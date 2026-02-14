# ⚡ Inicio Rápido - Mapa de Instituciones Escolares UE

## 🚀 Comenzar en 1 minuto

### Opción 1: Abrir directamente (Recomendado)
```
1. Abre el archivo: index.html
2. En tu navegador
3. ¡Listo! El mapa aparecerá automáticamente
```

### Opción 2: Con servidor local (Python)
```
1. Abre terminal en la carpeta del proyecto
2. Ejecuta: python server.py
3. Se abrirá automáticamente en http://localhost:8000
```

---

## 🗺️ Usando el Mapa

| Acción | Cómo Hacerlo |
|--------|------------|
| **Buscar** | Escribe en el campo "🔍 Buscar institución" |
| **Filtrar por País** | Selecciona en el dropdown "🌍 País" |
| **Filtrar por Tipo** | Selecciona en el dropdown "📚 Tipo" |
| **Ver Detalles** | Haz clic en un marcador o institución en la lista |
| **Navegar Mapa** | Rueda del ratón para zoom, arrastra para mover |

---

## 📝 Agregar Instituciones

### Método 1: Editar JSON (Recomendado)
1. Abre `data.json`
2. Agrega un nuevo objeto:
```json
{
  "id": 21,
  "nombre": "Mi Escuela",
  "ciudad": "Barcelona",
  "país": "España",
  "latitud": 41.3851,
  "longitud": 2.1734,
  "tipo": "Educación Primaria",
  "teléfono": "+34 93 456 7890",
  "email": "info@miescuela.es",
  "sitio_web": "https://www.miescuela.es"
}
```
3. Recarga la página

### Método 2: Panel Administrador
1. Ve a `admin.html`
2. Completa el formulario "➕ Agregar Institución"
3. Haz clic en "Agregar Institución"
4. Descarga los datos actualizados

---

## 📂 Estructura de Carpetas

```
Web escuelas UE/
├── index.html           ← ABRE ESTO PRIMERO
├── admin.html          ← Panel de administración
├── style.css           ← Estilos
├── script.js           ← Lógica del mapa
├── server.py           ← Servidor local opcional
├── data.json           ← Base de datos
├── config.json         ← Configuración
├── README.md           ← Documentación completa
└── QUICKSTART.md       ← Este archivo
```

---

## 🎨 Personalización Rápida

### Cambiar Colores
Edita `style.css` (busca `:root`):
```css
--primary-color: #3b82f6;      /* Azul */
--secondary-color: #10b981;    /* Verde */
```

### Agregar País
1. Edita `data.json`
2. Agrega instituciones con el código del país
3. La lista de países se genera automáticamente

---

## ⚙️ Requisitos Mínimos

- ✅ Navegador moderno (Chrome, Firefox, Edge, Safari)
- ✅ JavaScript habilitado
- ✅ Internet (para mapas)
- ✅ Nada más! No necesita instalación

---

## 🐛 Solucionar Problemas

| Problema | Solución |
|----------|----------|
| Mapa no aparece | Recarga con Ctrl+F5 |
| Instituciones no se muestran | Verifica que data.json esté en la misma carpeta |
| Error en consola | Abre F12 → Console para ver el error |
| Datos no guardan | Descarga usando admin.html |

---

## 📱 Características Principales

✅ Mapa interactivo con Leaflet
✅ Búsqueda instantánea
✅ Filtros por país y tipo
✅ Panel administrador
✅ Exportar a JSON/CSV
✅ Diseño responsivo
✅ 20+ instituciones de ejemplo
✅ 10 países europeos

---

## 🔗 Enlaces Útiles

- [OpenStreetMap](https://www.openstreetmap.org)
- [Leaflet.js](https://leafletjs.com)
- [Ver README completo](README.md)

---

## 💡 Consejos Útiles

1. **Obtener coordenadas**: Ve a Google Maps, haz clic en la ubicación y aparecen las coordenadas
2. **Múltiples búsquedas**: Usa filtros + búsqueda para resultados rápidos
3. **Backup de datos**: Descarga JSON regularmente desde admin.html
4. **Compartir mapa**: Solo comparte la carpeta con todos los archivos

---

**¿Preguntas?** Abre el `README.md` para documentación completa.

**¡Disfruta del mapa! 🗺️**
