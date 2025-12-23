# Modular Automation Framework

## Overview
This project serves as a comprehensive, modular automation framework designed to support UI, API, Database, and Performance testing. It leverages modern Python tools and best practices to ensure scalability, maintainability, and ease of use.

## Architecture
The framework is built upon a robust architecture ensuring seamless integration of various testing components, orchestration engines, and reporting tools.

![Architecture Diagram](docs/images/architecture.jpg)

### Architecture Mapping
- **Version Control**: Git + GitHub/GitLab (Branching, PRs, Hooks)
- **Orchestration**: GitHub Actions / Jenkins (Pipelines, Scheduling, Matrix builds)
- **UI/API Testing**: 
    - **UI**: Playwright (POM Design Pattern)
    - **API**: Requests/Httpx (Client + Contract Validation)
- **Database Testing**: Pytest + SQLAlchemy + Testcontainers (Ephemeral DBs)
- **Performance Testing**: Locust (Distributed Load Generators)
- **Execution Environments**: Docker Containers, Browsers (Chromium/Firefox/WebKit)
- **Data Management**: Faker (Generation) + JSON Fixtures (Static) + Factory Pattern
- **Reporting**: Allure + Pytest-HTML + Loguru (Logs)
- **Defect Management**: Hooks for Jira/GitHub Issues integration

## Project Structure
The project follows a clean, modular directory structure to separate concerns and improve discoverability.

![Project Structure](docs/images/project_structure.png)

### Directory Breakdown
- **`frameworks/`**: Core libraries and wrappers.
    - `ui/`: Page Object Models (POM), components, helpers.
    - `api/`: API clients and Pydantic contracts.
    - `db/`: Database models and validators.
    - `perf/`: Locust performance scripts.
- **`tests/`**: Test specifications separated by type.
    - `ui/`, `api/`, `db/`, `perf/`.
- **`data/`**: Test data management.
    - `factories/`: Dynamic data generation.
    - `fixtures/`: Static data files.
- **`configs/`**: Environment-specific configurations (dev, qa, prod).
- **`orchestration/`**: CI/CD pipeline definitions (GitHub Actions, Jenkins).
- **`docker/`**: Containerization files.
- **`utils/`**: Shared utilities (Config loader, Defect manager).
- **`reports/`**: Output directory for test reports.

## Technology Stack
- **Language**: Python 3.11+
- **Core Testing**: Pytest, Playwright, Requests
- **Infrastructure**: Docker, Testcontainers
- **Database**: SQLAlchemy, PostgreSQL
- **Performance**: Locust
- **Reporting**: Allure, Pytest-HTML
- **Configuration**: Pydantic, PyYAML

## Setup & Usage

### Prerequisites
- Python 3.11+
- Poetry (for dependency management)
- Docker (for DB tests and containerized execution)

### Installation
```bash
make install
```

### Running Tests
**UI Tests**
```bash
make test-ui
```

**API Tests**
```bash
make test-api
```

**Performance Check**
```bash
locust -f frameworks/perf/locustfile.py --headless -u 1 -t 5s
```

## CI/CD Pipelines
Pipelines are defined for both GitHub Actions and Jenkins, capable of running tests in parallel across different environments.
- **GitHub**: `.github/workflows/ci.yml`
- **Jenkins**: `orchestration/jenkins/Jenkinsfile`
