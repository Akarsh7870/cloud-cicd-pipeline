# Cloud CI/CD Pipeline — DevOps Project
End-to-end CI/CD pipeline for a Python (Flask) web service, built as part of MSc Cloud Computing project work.

**Pipeline (GitHub Actions):** push to `main` → automated tests (pytest) → Docker image build → image pushed to GitHub Container Registry → SSH deploy to an AWS EC2 host with rolling container restart. Pull requests run the test stage only, so broken code never reaches deployment.

**Stack:** GitHub Actions, Docker, Python/Flask, pytest, AWS EC2, GHCR.
**Key ideas:** shift-left testing, immutable container images, secrets kept in GitHub Secrets (never in code), one-command rollback by re-running a previous image tag.
