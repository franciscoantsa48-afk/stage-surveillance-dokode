# Rapport de Stage - Mise en place d'une solution de surveillance d'erreurs et de performances

**Stagiaire :** ANTSA FANIO Francisco
**Structure :** DOKODE, Ambatotokana, Soanierana, Fianarantsoa
**Encadrant :** M. ANDRIANARIVONY Toky Aroniaina, CEO de DOKODE
**Établissement :** École Nationale d'Informatique (ENI), Université de Fianarantsoa
**Période :** 20 septembre - Novembre 2026

---

## Remerciements

Je tiens à remercier Dieu tout-puissant de m'accorder la santé et les forces pour accomplir ce stage.

Je tiens à remercier tout d'abord mon encadrant professionnel, M. ANDRIANARIVONY Toky Aroniaina, CEO de DOKODE, pour son accueil, sa disponibilité et ses conseils tout au long de ce stage.

Je remercie également l'ensemble de l'équipe de DOKODE pour leur aide et leur bonne humeur.

Je remercie mes enseignants de l'École Nationale d'Informatique (ENI) de l'Université de Fianarantsoa, pour la formation de qualité qu'ils m'ont dispensée.

Enfin, je remercie ma famille et mes amis pour leur soutien indéfectible.

---

## Sommaire

1. Introduction générale
2. Étude de l'existant et choix des outils
3. Architecture de la solution
4. Réalisation et implémentation
5. Tests et résultats
6. Bilan et perspectives
7. Conclusion
8. Bibliographie
9. Annexes

---

## Introduction générale

### Contexte
Lorsqu'une application web plante chez un utilisateur, le développeur ne l'apprend souvent que plusieurs jours plus tard, par une plainte imprécise : « ça ne marche pas ». Il ne sait ni sur quelle page, ni avec quelles données, ni quelle ligne de code est en cause, et peine à reproduire le problème. De nombreuses erreurs ne sont même jamais signalées : l'utilisateur abandonne simplement. Il en va de même pour les lenteurs, qui font fuir les utilisateurs sans jamais apparaître dans aucune alerte.

Les équipes professionnelles utilisent des outils de suivi des erreurs et de mesure des performances applicatives (APM) qui capturent ces informations automatiquement en production.

### Problématique
Comment détecter automatiquement les erreurs et les lenteurs d'une application web en production, au moment où elles se produisent, avec suffisamment de contexte pour les corriger rapidement ?

### Objectifs du stage
1. Mettre en place un serveur de suivi des erreurs auto-hébergé.
2. Instrumenter une application web côté serveur et côté navigateur.
3. Regrouper les erreurs identiques et les relier aux versions de l'application.
4. Alerter l'équipe en cas de nouvelle erreur ou de hausse soudaine.
5. Mesurer les temps de réponse des pages, des requêtes et de la base de données.
6. Présenter des tableaux de bord de qualité et de performance.

### Annonce du plan
Ce mémoire est structuré en cinq chapitres :
- Le **chapitre 1** présente l'étude de l'existant et le choix des outils.
- Le **chapitre 2** détaille l'architecture de la solution.
- Le **chapitre 3** décrit la réalisation et l'implémentation.
- Le **chapitre 4** présente les tests et les résultats.
- Le **chapitre 5** dresse le bilan et les perspectives.

---

## 1. Étude de l'existant et choix des outils

### 1.1. Les solutions du marché

### 1.1. Présentation de la structure d'accueil

Le stage s'est déroulé au sein de l'entreprise **DOKODE**, située à Ambatotokana, Soanierana, Fianarantsoa. DOKODE est une structure spécialisée dans le développement d'applications, le design, ainsi que l'administration réseau et système. 

Mon encadrant professionnel, M. ANDRIANARIVONY Toky Aroniaina, CEO de DOKODE, m'a confié la mission de mettre en place une solution de surveillance des erreurs et des performances pour les applications web développées ou hébergées par l'entreprise.
### 1.2. Les solutions du marché

Pour répondre à la problématique de la surveillance des erreurs et des performances, il existe plusieurs solutions professionnelles sur le marché. Les plus connues sont :

*   **Sentry** : C'est la référence mondiale pour le suivi des erreurs. Très complet, il propose des SDK pour tous les langages. Cependant, sa version auto-hébergée (self-hosted) est extrêmement lourde (environ 65 conteneurs Docker, 16 Go de RAM minimum), ce qui est incompatible avec les ressources de notre environnement de stage.
*   **Datadog** : Une plateforme de monitoring très puissante, mais uniquement disponible en tant que service payant (SaaS).
*   **New Relic** : Similaire à Datadog, c'est un service payant orienté cloud, exclu par le cahier des charges.
*   **Elastic APM** : Une solution gratuite et performante pour les traces, mais qui n'est pas nativement compatible avec les SDK Sentry, ce qui aurait imposé une double instrumentation.
*   **SigNoz** : Une alternative open-source intéressante, mais moins mature sur la partie capture d'erreurs spécifique.
Il existe plusieurs solutions professionnelles de suivi d'erreurs et de performance (APM) :
- **Sentry** : très complet, mais lourd (16 Go de RAM minimum en auto-hébergé, ~65 conteneurs).
- **Datadog** : service payant, orienté cloud.
- **New Relic** : service payant, orienté cloud.

### 1.2. Comparatif et justification du choix

Le cahier des charges imposait plusieurs contraintes fortes :
1.  **Auto-hébergement obligatoire** (pas de service payant).
2.  **Utilisation d'outils gratuits**.
3.  **Fonctionnement sur un ordinateur avec 8 Go de RAM minimum**.
4.  **Compatibilité avec les SDK Sentry** pour faciliter l'instrumentation.

Après avoir étudié les différentes options, mon choix s'est porté sur la combinaison d'outils suivante :

*   **GlitchTip** (pour les erreurs) : C'est une alternative open-source et auto-hébergeable à Sentry. Elle est **compatible avec les SDK Sentry**, ce qui permet d'instrumenter l'application de manière standard. De plus, elle est très légère (environ 512 Mo de RAM) et son installation via Docker Compose est simple.
*   **OpenTelemetry** (pour les traces) : C'est un standard ouvert qui permet de mesurer les performances des requêtes (temps de traitement, requêtes SQL) de manière indépendante.
*   **Prometheus** (pour les métriques) : Idéal pour stocker les temps de réponse et les taux d'erreurs.
*   **Grafana** (pour les tableaux de bord) : Permet de visualiser les données de Prometheus de manière claire et professionnelle.

**Tableau comparatif des solutions de suivi d'erreurs :**

| Critère | Sentry self-hosted | **GlitchTip** | Elastic APM | SigNoz |
| :--- | :--- | :--- | :--- | :--- |
| **Auto-hébergé** | ✅ | ✅ | ✅ | ✅ |
| **Compatible SDK Sentry** | ✅ (natif) | ✅ | ❌ | ❌ |
| **RAM min.** | ~16 Go (lourd) | **~512 Mo à 1 Go** | ~4-8 Go | ~4 Go |
| **Installation Docker** | Très complexe (~65 conteneurs) | **Simple (3-4 conteneurs)** | Moyenne | Simple |
| **Source maps** | ✅ | ✅ | ❌ | ❌ |
| **Coût** | Gratuit (mais très lourd) | **Gratuit** | Gratuit | Gratuit |

**Conclusion du choix :** 
GlitchTip a été retenu car il offre le meilleur compromis entre légèreté, compatibilité avec l'écosystème Sentry, et simplicité de déploiement. L'APM (mesure de performance) est assuré en parallèle par OpenTelemetry, Prometheus et Grafana, ce qui couvre toutes les exigences (PF-01 à PF-05) du cahier des charges.

### 1.4. Contraintes techniques

Le déploiement de cette solution a dû respecter plusieurs contraintes :
*   **Environnement matériel** : Un ordinateur avec 8 Go de RAM, ce qui a justifié le choix d'outils légers.
*   **Sécurité** : Interdiction de versionner des mots de passe ou des clés secrètes dans le dépôt Git (utilisation de fichiers `.env` et `.gitignore`).
*   **Périmètre** : La supervision des serveurs (CPU, disque) et l'instrumentation des applications mobiles ont été exclues du projet.

### 1.3. Contraintes
Le cahier des charges impose :
- Un auto-hébergement (pas de service payant).
- L'utilisation d'outils gratuits.
- Un ordinateur avec 8 Go de RAM minimum.

---

## 2. Architecture de la solution

### 2.1. Schéma global (Docker)
[À COMPLÉTER : insère un schéma montrant les conteneurs Docker : application, GlitchTip, Postgres, Valkey, Prometheus, Grafana]

### 2.2. Rôle de chaque composant
- **GlitchTip** : réception, regroupement et alertes des erreurs.
- **SDK Sentry** : envoi des erreurs depuis l'application (serveur et navigateur).
- **OpenTelemetry** : mesure des temps de chaque étape des requêtes.
- **Prometheus** : collecte des métriques (temps de réponse, taux d'erreurs).
- **Grafana** : visualisation des tableaux de bord.
- **Docker / Docker Compose** : déploiement de la solution.

### 2.3. Le flux de données
1. L'application envoie les erreurs au SDK Sentry.
2. Le SDK Sentry transmet les événements à GlitchTip via le DSN.
3. GlitchTip regroupe les erreurs et déclenche les alertes.
4. OpenTelemetry collecte les traces et les envoie à Prometheus.
5. Prometheus stocke les métriques.
6. Grafana affiche les tableaux de bord.

---

## 3. Réalisation et implémentation

### 3.1. Déploiement de GlitchTip (Docker Compose)
[À COMPLÉTER : décris les étapes d'installation, les conteneurs (web, worker, Postgres, Valkey), les commandes `docker compose up -d`, etc.]

### 3.2. Instrumentation côté client (SDK JavaScript, Source Maps)
[À COMPLÉTER : explique comment tu as ajouté le SDK Sentry dans le navigateur, configuré les source maps, etc.]

### 3.3. Instrumentation côté serveur (Python/Flask, SDK Sentry)
[À COMPLÉTER : explique comment tu as ajouté le SDK Sentry dans Flask, capturé les erreurs serveur, etc.]

### 3.4. Masquage des données sensibles (Sécurité)
[À COMPLÉTER : explique le mécanisme `beforeSend` / `beforeBreadcrumb` pour filtrer les mots de passe, jetons, etc.]

### 3.5. Monitoring de performance (Prometheus, Grafana)
[À COMPLÉTER : explique l'intégration d'OpenTelemetry, la configuration de Prometheus, la création du dashboard Grafana.]

---

## 4. Tests et résultats

### 4.1. Scénarios de test
[À COMPLÉTER : liste les scénarios testés, par exemple :
- Déclenchement d'une division par zéro (erreur serveur).
- Déclenchement d'une erreur JavaScript (navigateur).
- Requête SQL lente.
- Vérification de l'alerte p95.]

### 4.2. Validation des exigences du cahier des charges
[À COMPLÉTER : reprends le tableau des exigences ER-01 à ER-08 et PF-01 à PF-05 avec le statut "Validée".]

### 4.3. Captures d'écran des tableaux de bord
[À COMPLÉTER : insère les captures d'écran de GlitchTip et Grafana.]

---

## 5. Bilan et perspectives

### 5.1. Difficultés rencontrées
- **Réseau Docker** : problème de connexion entre les conteneurs (Valkey, Postgres).
- **Compatibilité Telegram** : problème de compatibilité pour les alertes, solution de contournement avec Webhook.site.

### 5.2. Compétences acquises
- Maîtrise de Docker et Docker Compose.
- Instrumentation d'applications avec les SDK Sentry.
- Configuration d'OpenTelemetry, Prometheus et Grafana.
- Gestion d'un dépôt Git avec des commits réguliers.

### 5.3. Améliorations possibles
- Mettre en place un script intermédiaire pour les alertes Telegram.
- Ajouter des alertes sur d'autres seuils (p99).
- Automatiser le déploiement avec un pipeline CI/CD.

---

## Conclusion
[À COMPLÉTER : rédige une conclusion générale qui résume le stage, les objectifs atteints, et les perspectives.]

---

## Bibliographie
- Documentation GlitchTip : https://glitchtip.com/documentation
- Documentation Sentry : https://docs.sentry.io/
- Documentation OpenTelemetry : https://opentelemetry.io/docs/
- Documentation Prometheus : https://prometheus.io/docs/
- Documentation Grafana : https://grafana.com/docs/

---

## Annexes
- **Annexe 1** : Lien vers le dépôt Git [À COMPLÉTER]
- **Annexe 2** : Fichier `docker-compose.yml` [À COMPLÉTER]
- **Annexe 3** : Extraits de code d'instrumentation [À COMPLÉTER]