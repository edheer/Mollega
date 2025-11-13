# app.py
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)

PHASE_CODES = {
    "1": ["AAAA", "1111"],
    "2": ["BBBB", "2222"],
    "3": ["CCCC", "3333"]
}

@app.route('/')
def serve_index():
    return send_from_directory('.', 'index.html')

@app.route('/style.css')
def serve_css():
    return send_from_directory('.', 'style.css')

@app.route('/check-code', methods=['POST'])
def check_code():
    data = request.get_json()
    invoer_code = data.get('code')
    fase = str(data.get('phase'))

    if fase in PHASE_CODES and invoer_code in PHASE_CODES[fase]:
        if fase == "3":
            message = "Alle fases voltooid! Toegang verleend."
        else:
            message = f"Fase {fase} correct!"
        
        return jsonify({'correct': True, 'message': message})
    else:
        return jsonify({'correct': False, 'message': f"Foute code voor fase {fase}. Probeer opnieuw."})

if __name__ == '__main__':
    app.run(debug=True)