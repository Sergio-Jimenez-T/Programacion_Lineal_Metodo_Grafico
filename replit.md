# Programación Lineal - Método Gráfico (Flask)

## Descripción

Aplicación web desarrollada en Flask para resolver problemas de programación lineal mediante el método gráfico. La aplicación permite maximizar o minimizar una función objetivo sujeta a restricciones lineales, visualizando gráficamente la región factible y el punto óptimo.

## Características

- **Parseo flexible**: Soporta múltiples formatos de entrada para funciones objetivo y restricciones (x/y, x1/x2, etc.)
- **Método gráfico**: Calcula la región factible, encuentra todos los vértices y determina el punto óptimo
- **Visualización**: Genera gráficas interactivas mostrando:
  - Restricciones como líneas
  - Región factible sombreada (ConvexHull)
  - Punto óptimo marcado
- **Reporte detallado**: Muestra función objetivo, restricciones, puntos candidatos y solución óptima
- **Descarga**: Permite descargar el reporte en formato .txt
- **Interfaz moderna**: Diseño responsivo con Bootstrap 5

## Tecnologías

### Backend
- Flask 3.1.2
- NumPy 2.3.4 (cálculo numérico y álgebra lineal)
- Matplotlib 3.10.7 (generación de gráficas)
- SciPy 1.16.2 (ConvexHull para región factible)

### Frontend
- Bootstrap 5.3.0
- Vanilla JavaScript
- HTML5/CSS3

## Estructura del Proyecto

```
.
├── app.py                  # Aplicación Flask principal
├── templates/
│   ├── base.html          # Template base con Bootstrap
│   └── index.html         # Página principal con formulario
├── static/
│   └── css/
│       └── style.css      # Estilos personalizados
├── .gitignore             # Archivos ignorados por Git
└── replit.md              # Este archivo
```

## Uso

### Formato de entrada

**Función objetivo:**
- Ejemplos: `3x + 5y`, `2x + 4y`, `x + y`
- Soporta coeficientes decimales y negativos

**Restricciones:**
- Separar cada restricción con punto y coma (;)
- Ejemplos: `2x + 1y <= 18; 2x + 3y <= 42; 3x + 1y <= 24`
- Soporta: `<=`, `>=`, `=` (o símbolos Unicode `≤`, `≥`)

### Ejemplo

**Maximizar:** Z = 3x + 5y

**Sujeto a:**
- 2x + 1y ≤ 18
- 2x + 3y ≤ 42
- 3x + 1y ≤ 24
- x, y ≥ 0 (implícito)

## Algoritmo

1. **Parseo**: Extrae coeficientes de la función objetivo y restricciones
2. **Cálculo de intersecciones**: Encuentra todos los puntos de intersección entre restricciones
3. **Filtrado**: Determina qué puntos están en la región factible
4. **Optimización**: Evalúa la función objetivo en todos los vértices factibles
5. **Visualización**: Genera la gráfica con Matplotlib y la convierte a base64

## Notas

- La aplicación usa el método gráfico, limitado a problemas con 2 variables
- Las variables son siempre no-negativas (x ≥ 0, y ≥ 0)
- Matplotlib se configura con backend 'Agg' para generación de imágenes sin interfaz gráfica
- La aplicación está configurada para correr en puerto 5000

## Cambios Recientes

- **2025-10-25**: Conversión de aplicación Tkinter a Flask web
  - Adaptación de la lógica de parseo y cálculo
  - Creación de interfaz web con Bootstrap
  - Implementación de generación de gráficas como imágenes base64
  - Sistema de descarga de reportes en formato .txt
