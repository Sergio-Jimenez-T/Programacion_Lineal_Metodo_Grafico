import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from flask import Flask, render_template, request, jsonify, send_file
import re
import io
import base64
from scipy.spatial import ConvexHull

app = Flask(__name__)
app.secret_key = 'programacion_lineal_secret_key'

def parsear_funcion_objetivo(fo_str):
    """
    Parsea una cadena de función objetivo (ej: "3x + 2y" o "x + 2y")
    Devuelve los coeficientes (c1, c2)
    """
    fo_str = fo_str.replace(' ', '').replace('*', '')
    matches = re.findall(r'([+-]?\d*\.?\d*)\s*(x\d*|y\d*)', fo_str, re.IGNORECASE)
    if not matches:
        raise ValueError("No se pudo interpretar la función objetivo.")
    coef = {'x': 0.0, 'y': 0.0}
    for c, v in matches:
        if c in ('', '+', '-'):
            c = (c + '1') if c else '1'
        c = float(c)
        if v.lower().startswith('x'):
            coef['x'] += c
        elif v.lower().startswith('y'):
            coef['y'] += c
    return coef['x'], coef['y']

def parsear_restriccion(restr):
    """
    Parsea una restricción (ej: "2x + 3y <= 18")
    Devuelve (a1, a2, signo, b)
    Soporta <=, >=, ≤, ≥, =
    """
    restr = restr.replace(' ', '').replace('*', '')
    m = re.match(r'(.+?)(<=|>=|≤|≥|=)(.+)', restr)
    if not m:
        raise ValueError("Restricción con formato incorrecto o sin signo: " + restr)
    lhs, signo, rhs = m.groups()
    matches = re.findall(r'([+-]?\d*\.?\d*)\s*(x\d*|y\d*)', lhs, re.IGNORECASE)
    a1 = a2 = 0.0
    for c, v in matches:
        if c in ('', '+', '-'):
            c = (c + '1') if c else '1'
        c = float(c)
        if v.lower().startswith('x'):
            a1 += c
        elif v.lower().startswith('y'):
            a2 += c
    try:
        b = float(rhs)
    except ValueError:
        raise ValueError("Lado derecho de la restricción no es numérico: " + rhs)
    if signo in ['<=', '≤']:
        signo = '≤'
    elif signo in ['>=', '≥']:
        signo = '≥'
    elif signo == '=':
        signo = '='
    else:
        raise ValueError("Signo de restricción no reconocido: " + signo)
    return a1, a2, signo, b

def resolver_programacion_lineal(tipo, funcion_objetivo, restricciones):
    """
    Resuelve el problema de programación lineal usando el método gráfico
    Devuelve un diccionario con los resultados y la gráfica en base64
    """
    try:
        c1, c2 = parsear_funcion_objetivo(funcion_objetivo)
    except Exception as e:
        return {'error': f"Función objetivo inválida: {e}"}

    lineas = []
    for r in restricciones.split(';'):
        if r.strip():
            try:
                a1, a2, signo, b = parsear_restriccion(r.strip())
                lineas.append((a1, a2, signo, b))
            except Exception as e:
                return {'error': f"Restricción inválida: {e}"}

    puntos = []
    for i in range(len(lineas)):
        for j in range(i + 1, len(lineas)):
            a1, a2, _, b1 = lineas[i]
            a3, a4, _, b2 = lineas[j]
            A = np.array([[a1, a2], [a3, a4]])
            B = np.array([b1, b2])
            if np.linalg.det(A) != 0:
                x_sol, y_sol = np.linalg.solve(A, B)
                if x_sol >= -1e-6 and y_sol >= -1e-6:
                    puntos.append((x_sol, y_sol))

    puntos.append((0, 0))
    for (a1, a2, _, b) in lineas:
        if a1 != 0:
            puntos.append((b / a1, 0))
        if a2 != 0:
            puntos.append((0, b / a2))

    factibles = []
    for (xv, yv) in puntos:
        cumple = True
        for (a1, a2, signo, b) in lineas:
            val = a1 * xv + a2 * yv
            if signo == '≤' and val > b + 1e-6:
                cumple = False
                break
            if signo == '≥' and val < b - 1e-6:
                cumple = False
                break
            if signo == '=' and abs(val - b) > 1e-6:
                cumple = False
                break
        if cumple and xv >= -1e-6 and yv >= -1e-6:
            factibles.append((xv, yv))

    if not factibles:
        return {'error': "No hay región factible."}

    z_vals = [c1 * xv + c2 * yv for xv, yv in factibles]

    if tipo.lower() in ('max', 'maximizar', 'maximice', 'maximización'):
        opt_idx = int(np.argmax(z_vals))
    else:
        opt_idx = int(np.argmin(z_vals))

    x_opt, y_opt = factibles[opt_idx]
    z_opt = z_vals[opt_idx]

    max_x = max([p[0] for p in factibles] + [p[0] for p in puntos if p[0] >= 0])
    max_y = max([p[1] for p in factibles] + [p[1] for p in puntos if p[1] >= 0])
    
    x_limit = max(max_x * 1.2, 10)
    y_limit = max(max_y * 1.2, 10)
    
    x = np.linspace(0, x_limit, 400)
    fig, ax = plt.subplots(figsize=(10, 8))

    for (a1, a2, signo, b) in lineas:
        if a2 != 0:
            y = (b - a1 * x) / a2
        else:
            y = np.full_like(x, b / a1 if a1 != 0 else np.nan)
        ax.plot(x, y, label=f'{a1}x + {a2}y {signo} {b}', linewidth=2)

    if factibles:
        try:
            hull = ConvexHull(factibles)
            hull_points = [factibles[i] for i in hull.vertices]
            fx, fy = zip(*hull_points)
            ax.fill(fx, fy, alpha=0.3, color='lightgreen', label='Región factible')
        except Exception:
            fx, fy = zip(*factibles)
            ax.plot(fx, fy, 'o', color='lightgreen')

        ax.plot(x_opt, y_opt, 'ro', markersize=12, label=f'Óptimo ({x_opt:.2f}, {y_opt:.2f})')
        
        offset_x = x_limit * 0.02
        offset_y = y_limit * 0.02
        ax.text(x_opt + offset_x, y_opt + offset_y, f'Z = {z_opt:.2f}', 
                color='red', fontsize=12, fontweight='bold')

    ax.set_xlim(0, x_limit)
    ax.set_ylim(0, y_limit)
    ax.set_xlabel('x', fontsize=12)
    ax.set_ylabel('y', fontsize=12)
    ax.legend(fontsize=10)
    titulo = f'Método gráfico - {"Maximización" if tipo.lower().startswith("max") else "Minimización"}'
    ax.set_title(titulo, fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=100, bbox_inches='tight')
    buf.seek(0)
    img_base64 = base64.b64encode(buf.read()).decode('utf-8')
    plt.close(fig)

    puntos_candidatos = []
    for xv, yv in factibles:
        z_val = c1 * xv + c2 * yv
        puntos_candidatos.append({
            'x': round(xv, 4),
            'y': round(yv, 4),
            'z': round(z_val, 4)
        })

    restricciones_formateadas = []
    for a1, a2, signo, b in lineas:
        restricciones_formateadas.append(f"{a1}x + {a2}y {signo} {b}")

    return {
        'success': True,
        'imagen': img_base64,
        'funcion_objetivo': f"Z = {c1}x + {c2}y",
        'restricciones': restricciones_formateadas,
        'puntos_candidatos': puntos_candidatos,
        'x_optimo': round(x_opt, 4),
        'y_optimo': round(y_opt, 4),
        'z_optimo': round(z_opt, 4),
        'tipo': tipo,
        'c1': c1,
        'c2': c2
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/resolver', methods=['POST'])
def resolver():
    data = request.get_json()
    tipo = data.get('tipo', 'max')
    funcion_objetivo = data.get('funcion_objetivo', '')
    restricciones = data.get('restricciones', '')

    resultado = resolver_programacion_lineal(tipo, funcion_objetivo, restricciones)
    return jsonify(resultado)

@app.route('/descargar_reporte', methods=['POST'])
def descargar_reporte():
    data = request.get_json()
    
    reporte = []
    reporte.append("=" * 60)
    reporte.append("REPORTE - PROGRAMACIÓN LINEAL (MÉTODO GRÁFICO)")
    reporte.append("=" * 60)
    reporte.append("")
    reporte.append(f"TIPO: {data.get('tipo', '').upper()}")
    reporte.append("")
    reporte.append("FUNCIÓN OBJETIVO:")
    reporte.append(f"  {data.get('funcion_objetivo', '')}")
    reporte.append("")
    reporte.append("RESTRICCIONES:")
    for r in data.get('restricciones', []):
        reporte.append(f"  {r}")
    reporte.append("")
    reporte.append("PUNTOS CANDIDATOS (vértices):")
    for p in data.get('puntos_candidatos', []):
        reporte.append(f"  ({p['x']:.4f}, {p['y']:.4f})  -> Z = {p['z']:.4f}")
    reporte.append("")
    reporte.append("SOLUCIÓN ÓPTIMA:")
    reporte.append(f"  x = {data.get('x_optimo', 0):.4f}")
    reporte.append(f"  y = {data.get('y_optimo', 0):.4f}")
    reporte.append(f"  Z = {data.get('z_optimo', 0):.4f}")
    reporte.append("")
    reporte.append("=" * 60)
    
    texto_reporte = "\n".join(reporte)
    
    buffer = io.BytesIO()
    buffer.write(texto_reporte.encode('utf-8'))
    buffer.seek(0)
    
    return send_file(
        buffer,
        as_attachment=True,
        download_name='reporte_programacion_lineal.txt',
        mimetype='text/plain'
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
