from flask import Flask, request, jsonify
from flask_cors import CORS         
import jwt                          #serve per leggere i web token json
from users import users             #simuliamo un db


app= Flask(__name__)        #crea il server web
CORS(app)                   #permette di fare richieste da porte diverse dal front
SECRET= 'supersegreto'      #chiave per firmare i token jwt

@app.route('/login', methods= ['POST'])
def login ():
    data = request.get_json()           #converte i dati da json a dizionario py
                             
    email = data.get('email')           #prendo email e pw dal dizionario. uso get per evitare crash se la chiave non esiste
    password = data.get('password')

    user = next((u for u in users if u["email"] == email and u["password"] == password), None)
    if not user:
        return jsonify({"error": "Credenziali errate"}), 401                

    token = jwt.encode({"id": user["id"], "email": user["email"]}, SECRET, algorithm="HS256")  #creiamo il token e lo restituiamo al front
    return jsonify({"token": token})

@app.route("/profile")
def profile():
    token_header = request.headers.get("Authorization")     #legge il bearer token
    if not token_header:
        return jsonify({"error": "Token mancante"}), 401    #se non c'è, è unauthorized

    try:
        token = token_header.split()[1]                                     #se il token è valido leva la dicitura bearer lasciando solo il token
        user = jwt.decode(token, SECRET, algorithms=["HS256"])              #decodifica il token
    except:
        return jsonify({"error": "Token non valido"}), 401                  #se viene sollevato un errore

    return jsonify({"message": "Accesso consentito", "user": user})         #se va tutto a buon fine

if __name__ == "__main__":              #crea il server
    app.run(port=5000)