# The Farmer Was Replace - Documentación Completa

## 📋 Índice
- [Descripción General](#descripción-general)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Módulos Principales](#módulos-principales)
- [Guía de Funciones](#guía-de-funciones)
- [Flujo de Ejecución](#flujo-de-ejecución)
- [Requisitos y Dependencias](#requisitos-y-dependencias)

---

## 🌾 Descripción General

**The Farmer Was Replace** es un sistema de automatización para granjas digitales que implementa un ciclo completo de plantación, cosecha y recolección de recursos. El proyecto utiliza Python para automatizar tareas repetitivas en la gestión de cultivos, incluyendo la plantación de diversos tipos de plantas, cosecha automática, riego inteligente y recolección de tesoros.

### Características Principales
- ✅ Automatización de plantación de múltiples tipos de cultivos
- ✅ Sistema de cosecha inteligente con replantación automática
- ✅ Riego automático basado en niveles de agua
- ✅ Generación de energía mediante girasoles
- ✅ Sistema de movimiento optimizado
- ✅ Exploración y recolección de tesoros
- ✅ Gestión de ordenamiento de recursos

---

## 📁 Estructura del Proyecto

```
The-Farmed-Was-Replace/
├── Main.py                    # Script principal - orquestador de todo el sistema
├── README.md                  # Documentación (este archivo)
│
├── Harvest_Alll/              # Módulo de cosecha
│   ├── all.py                 # Coordinador de todas las cosechas
│   ├── harvest_carrot.py      # Cosecha de zanahorias
│   ├── harvest_Hay.py         # Cosecha de heno
│   ├── harvest_tree.py        # Cosecha de árboles
│   └── water.py               # Sistema de riego
│
├── Plant_All/                 # Módulo de plantación
│   ├── Plant_All.py           # Coordinador de plantación
│   ├── Plant_carrot.py        # Plantación de zanahorias
│   ├── Plant_tree.py          # Plantación de árboles
│   ├── Move.py                # Movimiento automatizado
│   └── water.py               # Sistema de riego
│
└── Others/                    # Módulo de cultivos especiales y utilidades
    ├── Cactus.py              # Automatización de cactus con ordenamiento
    ├── Pumpkin.py             # Cultivo y cosecha de calabazas
    ├── sunflower.py           # Cultivo de girasoles para energía
    ├── Fertilizer.py          # Aplicación de fertilizante
    └── Treasure.py            # Exploración y recolección de tesoros
```

---

## 🔧 Módulos Principales

### 1. **Main.py** - Script Orquestador Principal
**Propósito:** Coordina todo el sistema de automatización de la granja.

**Flujo de Operación:**
```python
import sunflower
import Plant_all
import all
# Flujo Principal:
# 1. Cambiar a sombrero de árbol
# 2. Ciclo infinito:
#    - Llamar a PA() para plantar
#    - Si alcanza posición (31, 0), salir del ciclo de plantación
# 3. Si está en (0, 0):
#    - Verificar potencia (mín 1000)
#    - Si baja de 1000, generar energía con girasoles
#    - Ejecutar cosecha en cada fila del mapa
#    - Avanzar hacia el este para siguiente iteración
```

**Variables Clave:**
- `MP = 1000` - Umbral mínimo de potencia

---

### 2. **Harvest_Alll/** - Módulo de Cosecha

#### `all.py` - Coordinador de Cosecha
**Función:** `HA()`
- Coordina la ejecución de todas las funciones de cosecha
- Llama secuencialmente: carrot, hay, tree, water
- Propósito: Automatizar el ciclo completo de cosecha en una posición

#### `harvest_carrot.py` - Cosecha de Zanahorias
**Función:** `HC()`
```python
def HC():
    # Verifica si la entidad actual es una zanahoria cosechable
    # Si es verdadero: cosecha y replanta automáticamente
```

#### `harvest_Hay.py` - Cosecha de Heno
**Función:** `HH()`
```python
def HH():
    # Verifica si la entidad es pasto (grass)
    # Si es cosechable: solo cosecha (no replanta)
```

#### `harvest_tree.py` - Cosecha de Árboles
**Función:** `HT()`
```python
def HT():
    # Verifica si la entidad es un árbol
    # Si es cosechable: cosecha y replanta automáticamente
```

#### `water.py` (en Harvest_Alll) - Riego Automático
**Función:** `W()`
```python
def W():
    # Verifica nivel de agua
    # Si agua <= 75%: usa un ítem de agua
    # Previene deshidratación de cultivos
```

---

### 3. **Plant_All/** - Módulo de Plantación

#### `Plant_All.py` - Coordinador de Plantación
**Función:** `PA()`
- Coordina todas las funciones de plantación
- Secuencia: water → carrot → tree → move
- Propósito: Ciclo completo de plantación en cada iteración

#### `Plant_carrot.py` - Plantación de Zanahorias
**Función:** `PC()`
```python
# Patrón de plantación: columnas 0, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30
# Si ya hay zanahoria: mueve al este
# Si no: prepara, planta y avanza hacia el norte
```

#### `Plant_tree.py` - Plantación de Árboles
**Función:** `PT()`
```python
# Patrón de plantación: columnas 1, 4, 7, 10, 13, 16, 19, 22, 25, 28, 31
# Si existe árbol: mueve 2 veces al este
# Si no: planta y avanza hacia el norte
```

#### `Move.py` - Sistema de Movimiento
**Función:** `M()`
```python
def M():
    # Mueve al norte
    # Si está en frontera norte (y=0) y hay pasto: mueve al este
```

#### `water.py` (en Plant_All) - Riego
**Idéntica a la versión en Harvest_Alll**

---

### 4. **Others/** - Módulo de Cultivos Especiales

#### `Cactus.py` - Automatización de Cactus
**Variables:**
- `R = 22` - Número de filas
- `C = 22` - Número de columnas

**Funciones Principales:**

| Función | Propósito |
|---------|-----------|
| `PC()` | Planta cactus en toda la grilla |
| `MX(XT)` | Mueve a coordenada X específica |
| `MY(YT)` | Mueve a coordenada Y específica |
| `GO()` | Retorna al origen (0, 0) |
| `SR()` | Ordena una fila usando algoritmo bubble sort |
| `SAR()` | Ordena todas las filas |
| `SC()` | Ordena una columna |
| `SAC()` | Ordena todas las columnas |
| `SACa()` | Ordena todos los cactus (filas + columnas) |

**Algoritmo de Ordenamiento:** Bubble sort basado en mediciones (measure)

**Flujo Principal:**
```python
while True:
    PC()      # Planta cactus
    GO()      # Retorna al origen
    SACa()    # Ordena todos los cactus
    harvest() # Cosecha
```

#### `Pumpkin.py` - Cultivo de Calabazas
**Funciones:**

| Función | Propósito |
|---------|-----------|
| `P()` | Planta calabazas en la grilla con sombrero de calabaza |
| `P2()` | Segunda plantación (riego durante siembra) |
| `HP()` | Cosecha calabazas muertas y replanta; cosecha cuando todo está listo |

**Lógica Especial:**
- Replanta calabazas muertas automáticamente
- Solo cosecha cuando TODA la grilla está lista
- Control de potencia: mantiene mín 1000

#### `sunflower.py` - Generador de Energía
**Funciones:**

| Función | Propósito |
|---------|-----------|
| `P()` | Planta girasoles en grilla 10×10 |
| `HS()` | Cosecha girasoles con riego |
| `AS()` | Automatización completa: planta y cosecha hasta MaxP (10000) |

**Parámetro:** `MaxP = 10000` - Energía máxima objetivo

#### `Treasure.py` - Exploración y Recolección de Tesoros
**Algoritmo:** Búsqueda en profundidad (DFS)

**Funciones:**

| Función | Propósito |
|---------|-----------|
| `OD(D)` | Retorna dirección opuesta |
| `EO(D)` | Explora recursivamente en busca de tesoros |

**Flujo Principal:**
```python
while True:
    clear()
    plant(Entities.Bush)
    # Usa sustancia rara para acceder a mazos
    # Explora en todas las direcciones
    # Cosecha tesoros cuando los encuentra
```

#### `Fertilizer.py` - Aplicación de Fertilizante
**Función:** `F()`
```python
def F():
    # Si la entidad es un árbol
    # Aplica fertilizante para acelerar crecimiento
```

---

## 🔄 Flujo de Ejecución

### Ciclo Principal (Main.py)

```
INICIO
  │
  ├─→ Cambiar sombrero a Tree_Hat
  │
  ├─→ CICLO 1: Plantación Inicial
  │   │
  │   └─→ PA() → Planta zanahorias y árboles
  │         │
  │         └─→ Hasta alcanzar x=31, y=0
  │
  ├─→ CICLO 2: Cosecha y Generación de Energía (INFINITO)
  │   │
  │   ├─→ Verificar potencia
  │   │   └─→ Si < 1000: AS() (generar con girasoles)
  │   │
  │   ├─→ Para cada fila del mapa:
  │   │   └─→ Moverse norte
  │   │       └─→ HA() (cosechar todo)
  │   │
  │   └─→ Moverse al este para siguiente iteración
  │
  └─→ INFINITO
```

### Subproceso: Generación de Energía (sunflower.AS())

```
AS() INICIA
  │
  ├─→ P() - Planta grilla 10×10 de girasoles
  │
  ├─→ CICLO: Cosecha hasta MaxP (10000)
  │   │
  │   └─→ HS() - Cosecha y replanta girasoles
  │         con riego automático
  │
  └─→ Retorna cuando potencia > 10000
```

---

## 📊 Matriz de Responsabilidades

| Módulo | Responsabilidad | Tipo |
|--------|-----------------|------|
| **Main.py** | Orquestación general | Control Principal |
| **Harvest_Alll/** | Cosecha de cultivos básicos | Automatización |
| **Plant_All/** | Plantación con patrón | Automatización |
| **Cactus.py** | Cultivo + ordenamiento | Especializado |
| **Pumpkin.py** | Calabazas + riego | Especializado |
| **sunflower.py** | Energía + reabastecimiento | Recurso |
| **Treasure.py** | Exploración + recolección | Búsqueda |
| **Fertilizer.py** | Mejora de cultivos | Utilidad |

---

## 🎯 Casos de Uso

### Caso 1: Automatización Básica de Granja
```
Objetivo: Mantener granja productiva continuamente
Procedimiento:
  1. Main.py inicia la plantación
  2. Ciclo de cosecha automática
  3. Control de energía mediante girasoles
  4. Riego automático cuando se necesita
```

### Caso 2: Cultivo Especializado de Cactus
```
Objetivo: Cultivar y ordenar cactus eficientemente
Procedimiento:
  1. Cactus.py planta en grilla
  2. Aplica bubble sort en filas y columnas
  3. Cosecha cuando está completamente ordenado
```

### Caso 3: Búsqueda de Tesoros
```
Objetivo: Recolectar todos los tesoros disponibles
Procedimiento:
  1. Treasure.py busca en laberintos
  2. Usa DFS para exploración exhaustiva
  3. Cosecha tesoros encontrados
```

---

## 🔧 Requisitos y Dependencias

### Requisitos del Sistema
- **Lenguaje:** Python 3.6+
- **Dependencias Externas:** Ninguna (usa API de juego integrada)
- **Entorno:** Sistema de automatización agrícola digital compatible

### Funciones Base Utilizadas (API del Juego)

#### Movimiento
- `move(direction)` - Mueve en dirección especificada
- `get_pos_x()` - Obtiene posición X actual
- `get_pos_y()` - Obtiene posición Y actual

#### Cultivos
- `plant(entity_type)` - Planta una entidad
- `harvest()` - Cosecha entidad actual
- `can_harvest()` - Verifica si se puede cosechar
- `get_entity_type()` - Obtiene tipo de entidad actual
- `till()` - Prepara terreno para plantar

#### Recursos
- `use_item(item_type, quantity)` - Usa ítem
- `num_items(item_type)` - Cuenta ítems disponibles
- `get_water()` - Obtiene porcentaje de agua
- `measure()` - Mide valor actual
- `measure(direction)` - Mide en dirección

#### Estado
- `clear()` - Limpia terreno
- `change_hat(hat_type)` - Cambia sombrero (herramienta)
- `get_world_size()` - Obtiene tamaño del mundo
- `set_world_size(size)` - Establece tamaño del mundo
- `swap(direction)` - Intercambia con entidad adyacente
- `get_unlocked(unlock_type)` - Verifica desbloqueos

---

## 📈 Optimizaciones y Mejores Prácticas

### Patrones Implementados
1. **Modularización:** Funciones separadas por responsabilidad
2. **Reutilización:** Funciones water.py en múltiples módulos
3. **Automatización:** Ciclos infinitos para procesos continuos
4. **Control de Recursos:** Verificación de potencia y agua
5. **Algoritmos Eficientes:** Bubble sort para ordenamiento

### Mejoras Sugeridas
1. Crear función común para `MX()` y `MY()` en Plant_All
2. Unificar lógica de cosecha en clase base
3. Implementar logging para rastreo de ejecución
4. Añadir validaciones de estado
5. Documentar constantes mágicas en configuración global

---

## 🚀 Cómo Utilizar

### Ejecución Principal
```bash
python Main.py
```
Inicia el ciclo completo de automatización de granja.

### Ejecución Modular
```bash
python Others/Cactus.py      # Solo cultivo de cactus
python Others/sunflower.py   # Solo generación de energía
python Others/Treasure.py    # Solo búsqueda de tesoros
```

### Parámetros Configurables
Editar en archivos correspondientes:
- `MP = 1000` en Main.py (potencia mínima)
- `MaxP = 10000` en sunflower.py (potencia máxima)
- `R, C = 22, 22` en Cactus.py (dimensiones)
- `set_world_size(10)` en sunflower.py (tamaño de mundo)

---

## 📝 Convenciones de Código

### Abreviaturas Utilizadas
| Abreviatura | Significado |
|------------|------------|
| HA() | Harvest All |
| HC() | Harvest Carrot |
| HH() | Harvest Hay |
| HT() | Harvest Tree |
| PA() | Plant All |
| PC() | Plant Carrot |
| PT() | Plant Tree |
| W() | Water |
| M() | Move |
| AS() | All Sunflower |
| HS() | Harvest Sunflower |
| P() | Plant |
| HP() | Harvest Pumpkin |
| OD() | Opposite Direction |
| EO() | Explore Option |
| MX() | Move X |
| MY() | Move Y |
| GO() | Go Origin |
| SR() | Sort Row |
| SAR() | Sort All Rows |
| SC() | Sort Column |
| SAC() | Sort All Columns |

---

## 🔍 Troubleshooting

| Problema | Causa Probable | Solución |
|----------|----------------|----------|
| Potencia baja | Consumo > generación | Aumentar MP o mejorar sunflowers |
| Cultivos no crecen | Agua baja | Verificar función W() |
| Exploración lenta | Mundo grande | Optimizar parámetros de búsqueda |
| Errores de posición | Límites del mapa | Verificar get_world_size() |

---

## 📞 Información del Proyecto

- **Nombre:** The Farmer Was Replace
- **Versión:** 1.0
- **Autor:** lveryfast
- **Rama Principal:** main
- **Tipo:** Sistema de automatización agrícola

---

**Última actualización:** 5 de diciembre de 2025
**Estado:** Documentación Completa ✅
