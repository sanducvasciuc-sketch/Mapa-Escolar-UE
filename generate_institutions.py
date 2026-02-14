#!/usr/bin/env python3
"""
================================================================================
Generador de Instituciones Educativas para el Mapa de la UE
================================================================================

Este script genera instituciones educativas ficticias para poblar la base de datos.
Útil para pruebas y demostraciones.

USO:
    python generate_institutions.py

OPCIONES:
    --count 50          Genera 50 instituciones
    --output data.json  Guarda en data.json
    --append            Agrega a instituciones existentes
"""

import json
import random
import argparse
from datetime import datetime

# Datos de países europeos con ciudades y coordenadas
DATA_EUROPE = {
    "España": {
        "ciudades": [
            ("Madrid", 40.4168, -3.7038),
            ("Barcelona", 41.3851, 2.1734),
            ("Valencia", 39.4699, -0.3763),
            ("Sevilla", 37.3886, -5.9823),
            ("Bilbao", 43.2632, -2.9349),
        ]
    },
    "Francia": {
        "ciudades": [
            ("París", 48.8566, 2.3522),
            ("Lyon", 45.7640, 4.8357),
            ("Marsella", 43.2965, 5.3698),
            ("Toulouse", 43.6047, 1.4442),
        ]
    },
    "Alemania": {
        "ciudades": [
            ("Berlín", 52.5200, 13.4050),
            ("Múnich", 48.1351, 11.5820),
            ("Colonia", 50.9375, 6.9603),
            ("Fráncfort", 50.1109, 8.6821),
        ]
    },
    "Italia": {
        "ciudades": [
            ("Roma", 41.9028, 12.4964),
            ("Milán", 45.4642, 9.1900),
            ("Nápoles", 40.8518, 14.2681),
            ("Turín", 45.0705, 7.6872),
        ]
    },
    "Países Bajos": {
        "ciudades": [
            ("Ámsterdam", 52.3676, 4.9041),
            ("Róterdam", 51.9225, 4.4792),
            ("La Haya", 52.0705, 4.3007),
            ("Utrecht", 52.0908, 5.1266),
        ]
    },
    "Portugal": {
        "ciudades": [
            ("Lisboa", 38.7223, -9.1393),
            ("Oporto", 41.1579, -8.6291),
            ("Covilhã", 40.2833, -7.5000),
        ]
    },
    "Polonia": {
        "ciudades": [
            ("Varsovia", 52.2297, 21.0122),
            ("Cracovia", 50.0647, 19.9450),
            ("Wroclaw", 51.1079, 17.0385),
            ("Poznan", 52.4064, 16.9252),
        ]
    },
    "Austria": {
        "ciudades": [
            ("Viena", 48.2082, 16.3738),
            ("Graz", 47.0707, 15.4395),
            ("Linz", 48.3060, 14.2862),
        ]
    },
    "Suecia": {
        "ciudades": [
            ("Estocolmo", 59.3293, 18.0686),
            ("Gotemburgo", 57.7089, 11.9746),
            ("Malmö", 55.6050, 12.9944),
        ]
    },
    "Dinamarca": {
        "ciudades": [
            ("Copenhague", 55.6761, 12.5683),
            ("Aarrhus", 56.1629, 10.2039),
            ("Odense", 55.4037, 10.3875),
        ]
    },
}

INSTITUTION_TYPES = [
    "Educación Infantil",
    "Educación Primaria",
    "Educación Secundaria",
    "Universidad",
    "Centro Especial"
]

INSTITUTION_NAMES_TEMPLATES = {
    "Educación Infantil": [
        "Guardería {ciudad}",
        "Escuela Infantil {ciudad}",
        "Jardín de Infantes {ciudad}",
        "Preescolar {ciudad}",
        "Centro de Educación Infantil {ciudad}",
    ],
    "Educación Primaria": [
        "Colegio {ciudad}",
        "Escuela Primaria {ciudad}",
        "Centro Educativo {ciudad}",
        "Instituto Primario {ciudad}",
        "Colegio Público {ciudad}",
    ],
    "Educación Secundaria": [
        "Instituto {ciudad}",
        "Colegio Secundario {ciudad}",
        "Centro de Educación Secundaria {ciudad}",
        "Gymnasium {ciudad}",
        "Liceo {ciudad}",
    ],
    "Universidad": [
        "Universidad de {ciudad}",
        "Facultad de {ciudad}",
        "Campus {ciudad}",
        "Instituto Técnico {ciudad}",
        "Academia Superior {ciudad}",
    ],
    "Centro Especial": [
        "Centro de Educación Especial {ciudad}",
        "Escuela Inclusiva {ciudad}",
        "Centro de Atención {ciudad}",
        "Instituto Especializado {ciudad}",
        "Aula {ciudad}",
    ]
}

def generate_institution(inst_id, país, ciudad, lat, lon):
    """Genera una institución aleatoria"""
    inst_type = random.choice(INSTITUTION_TYPES)
    template = random.choice(INSTITUTION_NAMES_TEMPLATES[inst_type])
    nombre = template.format(ciudad=ciudad)
    
    # Agregar variación a las coordenadas
    lat_var = lat + random.uniform(-0.05, 0.05)
    lon_var = lon + random.uniform(-0.05, 0.05)
    
    return {
        "id": inst_id,
        "nombre": nombre,
        "ciudad": ciudad,
        "país": país,
        "latitud": round(lat_var, 4),
        "longitud": round(lon_var, 4),
        "tipo": inst_type,
        "teléfono": f"+{random.randint(30, 47)} {random.randint(1, 99)} {random.randint(1000, 9999)} {random.randint(1000, 9999)}",
        "email": f"info@{nombre.lower().replace(' ', '')}.es",
        "sitio_web": f"https://www.{nombre.lower().replace(' ', '')}.es"
    }

def generate_institutions(count=100):
    """Genera múltiples instituciones"""
    instituciones = []
    inst_id = 1
    
    for país, datos in DATA_EUROPE.items():
        for _ in range(count // len(DATA_EUROPE)):
            ciudad, lat, lon = random.choice(datos["ciudades"])
            inst = generate_institution(inst_id, país, ciudad, lat, lon)
            instituciones.append(inst)
            inst_id += 1
            
            if len(instituciones) >= count:
                break
        if len(instituciones) >= count:
            break
    
    return instituciones[:count]

def main():
    parser = argparse.ArgumentParser(
        description="Generador de instituciones educativas para el mapa UE"
    )
    parser.add_argument("--count", type=int, default=100,
                       help="Número de instituciones a generar (default: 100)")
    parser.add_argument("--output", default="data_generated.json",
                       help="Archivo de salida (default: data_generated.json)")
    parser.add_argument("--append", action="store_true",
                       help="Agregar a instituciones existentes")
    
    args = parser.parse_args()
    
    print("=" * 70)
    print("🏫 Generador de Instituciones Educativas UE")
    print("=" * 70)
    print(f"\n📊 Generando {args.count} instituciones...")
    
    # Generar instituciones
    new_institutions = generate_institutions(args.count)
    
    # Cargar existentes si es necesario
    all_institutions = new_institutions
    if args.append:
        try:
            with open("data.json", "r", encoding="utf-8") as f:
                data = json.load(f)
                existing = data.get("instituciones", [])
                max_id = max([i["id"] for i in existing]) if existing else 0
                # Actualizar IDs
                for i, inst in enumerate(new_institutions):
                    inst["id"] = max_id + i + 1
                all_institutions = existing + new_institutions
                print(f"✓ Se agregaron {len(new_institutions)} nuevas instituciones")
                print(f"  Total ahora: {len(all_institutions)}")
        except FileNotFoundError:
            print("⚠  data.json no encontrado, creando nuevo archivo")
    
    # Guardar
    output_data = {"instituciones": all_institutions}
    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(output_data, f, ensure_ascii=False, indent=2)
    
    print(f"\n✓ Archivo guardado: {args.output}")
    print(f"✓ Total de instituciones: {len(all_institutions)}")
    
    # Estadísticas
    countries = set(i["país"] for i in all_institutions)
    types = set(i["tipo"] for i in all_institutions)
    print(f"\n📈 Estadísticas:")
    print(f"  • Países: {len(countries)}")
    print(f"  • Tipos: {len(types)}")
    print(f"  • Promedio por país: {len(all_institutions) / len(countries):.1f}")
    
    print("\n" + "=" * 70)
    print("¡Datos generados exitosamente!")
    print("=" * 70)

if __name__ == "__main__":
    main()
