# smartdom-gitops

Рабочий репозиторий для ЛР-7 (RSIOT, вариант 19, `readings`, `gitops19`, `8099`, `replicas=3`).

- `app/` — код приложения и Dockerfile (тесты внутри сборки).
- `infra/` — манифесты Deployment и Service, отслеживаемые Argo CD.
- `.github/workflows/ci.yml` — тесты → сборка и push в GHCR → коммит бампа тега образа.
- slug: `230258-v19`, владелец: `maxon2748`.
