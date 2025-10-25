from flask import Flask
import random
import string
import secrets

app = Flask(__name__)

@app.route("/")

def hello_web():
    return "<p>Hola Mundo</p>" \
    "<p>Dato curioso:</p>" \
    "<a href='/datos'>Al azar</a>" \
    "<p>Generar un numero aletorio" \
    "<a href='/contraseña'>Generar</a>"

facts_list = [
    "Más del 50% de los jóvenes dicen sentirse dependientes de su smartphone.",
    "Las redes sociales tienen aspectos positivos y negativos.",
    "La adicción tecnológica es una de las áreas más estudiadas hoy en día."
]

@app.route("/contraseña")
def contraseña():
    digitos = string.digits
    return f"<p>{random.randint(1, 6)}</p>"

@app.route("/datos")
def datos():
    return f"<p>{random.choice(facts_list)}</p>"


app.run(debug = True)
