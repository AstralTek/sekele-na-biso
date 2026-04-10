const descriptions = {
    caesar: "Le chiffrement de César décale chaque lettre d'un nombre fixe. Entrez un nombre entre 1 et 25.",
    playfair: "Le chiffrement PlayFair utilise une matrice 5x5. Entrez une clé alphabétique.",
    affin: "Le chiffrement Affin utilise y = (ax + b) mod 26. 'a' doit être coprime avec 26.",
    autokey: "Le chiffrement Autokey étend la clé avec le texte en clair chiffré.",
    vigenere: "Le chiffrement de Vigenère utilise plusieurs alphabets basés sur une clé."
};

function updateKeyFields() {
    const mode = document.getElementById('mode').value;
    const key2Container = document.getElementById('key2-container');
    const description = document.getElementById('description');
    
    description.textContent = descriptions[mode];
    
    if (mode === 'affin') {
        key2Container.style.display = 'block';
        document.getElementById('key').placeholder = 'Entrez a (1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25)';
        document.getElementById('key2').placeholder = 'Entrez b (0-25)';
    } else {
        key2Container.style.display = 'none';
        document.getElementById('key').placeholder = 'Entrez la clé';
    }
}

function showMessage(msg, type = 'success') {
    const messageDiv = document.getElementById('message');
    messageDiv.textContent = msg;
    messageDiv.className = 'message ' + type;
    messageDiv.style.display = 'block';
    setTimeout(() => {
        messageDiv.style.display = 'none';
    }, 3000);
}

async function encrypt() {
    const mode = document.getElementById('mode').value;
    const text = document.getElementById('inputText').value;
    const key = document.getElementById('key').value;
    const key2 = document.getElementById('key2').value;
    
    if (!text) {
        showMessage('Veuillez entrer un texte', 'error');
        return;
    }
    
    if (!key) {
        showMessage('Veuillez entrer une clé', 'error');
        return;
    }
    
    if (mode === 'affin' && !key2) {
        showMessage('Veuillez entrer les deux clés pour le mode Affin', 'error');
        return;
    }
    
    try {
        const response = await fetch('/encrypt', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                mode: mode,
                text: text,
                key: key,
                key2: key2
            })
        });
        
        const data = await response.json();
        
        if (data.error) {
            showMessage('Erreur: ' + data.error, 'error');
        } else {
            document.getElementById('outputText').value = data.result;
            showMessage('Texte chiffré avec succès!', 'success');
        }
    } catch (error) {
        showMessage('Erreur de connexion: ' + error, 'error');
    }
}

async function decrypt() {
    const mode = document.getElementById('mode').value;
    const text = document.getElementById('inputText').value;
    const key = document.getElementById('key').value;
    const key2 = document.getElementById('key2').value;
    
    if (!text) {
        showMessage('Veuillez entrer un texte', 'error');
        return;
    }
    
    if (!key) {
        showMessage('Veuillez entrer une clé', 'error');
        return;
    }
    
    if (mode === 'affin' && !key2) {
        showMessage('Veuillez entrer les deux clés pour le mode Affin', 'error');
        return;
    }
    
    try {
        const response = await fetch('/decrypt', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                mode: mode,
                text: text,
                key: key,
                key2: key2
            })
        });
        
        const data = await response.json();
        
        if (data.error) {
            showMessage('Erreur: ' + data.error, 'error');
        } else {
            document.getElementById('outputText').value = data.result;
            showMessage('Texte déchiffré avec succès!', 'success');
        }
    } catch (error) {
        showMessage('Erreur de connexion: ' + error, 'error');
    }
}

function clearAll() {
    document.getElementById('inputText').value = '';
    document.getElementById('outputText').value = '';
    document.getElementById('key').value = '';
    document.getElementById('key2').value = '';
    document.getElementById('message').style.display = 'none';
}

function copyResult() {
    const outputText = document.getElementById('outputText');
    if (!outputText.value) {
        showMessage('Rien à copier', 'error');
        return;
    }
    
    navigator.clipboard.writeText(outputText.value).then(() => {
        showMessage('Résultat copié!', 'success');
    }).catch(() => {
        showMessage('Erreur lors de la copie', 'error');
    });
}


updateKeyFields();