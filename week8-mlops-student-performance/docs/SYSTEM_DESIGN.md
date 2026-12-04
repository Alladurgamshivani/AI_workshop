# System Design – Student Performance Prediction

## Functional requirements
- Accept validated student features.
- Return a predicted final score.
- Expose health and model information endpoints.
- Track training parameters and evaluation metrics.

## Basic architecture
```text
Client -> FastAPI -> Pydantic validation -> preprocessing + ML model -> prediction
```

## Scalable future architecture
```text
Clients -> API Gateway / Load Balancer -> FastAPI replicas
                                      -> Model serving / model registry
                                      -> Observability (logs, metrics, traces)
                                      -> Secure database (only if persistence is needed)
```

## Design considerations
- **Horizontal scaling:** multiple stateless API instances behind a load balancer.
- **Vertical scaling:** allocate more CPU/RAM to an instance; hardware limits remain.
- **Caching:** cache only safe, repeatable requests where privacy/freshness allow.
- **Health checks:** `/health` reports service status and model artifact availability.
- **Resilience:** timeouts, bounded retries for transient dependencies and graceful errors.
- **Monitoring:** request volume, latency, error rate, resource use, input drift and prediction distribution.
- **Model lifecycle:** track experiments, approve model versions, deploy gradually and retain rollback capability.

## API contract

| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | Service health |
| GET | `/model-info` | Model artifact availability |
| POST | `/predict` | Validated prediction |

## Database
The starter does not persist student records. If persistence is later needed, apply least privilege, encryption, retention limits and audit logging. Avoid storing personal information without a justified requirement.
