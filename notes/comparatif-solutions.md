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
| RAM min. | ~8-16 Go (lourd) | ~1-2 Go | ~4-8 Go | ~4 Go |
| Installation Docker | complexe | **simple** | moyenne | simple |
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