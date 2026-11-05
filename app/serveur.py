import sentry_sdk
from flask import Flask

# 1. Initialisation de Sentry (remplace par TON DSN)
sentry_sdk.init(
    dsn="http://ca6dc86a6c324dbdb035b8764bf8619a@host.docker.internal:8000/1",
    traces_sample_rate=1.0,
)

app = Flask(__name__)

@app.route('/')
def accueil():
    return "Serveur de test opérationnel. Va sur /erreur pour planter."

@app.route('/erreur')
def erreur():
    # Division par zéro volontaire !
    1 / 0

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)