import os
from flask import Flask, jsonify

app = Flask(__name__)
APP_ENV = os.getenv('APP_ENV', 'local').strip()

DOCUMENTOS = [
    {'id': 1, 'titulo': 'Politica de Control de Acceso', 'categoria': 'Seguridad', 'estado': 'Vigente'},
    {'id': 2, 'titulo': 'Guia de Despliegue con Docker', 'categoria': 'Infraestructura', 'estado': 'Vigente'},
    {'id': 3, 'titulo': 'Manual de Continuidad Operativa', 'categoria': 'Operaciones', 'estado': 'Revision'}
]

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'servicio': 'api', 'entorno': APP_ENV}), 200

@app.route('/api/documentos', methods=['GET'])
def get_documentos():
    categorias = sorted(list({d['categoria'] for d in DOCUMENTOS}))
    return jsonify({'total': len(DOCUMENTOS), 'categorias': categorias, 'documentos': DOCUMENTOS}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
