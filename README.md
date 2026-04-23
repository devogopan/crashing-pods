# crashing-pods

A minimal example showing how to prevent Kubernetes pods from crashing.

## Common causes of crashing pods and fixes applied here

| Cause | Fix |
|---|---|
| App exits on SIGTERM | Graceful shutdown via `signal.signal(SIGTERM, ...)` |
| No liveness probe | `/healthz` endpoint + `livenessProbe` in deployment |
| No readiness probe | `/readyz` endpoint + `readinessProbe` in deployment |
| Missing resource limits | `resources.limits` set for CPU and memory |
| Running as root | `runAsNonRoot: true` + `USER nobody` in Dockerfile |
| Writable root filesystem | `readOnlyRootFilesystem: true` in securityContext |

## Running locally

```bash
python app.py
curl http://localhost:8080/healthz   # → ok
curl http://localhost:8080/readyz    # → ok
curl http://localhost:8080/          # → Hello from crashing-pods!
```

## Deploying to Kubernetes

```bash
docker build -t crashing-pods:latest .
kubectl apply -f deployment.yaml
kubectl rollout status deployment/crashing-pods
```
