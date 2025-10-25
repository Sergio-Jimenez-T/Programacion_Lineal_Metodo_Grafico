# Programación Lineal - Método Gráfico (Flask)

## Descripción

Aplicación web desarrollada en Flask para resolver problemas de programación lineal mediante el método gráfico. La aplicación permite maximizar o minimizar una función objetivo sujeta a restricciones lineales, visualizando gráficamente la región factible y el punto óptimo.

## Características

- **✨ Actualización en tiempo real**: La gráfica se actualiza automáticamente mientras editas el problema (con debouncing de 800ms)
- **🎨 Diseño moderno**: Interfaz atractiva con gradientes, animaciones y efectos de transición suaves
- **📊 Layout de dos columnas**: Formulario a la izquierda (sticky), resultados y gráfica a la derecha
- **🔄 Parseo flexible**: Soporta múltiples formatos de entrada para funciones objetivo y restricciones (x/y, x1/x2, etc.)
- **📈 Método gráfico**: Calcula la región factible, encuentra todos los vértices y determina el punto óptimo
- **🎯 Visualización dinámica**: 
  - Gráficas que se adaptan automáticamente al tamaño de los datos
  - Restricciones como líneas de colores
  - Región factible sombreada (ConvexHull)
  - Punto óptimo marcado claramente
- **📋 Reporte detallado**: 
  - Tabla interactiva con puntos candidatos
  - Resaltado del punto óptimo
  - Cards organizadas por sección
  - Formato visual mejorado
- **📄 Descarga PDF**: Permite descargar el reporte completo en formato PDF profesional con:
  - Gráfica del método incluida
  - Tablas formateadas con colores
  - Resaltado del punto óptimo
  - Fecha y hora de generación
- **📱 Responsive**: Diseño adaptable para móviles y tablets
- **⚡ Control manual**: Switch para activar/desactivar actualización automática

## Tecnologías

### Backend
- Flask 3.1.2
- NumPy 2.3.4 (cálculo numérico y álgebra lineal)
- Matplotlib 3.10.7 (generación de gráficas)
- SciPy 1.16.2 (ConvexHull para región factible)
- ReportLab 4.4.4 (generación de reportes en PDF)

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

- **2025-10-25 (v2.1)**: Generación de reportes en PDF
  - **Reportes en PDF profesionales**: Generación de PDFs con ReportLab incluyendo gráfica
  - **Formato mejorado**: Tablas con colores, resaltado del óptimo, fecha y hora
  - **Auto-update activado**: La actualización automática está habilitada por defecto
  - **Diseño coherente**: Uso de los mismos colores del tema en el PDF

- **2025-10-25 (v2.0)**: Mejoras mayores en UX/UI
  - **Actualización en tiempo real**: La gráfica se regenera automáticamente al editar
  - **Nuevo diseño moderno**: Layout de dos columnas con efectos visuales atractivos
  - **Animaciones suaves**: Transiciones y efectos hover en todos los elementos
  - **Mejor presentación de resultados**: Tabla con resaltado del óptimo, cards organizadas
  - **Cálculo dinámico de límites**: Los ejes de la gráfica se ajustan automáticamente
  - **Debouncing inteligente**: Evita peticiones excesivas al servidor (800ms)
  - **Responsive mejorado**: Diseño adaptable para todos los dispositivos

- **2025-10-25 (v1.0)**: Conversión de aplicación Tkinter a Flask web
  - Adaptación de la lógica de parseo y cálculo
  - Creación de interfaz web con Bootstrap
  - Implementación de generación de gráficas como imágenes base64
  - Sistema de descarga de reportes en formato .txt
