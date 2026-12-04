# AI Application Security

This is a tabular ML API, not an LLM application, so prompt injection is not directly relevant to its current prediction endpoint. If an LLM interface is added, treat user text and retrieved documents as untrusted input.

## Risks and mitigations

1. **Invalid input:** out-of-range features can distort predictions or cause failures. Mitigation: Pydantic validation and server-side bounds.
2. **Unauthorized use:** an exposed endpoint can be abused. Mitigation: implement API-key/JWT authentication, role-based authorization and rate limiting before production.
3. **Student privacy:** educational records can be sensitive. Mitigation: minimize data, anonymize development data, encrypt data in transit/at rest, restrict access and define retention/deletion policies.
4. **Secret leakage:** credentials in Git are exposed. Mitigation: environment variables or a secrets manager; never commit `.env`.
5. **Model tampering:** an untrusted artifact can alter predictions. Mitigation: restrict artifact writes, verify provenance, version approved models and audit deployments.
6. **Dependency risk:** vulnerable packages/images can compromise service. Mitigation: update and scan dependencies, use minimal images and non-root containers.

## Safe checks
- Send `attendance: 150`; expect HTTP 422.
- Send `study_hours: -2`; expect HTTP 422.

Production checklist: authentication, authorization, HTTPS, rate limits, data minimization, encryption, audit logs, dependency scanning, model approval/rollback and monitoring of drift, latency, errors and prediction distributions.

Do not use this demo model to grade, rank or make high-impact decisions about real students.
