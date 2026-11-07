# Rapport de Stage - Mise en place d'une solution de surveillance d'erreurs et de performances

**Stagiaire :** Francisco
**Structure :** DOKODE
**Encadrant :** M. ANDRIANARIVONY Toky Aroniaina
**Période :** [Dates de ton stage]

## Remerciements
(Court texte de remerciement)

## Sommaire

## Introduction
- Contexte du stage (DOKODE, L2 Informatique).
- Problématique : Comment détecter les erreurs et lenteurs en production ?

## 1. Étude de l'existant et Choix des outils
- 1.1. Les solutions du marché (Sentry, Datadog, New Relic).
- 1.2. Comparatif et justification du choix (GlitchTip, OpenTelemetry, Prometheus, Grafana).
- 1.3. Contraintes (Auto-hébergement, gratuit, 8 Go RAM).

## 2. Architecture de la solution
- 2.1. Schéma global (Docker).
- 2.2. Rôle de chaque composant (GlitchTip pour les erreurs, Prometheus/Grafana pour les perfs).
- 2.3. Le flux de données (SDK -> API -> Tableau de bord).

## 3. Réalisation et Implémentation
- 3.1. Déploiement de GlitchTip (Docker Compose).
- 3.2. Instrumentation côté client (SDK JavaScript, Source Maps).
- 3.3. Instrumentation côté serveur (Python/Flask, SDK Sentry).
- 3.4. Masquage des données sensibles (Sécurité).
- 3.5. Monitoring de performance (Prometheus, Grafana).

## 4. Tests et Résultats
- 4.1. Scénarios de test (erreurs, lenteurs).
- 4.2. Validation des exigences du cahier des charges (ER-01 à ER-08, PF-01 à PF-05).
- 4.3. Captures d'écran des tableaux de bord.

## 5. Bilan et Perspectives
- 5.1. Difficultés rencontrées (Réseau Docker, compatibilité Telegram).
- 5.2. Compétences acquises.
- 5.3. Améliorations possibles (ex: Script intermédiaire pour Telegram, alertes p95).

## Conclusion

## Annexes
- Liens vers le dépôt Git.
- Fichier docker-compose.yml.