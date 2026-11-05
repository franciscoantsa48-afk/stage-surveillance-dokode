from flask import Flask, request
import sentry_sdk

# --- Configuration OpenTelemetry (Métriques) ---
from opentelemetry import metrics
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
from opentelemetry.exporter.otlp.proto.http.metric_exporter import OTLPMetricExporter
from opentelemetry.instrumentation.flask import FlaskInstrumentor

# Configuration de l'exportateur (envoie vers notre collecteur Docker)
exporter = OTLPMetricExporter(endpoint="http://otel-collector:4318/v1/metrics")
reader = PeriodicExportingMetricReader(exporter, export_interval_millis=5000)
provider = MeterProvider(metric_readers=[reader])
metrics.set_meter_provider(provider)

# --- FONCTION DE MASQUAGE (ER-05) ---
def masquer_donnees_sensibles(event, hint):
    # On parcourt les données de la requête
    if 'request' in event and 'data' in event['request']:
        data = event['request']['data']
        # Si c'est un dictionnaire (JSON), on remplace les champs sensibles
        if isinstance(data, dict):
            for key in ['password', 'token', 'secret', 'api_key']:
                if key in data:
                    data[key] = '[MASQUÉ]'
    return event

# --- Configuration Sentry ---
sentry_sdk.init(
    dsn="http://ca6dc86a6c324dbdb035b8764bf8619a@host.docker.internal:8000/1",
    traces_sample_rate=1.0,
    release="app-test@1.0.0",              # <-- ER-07 : Version de l'app
    before_send=masquer_donnees_sensibles, # <-- ER-05 : Masquage
)

app = Flask(__name__)
FlaskInstrumentor().instrument_app(app)

@app.route('/')
def accueil():
    return "Serveur de test opérationnel. Va sur /erreur pour planter."

@app.route('/erreur')
def erreur():
    1 / 0

# --- NOUVELLE ROUTE POUR TESTER LE MASQUAGE ---
@app.route('/login', methods=['POST'])
def login():
    # On récupère le mot de passe envoyé (il sera masqué dans l'erreur)
    password = request.json.get('password')
    # On plante exprès pour générer une erreur
    raise Exception("Erreur volontaire lors du login")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)