# Scénario de Démonstration - Soutenance

## Pré-requis avant de commencer (5 minutes avant)
1. Lancer Docker Desktop.
2. Dans `docker/`, lancer : `docker compose up -d` (attendre que tout soit vert).
3. Dans `app/`, lancer le serveur : `docker run --rm -p 5000:5000 -p 8001:8001 -v "${PWD}:/app" -w /app python:3.12-slim sh -c "pip install -r requirements.txt && python serveur.py"`
4. Lancer le serveur web : (si besoin) `docker run --rm -v "${PWD}:/app" -p 8080:8000 -w /app python:3.12-slim python -m http.server 8000`
5. Ouvrir les onglets du navigateur :
   - GlitchTip : `http://localhost:8000`
   - Grafana : `http://localhost:3000`
   - App Web : `http://localhost:8080/app/index.html`
   - Webhook.site : (Ton URL unique)
   - Telegram (sur ton PC/Téléphone)

## Scénario (D'après le CDC Section 10)

**1. Déclencher une erreur (Contexte)**
- Aller sur l'App Web.
- Cliquer sur "Déclencher une erreur".
- Aller dans GlitchTip : L'erreur apparaît. Cliquer dessus pour montrer la pile d'appels, le navigateur, l'utilisateur, et le code source (grâce aux source maps).

**2. Regroupement d'erreurs**
- Retourner sur l'App Web, rafraîchir, recliquer sur le bouton 2 fois.
- Retourner dans GlitchTip : Montrer que l'erreur est toujours la même ligne, mais que le compteur "Events" a augmenté (ex: 3).

**3. Page lente et Base de données**
- Aller sur `http://localhost:5000/`.
- Aller dans GlitchTip -> Performance : Montrer le temps de réponse moyen et les traces.
- Aller dans Grafana : Montrer le graphique des temps de réponse (flask_request_duration_seconds_count).

**4. Correction et nouvelle version**
- (À préparer : modifier le code pour corriger l'erreur, relancer, et montrer que l'erreur disparaît ou que la version change).

**5. Preuve des alertes (Bonus)**
- Déclencher une erreur.
- Montrer l'onglet webhook.site qui affiche la requête en temps réel.
- (Si Telegram marche : montrer le message sur le téléphone).