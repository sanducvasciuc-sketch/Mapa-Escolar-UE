// Variables globales
let map;
let markers = [];
let institutionData = [];
let filteredData = [];
let markerLayer = L.layerGroup();

// Colores por tipo de institución
const typeColors = {
    'Educación Infantil': '#ef4444',
    'Educación Primaria': '#f97316',
    'Educación Secundaria': '#3b82f6',
    'Universidad': '#8b5cf6',
    'Centro Especial': '#10b981'
};

// Inicializar la aplicación
document.addEventListener('DOMContentLoaded', async () => {
    // Cargar datos
    await loadData();
    
    // Inicializar mapa
    initializeMap();
    
    // Cargar instituciones en el mapa
    loadInstitutions();
    
    // Configurar event listeners
    setupEventListeners();
    
    // Llenar filtros
    populateFilters();
});

// Cargar datos desde JSON
async function loadData() {
    try {
        const response = await fetch('data.json');
        if (!response.ok) throw new Error('Error al cargar datos');
        const data = await response.json();
        institutionData = data.instituciones;
        filteredData = [...institutionData];
    } catch (error) {
        console.error('Error:', error);
        showNotification('Error al cargar los datos', 'error');
    }
}

// Inicializar mapa con Leaflet
function initializeMap() {
    // Coordenadas centrales de Europa
    const centerLat = 54.5;
    const centerLng = 10;
    const zoomLevel = 4;

    // Crear mapa
    map = L.map('map').setView([centerLat, centerLng], zoomLevel);

    // Agregar capa base de tiles
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
        attribution: '© OpenStreetMap contributors',
        maxZoom: 19,
        minZoom: 2
    }).addTo(map);

    // Agregar layer de marcadores
    markerLayer.addTo(map);
}

// Cargar instituciones en el mapa
function loadInstitutions() {
    // Limpiar marcadores anteriores
    markerLayer.clearLayers();
    markers = [];

    filteredData.forEach((institution) => {
        const color = typeColors[institution.tipo] || '#3b82f6';

        // Crear icono personalizado
        const icon = L.icon({
            iconUrl: `data:image/svg+xml;base64,${btoa(`
                <svg xmlns="http://www.w3.org/2000/svg" width="32" height="40" viewBox="0 0 32 40">
                    <path d="M16 0C8.27 0 2 6.27 2 14c0 10 14 26 14 26s14-16 14-26c0-7.73-6.27-14-14-14z" fill="${color}"/>
                    <circle cx="16" cy="14" r="6" fill="white"/>
                </svg>
            `)}`,
            iconSize: [32, 40],
            iconAnchor: [16, 40],
            popupAnchor: [0, -40]
        });

        // Crear marcador
        const marker = L.marker(
            [institution.latitud, institution.longitud],
            { icon: icon, title: institution.nombre }
        );

        // Crear contenido del popup
        const popupContent = `
            <div style="width: 250px;">
                <h4 style="margin: 0 0 8px 0; color: #1f2937;">${institution.nombre}</h4>
                <p style="margin: 4px 0; font-size: 0.9rem;"><strong>Ciudad:</strong> ${institution.ciudad}</p>
                <p style="margin: 4px 0; font-size: 0.9rem;"><strong>País:</strong> ${institution.país}</p>
                <div style="margin: 8px 0;">
                    <span class="type-badge" style="display: inline-block; background-color: ${color}; color: white; padding: 4px 8px; border-radius: 4px; font-size: 0.8rem; font-weight: 600;">
                        ${institution.tipo}
                    </span>
                </div>
                <p style="margin: 4px 0; font-size: 0.9rem;"><strong>Teléfono:</strong> ${institution.teléfono}</p>
                <p style="margin: 4px 0; font-size: 0.9rem;"><strong>Email:</strong> <a href="mailto:${institution.email}" style="color: #3b82f6;">${institution.email}</a></p>
                <p style="margin: 4px 0; font-size: 0.9rem;"><strong>Web:</strong> <a href="${institution.sitio_web}" target="_blank" style="color: #3b82f6;">Visitar sitio</a></p>
            </div>
        `;

        marker.bindPopup(popupContent);

        // Agregar evento click para marcar en lista
        marker.on('click', () => {
            highlightInList(institution.id);
            marker.openPopup();
        });

        markerLayer.addLayer(marker);
        markers.push({ marker, institution });
    });

    // Actualizar contador
    updateResultCount();
    
    // Actualizar lista de instituciones
    updateInstitutionsList();
}

// Configurar event listeners
function setupEventListeners() {
    const searchInput = document.getElementById('search');
    const countryFilter = document.getElementById('country-filter');
    const typeFilter = document.getElementById('type-filter');

    searchInput.addEventListener('input', debounce(filterInstitutions, 300));
    countryFilter.addEventListener('change', filterInstitutions);
    typeFilter.addEventListener('change', filterInstitutions);
}

// Función debounce para búsqueda
function debounce(func, delay) {
    let timeoutId;
    return function (...args) {
        clearTimeout(timeoutId);
        timeoutId = setTimeout(() => func(...args), delay);
    };
}

// Filtrar instituciones
function filterInstitutions() {
    const searchTerm = document.getElementById('search').value.toLowerCase();
    const countryFilter = document.getElementById('country-filter').value;
    const typeFilter = document.getElementById('type-filter').value;

    filteredData = institutionData.filter((institution) => {
        const matchesSearch =
            institution.nombre.toLowerCase().includes(searchTerm) ||
            institution.ciudad.toLowerCase().includes(searchTerm) ||
            institution.país.toLowerCase().includes(searchTerm);

        const matchesCountry = countryFilter === '' || institution.país === countryFilter;
        const matchesType = typeFilter === '' || institution.tipo === typeFilter;

        return matchesSearch && matchesCountry && matchesType;
    });

    loadInstitutions();
}

// Llenar los filtros con datos únicos
function populateFilters() {
    const countryFilter = document.getElementById('country-filter');
    const countries = [...new Set(institutionData.map((i) => i.país))].sort();

    countries.forEach((country) => {
        const option = document.createElement('option');
        option.value = country;
        option.textContent = country;
        countryFilter.appendChild(option);
    });
}

// Actualizar contador de resultados
function updateResultCount() {
    const countElement = document.getElementById('result-count');
    countElement.textContent = `${filteredData.length} ${filteredData.length === 1 ? 'institución encontrada' : 'instituciones encontradas'}`;
}

// Actualizar lista de instituciones
function updateInstitutionsList() {
    const listContainer = document.getElementById('institutions-list');
    listContainer.innerHTML = '';

    if (filteredData.length === 0) {
        listContainer.innerHTML = '<div class="no-results">No se encontraron instituciones</div>';
        return;
    }

    filteredData.forEach((institution) => {
        const color = typeColors[institution.tipo] || '#3b82f6';
        const item = document.createElement('div');
        item.className = 'institution-item';
        item.id = `list-item-${institution.id}`;
        item.innerHTML = `
            <h4>${institution.nombre}</h4>
            <div class="institution-city">${institution.ciudad}, ${institution.país}</div>
            <span class="institution-type" style="background-color: ${color};">${institution.tipo}</span>
        `;

        item.addEventListener('click', () => {
            highlightInList(institution.id);
            // Encontrar y hacer click al marcador
            const markerData = markers.find((m) => m.institution.id === institution.id);
            if (markerData) {
                map.setView(
                    [markerData.institution.latitud, markerData.institution.longitud],
                    15
                );
                markerData.marker.openPopup();
            }
        });

        listContainer.appendChild(item);
    });
}

// Destacar institución en la lista
function highlightInList(institutionId) {
    // Remover clase active de todos
    document.querySelectorAll('.institution-item').forEach((item) => {
        item.classList.remove('active');
    });

    // Agregar clase active al item seleccionado
    const item = document.getElementById(`list-item-${institutionId}`);
    if (item) {
        item.classList.add('active');
        item.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
}

// Mostrar notificaciones
function showNotification(message, type = 'info') {
    console.log(`[${type.toUpperCase()}] ${message}`);
}

// Función para exportar datos (opcional)
function exportToCSV() {
    let csv = 'Nombre,Ciudad,País,Tipo,Teléfono,Email,Web\n';
    
    filteredData.forEach((inst) => {
        csv += `"${inst.nombre}","${inst.ciudad}","${inst.país}","${inst.tipo}","${inst.teléfono}","${inst.email}","${inst.sitio_web}"\n`;
    });

    const blob = new Blob([csv], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = 'instituciones.csv';
    a.click();
    window.URL.revokeObjectURL(url);
}

// Exportar función para uso desde HTML
window.exportToCSV = exportToCSV;
