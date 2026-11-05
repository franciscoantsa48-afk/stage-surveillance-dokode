from flask import Flask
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

# --- Configuration Sentry ---
sentry_sdk.init(
    dsn="http://ca6dc86a6c324dbdb035b8764bf8619a@host.docker.internal:8000/1",
    traces_sample_rate=1.0,
)

app = Flask(__name__)
FlaskInstrumentor().instrument_app(app)

@app.route('/')
def accueil():
    return "Serveur de test opérationnel. Va sur /erreur pour planter."

@app.route('/erreur')
def erreur():
    1 / 0

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)