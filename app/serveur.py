from flask import Flask, request, render_template
from flask import Flask, request
import sentry_sdk
import time
from prometheus_client import start_http_server, Histogram
from flask_sqlalchemy import SQLAlchemy

# --- 1. Démarrer le serveur Prometheus (port 8001) ---
start_http_server(port=8001, addr="0.0.0.0")

# --- 2. FONCTION DE MASQUAGE (ER-05) ---
def masquer_donnees_sensibles(event, hint):
    if 'request' in event and 'data' in event['request']:
        data = event['request']['data']
        if isinstance(data, dict):
            for key in ['password', 'token', 'secret', 'api_key']:
                if key in data:
                    data[key] = '[MASQUÉ]'
    return event

# --- 3. Configuration Sentry ---
sentry_sdk.init(
    dsn="http://ca6dc86a6c324dbdb035b8764bf8619a@127.0.0.1:8000/1",
    traces_sample_rate=1.0,
    release="app-test@1.0.0",
    before_send=masquer_donnees_sensibles,
)

# --- 4. Application Flask et Base de données ---
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Définition de la table
class Utilisateur(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(80))

# Création de la table au démarrage
with app.app_context():
    db.create_all()
    if not Utilisateur.query.first():
        db.session.add(Utilisateur(nom="Francisco"))
        db.session.commit()

# --- 5. Métriques Prometheus ---
REQUEST_TIME = Histogram('flask_request_duration_seconds', 'Temps de réponse des requêtes Flask')

@app.before_request
def before_request():
    request.start_time = time.time()

@app.after_request
def after_request(response):
    if hasattr(request, 'start_time'):
        REQUEST_TIME.observe(time.time() - request.start_time)
    return response

# --- 6. Routes ---
@app.route('/')
def accueil():
    return render_template('index.html')

@app.route('/erreur')
def erreur():
    2 / 0

@app.route('/db-lente')
def db_lente():
    # On fait une requête SQL, puis on simule une lenteur de 2 secondes
    utilisateur = Utilisateur.query.first()
    time.sleep(2)
    return f"Utilisateur trouvé : {utilisateur.nom} (mais c'était lent !)"

@app.route('/login', methods=['POST'])
def login():
    password = request.json.get('password')
    raise Exception("Erreur volontaire lors du login")

# --- NOUVELLE ROUTE POUR LE TEST GET ---
@app.route('/login-test')
def login_test():
    raise Exception("Erreur volontaire lors du login (test navigateur)")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)