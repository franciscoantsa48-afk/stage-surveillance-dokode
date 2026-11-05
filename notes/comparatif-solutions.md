# Comparatif des solutions de suivi d'erreurs et APM

Date : octobre 2026 — Auteur : Francisco

## Critères de comparaison
- Auto-hébergeable (obligatoire — pas de service payant)
- Compatible SDK Sentry
- Consommation RAM (cible : serveur 8 Go)
- Facilité d'installation (Docker)
- APM / traces intégrées ou via OpenTelemetry
- Communauté / documentation
- Coût

## Tableau

| Critère | Sentry self-hosted | **GlitchTip** | Elastic APM | SigNoz |
|---|---|---|---|---|
| Auto-hébergé | ✅ | ✅ | ✅ | ✅ |
| Compatible SDK Sentry | ✅ (natif) | ✅ | ❌ | ❌ |
| RAM min. | 16 Go (min. officiel), ~10 conteneurs en profil errors-only | ~512 Mo (min.) / 1-2 Go (confortable) | ~4-8 Go | ~4 Go |
| Installation Docker | très complexe (~65 conteneurs, 16 Go RAM min.) | simple (3-4 conteneurs) | moyenne | simple |
| Erreurs | ✅ | ✅ | ✅ | ✅ |
| APM / traces | ✅ | ⚠️ via OTel | ✅ natif | ✅ natif |
| Source maps | ✅ | ✅ | ❌ | ❌ |
| Communauté | très grande | moyenne | grande | moyenne |
| Coût | gratuit (mais lourd) | **gratuit** | gratuit | gratuit |

## Conclusion / choix justifié
→ **GlitchTip** retenu car : (à compléter par Francisco)
- compatible SDK Sentry (donc instrumentation standard),
- léger (adapté aux 8 Go),
- auto-hébergé et gratuit,
- installation Docker simple,
- APM assuré en parallèle par OpenTelemetry + Tempo + Prometheus (exigences PF).

## Sources consultées
- (à compléter : URL + date de consultation)
## Sources consultées
- https://glitchtip.com/documentation — consulté le JJ/11/2026
- https://docs.sentry.io/self-hosted/ — consulté le JJ/11/2026
- https://www.elastic.co/guide/en/apm/guide/current/index.html — consulté le JJ/11/2026
- https://signoz.io/docs/ — consulté le JJ/11/2026
- https://glitchtip.com/documentation/install — consulté le 05/11/2026 (config GlitchTip)
- https://glitchtip.com/blog/2025-11-13-glitchtip-5-2-released/ — consulté le 05/11/2026 (RAM 256 Mo sans Valkey)
- https://developers.sentry.dev/self-hosted/ — consulté le 05/11/2026 (Sentry self-hosted : 16 Go RAM, ~65 services)