from flask import Flask, render_template, request, abort
import json
import os
import unicodedata

app = Flask(__name__)

DATA_PATH = os.path.join(os.path.dirname(__file__), 'data', 'canales.json')

def load_canales():
    with open(DATA_PATH, 'r', encoding='utf-8') as f:
        canales = json.load(f)
    # Assign an id based on index
    for i, c in enumerate(canales):
        c['id'] = i
    return canales

def normalize(text):
    """Lowercase and remove accents for case-insensitive search."""
    text = text.lower()
    return ''.join(
        c for c in unicodedata.normalize('NFD', text)
        if unicodedata.category(c) != 'Mn'
    )

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/canales')
def canales():
    all_canales = load_canales()

    # --- Get filter params ---
    q        = request.args.get('q', '').strip()
    categoria = request.args.get('categoria', '').strip()
    pais     = request.args.get('pais', '').strip()
    orden    = request.args.get('orden', 'asc').strip()

    # --- Dynamic select options ---
    categorias = sorted(set(c['categoria'] for c in all_canales if c.get('categoria')))
    paises     = sorted(set(c['país'] for c in all_canales if c.get('país')))

    # --- Filter ---
    resultados = all_canales

    if q:
        q_norm = normalize(q)
        resultados = [c for c in resultados if q_norm in normalize(c.get('nombre', ''))]

    if categoria:
        resultados = [c for c in resultados if c.get('categoria') == categoria]

    if pais:
        resultados = [c for c in resultados if c.get('país') == pais]

    # --- Sort ---
    reverse = (orden == 'desc')
    resultados = sorted(resultados, key=lambda c: normalize(c.get('nombre', '')), reverse=reverse)

    return render_template(
        'canales.html',
        canales=resultados,
        total=len(resultados),
        categorias=categorias,
        paises=paises,
        q=q,
        categoria=categoria,
        pais=pais,
        orden=orden
    )

@app.route('/canal/<int:canal_id>')
def detalle(canal_id):
    all_canales = load_canales()
    canal = next((c for c in all_canales if c['id'] == canal_id), None)
    if canal is None:
        abort(404)
    return render_template('detalle.html', canal=canal)

@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True)
