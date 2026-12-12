# Weather Intelligence Dashboard

A Python-based weather intelligence application designed to collect, process, analyze, and visualize weather data through a modular and scalable software architecture.

The project focuses on external API integration, data normalization, interactive dashboards, software reliability, and automated testing.

## Project Status

**Under active redevelopment**

The original project is being rebuilt into a modern weather intelligence platform with improved architecture, security, usability, and maintainability.

## Planned Features

- Real-time weather data retrieval
- Location-based weather searches
- Current temperature and weather conditions
- Hourly and seven-day forecasts
- Humidity, wind speed, and atmospheric pressure monitoring
- Interactive weather charts
- Severe weather alerts
- Historical weather analysis
- Automatic data refresh
- Local caching and offline demonstration mode
- Responsive dashboard interface
- Automated testing and error handling

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| FastAPI | Backend API services |
| Streamlit | Interactive dashboard |
| Plotly | Data visualization |
| Open-Meteo | Proposed weather data provider |
| SQLite | Local data storage and caching |
| Pydantic | Data validation |
| HTTPX | External API integration |
| Pytest | Automated testing |
| Ruff | Code quality and linting |
| Docker | Application containerization |
| GitHub Actions | Continuous integration |

## System Architecture

```mermaid
flowchart TD
    A[User Interface] --> B[Application API]
    B --> C[Weather Service]
    C --> D[External Weather Provider]
    D --> E[Data Validation]
    E --> F[Weather Processing]
    F --> G[SQLite Cache]
    F --> H[Analytics Engine]
    G --> I[Weather Dashboard]
    H --> I
    I --> J[Charts and Forecasts]
```

The proposed architecture separates the user interface, application logic, external services, and data storage to improve maintainability, reliability, and future scalability.

## Proposed Repository Structure

```text
weather-intelligence-dashboard/
├── .github/
│   └── workflows/
│       └── ci.yml
├── app/
│   ├── api/
│   ├── core/
│   ├── models/
│   ├── providers/
│   ├── services/
│   └── dashboard/
├── assets/
├── config/
├── data/
├── docs/
├── tests/
│   ├── unit/
│   ├── integration/
│   └── fixtures/
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
└── README.md
```

## Dashboard Modules

### Current Weather

Display current weather conditions, temperature, humidity, atmospheric pressure, and wind information for a selected location.

### Weather Forecasting

Present hourly and daily forecasts through interactive charts and readable weather summaries.

### Weather Analytics

Analyze historical weather patterns, temperature trends, precipitation, and environmental conditions.

### Weather Alerts

Display available weather advisories and severe weather notifications from supported data providers.

## Engineering Objectives

- Design modular and reusable software components.
- Integrate external services through standardized interfaces.
- Implement secure configuration and credential management.
- Validate incoming data and handle service failures.
- Maintain deterministic offline testing capabilities.
- Automate software validation through CI/CD.
- Support reproducible deployment through containerization.

## Development Roadmap

### Phase 1 — Application Foundation

- [ ] Rebuild the Python application.
- [ ] Implement a modular architecture.
- [ ] Integrate a weather API.
- [ ] Establish automated unit tests.

### Phase 2 — Dashboard Development

- [ ] Build an interactive dashboard.
- [ ] Implement location-based searches.
- [ ] Add weather forecast visualization.
- [ ] Implement responsive interface components.

### Phase 3 — Analytics and Reliability

- [ ] Implement historical weather analysis.
- [ ] Add local caching.
- [ ] Implement structured logging.
- [ ] Add API timeouts and retry handling.

### Phase 4 — Deployment

- [ ] Containerize the application.
- [ ] Configure GitHub Actions.
- [ ] Implement integration tests.
- [ ] Publish deployment documentation.

## Security and Reliability

The application is designed around secure software development practices, including:

- Environment-based configuration
- Input validation
- External API timeout handling
- Dependency management
- Least-privilege CI/CD permissions
- Secure error handling
- Offline testing with deterministic fixtures

## Project Purpose

This project serves as a practical software engineering initiative demonstrating full-stack development, API integration, data analytics, software architecture, automation, and modern deployment practices.

## Author

**Daren Diaz**

Software Development & Integration | Systems Engineering | Application Development

University of Oklahoma  
Gallogly College of Engineering

## License

License selection pending.

## Rebuild history

- 2026-10-18: clean-room skeleton generated from the local ZIP archive structure.
- Original Git history, tags, releases, encrypted secrets, and GitHub settings were not recoverable from the ZIP.
