# GitHub Actions workflows

The Maven, Codacy, Trivy, and dependency review workflows run for pull requests targeting `dev` or `main` without path filters. This ensures checks still run when a pull request changes files outside `user-service`.

Maven, Codacy Security Scan, and Trivy can also be started manually from the GitHub Actions tab.
