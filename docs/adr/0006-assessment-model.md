# Assessment model & seniority

[English](0006-assessment-model.md) · [Português](0006-assessment-model.pt-BR.md) · [Español](0006-assessment-model.es.md)

Status: proposed in the bootstrap PR; accepted only after its authorized squash. Implementation claims remain limited to verified evidence.

Standard profile: 36 quizzes (12/12/12), 12 challenges (4/4/4), 24 technical questions (8/8/8), 8 projects (3/3/2) and 3 mocks (1/1/1; 30/45/60 minutes), ordered Junior/Mid-level/Senior; difficulty is recorded separately. Quizzes are graded deterministically; challenges are checked by fixed tests with FastAPI's `TestClient` that compare status, selected headers and JSON bodies; interviews and mocks use rubrics and human self-assessment, never AI grading.

Revisit through a reviewed ADR; preserve prior revisions.
