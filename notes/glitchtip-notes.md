# Notes GlitchTip

## 1. Quels conteneurs Docker composent une installation GlitchTip ?
D'après le fichier officiel `compose.sample.yml` :
- **postgres** (image `postgres:18`) : la base de données.
- **valkey** (image `valkey/valkey:9`) : pour le cache/file d'attente (optionnel mais recommandé).
- **web** (image `glitchtip/glitchtip:6`) : l'application en elle-même (mode `all_in_one`).
- *Note : les besoins en RAM sont de 512 Mo recommandés, ou 256 Mo minimum (la doc dit qu'on peut désactiver Valkey pour économiser de la RAM).*

## 2. Comment crée-t-on un projet serveur et un projet navigateur ?
- (À faire plus tard quand on aura installé l'outil : on se connectera sur http://localhost:8000 pour créer les projets via l'interface).

## 3. Comment GlitchTip reçoit-il un événement ?
- (À chercher dans la doc : le fameux "DSN").
- Le port par défaut est le **8000**.