from flask import Flask, render_template, request, jsonify
import string
import re

app = Flask(__name__)

# ============ CHIFFREMENT CÉSAR ============
def caesar_encrypt(text, key):
    result = ""
    text = text.upper()
    key = int(key) % 26
    for char in text:
        if char in string.ascii_uppercase:
            result += chr((ord(char) - ord('A') + key) % 26 + ord('A'))
        else:
            result += char
    return result

def caesar_decrypt(text, key):
    result = ""
    text = text.upper()
    key = int(key) % 26
    for char in text:
        if char in string.ascii_uppercase:
            result += chr((ord(char) - ord('A') - key) % 26 + ord('A'))
        else:
            result += char
    return result

# ============ CHIFFREMENT AFFIN ============
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def affine_encrypt(text, a, b):
    result = ""
    text = text.upper()
    a = int(a)
    b = int(b)
    
    if gcd(a, 26) != 1:
        return "Erreur: 'a' doit être coprime avec 26"
    
    for char in text:
        if char in string.ascii_uppercase:
            x = ord(char) - ord('A')
            result += chr((a * x + b) % 26 + ord('A'))
        else:
            result += char
    return result

def affine_decrypt(text, a, b):
    result = ""
    text = text.upper()
    a = int(a)
    b = int(b)
    
    if gcd(a, 26) != 1:
        return "Erreur: 'a' doit être coprime avec 26"
    
    # Calculer l'inverse multiplicatif de a modulo 26
    a_inv = None
    for i in range(26):
        if (a * i) % 26 == 1:
            a_inv = i
            break
    
    if a_inv is None:
        return "Erreur: Impossible de calculer l'inverse"
    
    for char in text:
        if char in string.ascii_uppercase:
            y = ord(char) - ord('A')
            result += chr((a_inv * (y - b)) % 26 + ord('A'))
        else:
            result += char
    return result

# ============ CHIFFREMENT VIGENÈRE ============
def vigenere_encrypt(text, key):
    result = ""
    text = text.upper()
    key = key.upper()
    key_index = 0
    
    for char in text:
        if char in string.ascii_uppercase:
            shift = ord(key[key_index % len(key)]) - ord('A')
            result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            key_index += 1
        else:
            result += char
    return result

def vigenere_decrypt(text, key):
    result = ""
    text = text.upper()
    key = key.upper()
    key_index = 0
    
    for char in text:
        if char in string.ascii_uppercase:
            shift = ord(key[key_index % len(key)]) - ord('A')
            result += chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            key_index += 1
        else:
            result += char
    return result

# ============ CHIFFREMENT AUTOKEY ============
def autokey_encrypt(text, key):
    result = ""
    text = text.upper()
    key = key.upper()
    full_key = key
    
    # Générer la clé complète
    for char in text:
        if char in string.ascii_uppercase:
            if len(full_key) <= len(key) + text[:text.index(char)].count(char in string.ascii_uppercase):
                full_key += char
    
    key_index = 0
    for char in text:
        if char in string.ascii_uppercase:
            if key_index < len(full_key):
                shift = ord(full_key[key_index]) - ord('A')
                result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
                key_index += 1
        else:
            result += char
    return result

def autokey_decrypt(text, key):
    result = ""
    text = text.upper()
    key = key.upper()
    
    key_index = 0
    for char in text:
        if char in string.ascii_uppercase:
            shift = ord(key[key_index]) - ord('A')
            decrypted_char = chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            result += decrypted_char
            key += decrypted_char
            key_index += 1
        else:
            result += char
    return result

# ============ CHIFFREMENT PLAYFAIR ============
def prepare_text_playfair(text):
    text = text.upper()
    text = re.sub(r'[^A-Z]', '', text)
    text = text.replace('J', 'I')
    
    # Insérer X entre les lettres doublées
    prepared = ""
    i = 0
    while i < len(text):
        prepared += text[i]
        if i + 1 < len(text) and text[i] == text[i + 1]:
            prepared += 'X'
        i += 1
    
    if len(prepared) % 2 == 1:
        prepared += 'X'
    
    return prepared

def create_playfair_matrix(key):
    key = key.upper().replace('J', 'I')
    key = re.sub(r'[^A-Z]', '', key)
    
    # Créer la matrice
    matrix_str = ""
    for char in key:
        if char not in matrix_str:
            matrix_str += char
    
    for char in string.ascii_uppercase:
        if char != 'J' and char not in matrix_str:
            matrix_str += char
    
    matrix = [list(matrix_str[i:i+5]) for i in range(0, 25, 5)]
    return matrix

def find_position(matrix, char):
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == char:
                return i, j
    return None

def playfair_encrypt(text, key):
    text = prepare_text_playfair(text)
    matrix = create_playfair_matrix(key)
    result = ""
    
    for i in range(0, len(text), 2):
        char1, char2 = text[i], text[i + 1]
        row1, col1 = find_position(matrix, char1)
        row2, col2 = find_position(matrix, char2)
        
        if row1 == row2:
            result += matrix[row1][(col1 + 1) % 5]
            result += matrix[row2][(col2 + 1) % 5]
        elif col1 == col2:
            result += matrix[(row1 + 1) % 5][col1]
            result += matrix[(row2 + 1) % 5][col2]
        else:
            result += matrix[row1][col2]
            result += matrix[row2][col1]
    
    return result

def playfair_decrypt(text, key):
    matrix = create_playfair_matrix(key)
    result = ""
    
    for i in range(0, len(text), 2):
        char1, char2 = text[i], text[i + 1]
        row1, col1 = find_position(matrix, char1)
        row2, col2 = find_position(matrix, char2)
        
        if row1 == row2:
            result += matrix[row1][(col1 - 1) % 5]
            result += matrix[row2][(col2 - 1) % 5]
        elif col1 == col2:
            result += matrix[(row1 - 1) % 5][col1]
            result += matrix[(row2 - 1) % 5][col2]
        else:
            result += matrix[row1][col2]
            result += matrix[row2][col1]
    
    return result

# ============ ROUTES ============
@app.route('/')
def home():
    return render_template('home.html')

@app.route('/encrypt', methods=['POST'])
def encrypt():
    try:
        data = request.json
        mode = data.get('mode')
        text = data.get('text', '')
        key = data.get('key', '')
        key2 = data.get('key2', '')
        
        if mode == 'cesar':
            result = caesar_encrypt(text, key)
        elif mode == 'affin':
            result = affine_encrypt(text, key, key2)
        elif mode == 'vigenere':
            result = vigenere_encrypt(text, key)
        elif mode == 'autokey':
            result = autokey_encrypt(text, key)
        elif mode == 'playfair':
            result = playfair_encrypt(text, key)
        else:
            result = "Mode non supporté"
        
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/decrypt', methods=['POST'])
def decrypt():
    try:
        data = request.json
        mode = data.get('mode')
        text = data.get('text', '')
        key = data.get('key', '')
        key2 = data.get('key2', '')
        
        if mode == 'cesar':
            result = caesar_decrypt(text, key)
        elif mode == 'affin':
            result = affine_decrypt(text, key, key2)
        elif mode == 'vigenere':
            result = vigenere_decrypt(text, key)
        elif mode == 'autokey':
            result = autokey_decrypt(text, key)
        elif mode == 'playfair':
            result = playfair_decrypt(text, key)
        else:
            result = "Mode non supporté"
        
        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)
    
