# Intern Manager Pro

A web application for managing academic internships, evaluations, documents, and venue allocations.

[![Version](https://img.shields.io/badge/Version-v3.1.1-blue?style=for-the-badge)](https://github.com/mellornm/Intern-Manager/releases)
[![Python](https://img.shields.io/badge/Python-3.13+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![NiceGUI](https://img.shields.io/badge/NiceGUI-Web_UI-5898D4?style=for-the-badge)](https://nicegui.io/)
[![uv](https://img.shields.io/badge/Manager-uv-purple?style=for-the-badge)](https://github.com/astral-sh/uv)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE.md)

---

## About the Project

**Intern Manager Pro** is a web application designed to streamline the administration of academic internship programs. It centralizes student records, practice locations (such as hospitals, clinics, and laboratories), supervisors, mandatory documents, field visits, and weighted grade calculations.

The application is built with **NiceGUI**, **SQLAlchemy 2.0**, and **Alembic**, following the **Repository Pattern** and **Service Layer** with pure **Dependency Injection** (`ServiceContainer`).

---

## Core Features

*   **Interactive Dashboard:** Clickable KPI cards with drill-down filtering, field allocation rate, and document compliance charts.
*   **Intern Management:** Full CRUD with active/inactive status, contract expiration indicators, time-elapsed progress bars, and a **360° Quick View Dossier**.
*   **Communication Shortcuts:** Integrated quick-contact links for **WhatsApp** and **E-mail**.
*   **Venue Management:** Manage internship locations, local supervisors, and occupancy filters.
*   **Supervision, Visits & Calendar:**
    *   **Supervision Calendar:** Monthly view tracking individual/batch meetings and on-site technical visits.
    *   **Visit Evidence & Observations:** Photo and document attachment storage with filename sanitization, plus incident flagging.
*   **Evaluation System:** Customizable weighted grading criteria with real-time total score calculation and Pass/Fail status (threshold `6.0`).
*   **Productivity & Reporting:**
    *   **PDF Reports & Batch Export:** Individual or bulk PDF report generation (`.zip`) via ReportLab with customizable institutional header/logo.
    *   **Collective Operations:** Batch document approval and collective meeting registration.
    *   **Import / Export:** `.csv` batch upsert import and full `.xlsx` database export via OpenPyXL.
*   **Data Persistence:** Local SQLite database (WAL mode) managed with SQLAlchemy and Alembic migrations, plus one-click database backup from Settings.

---

## Technologies and Prerequisites

To run this project, you will need:

*   **Python 3.13+**
*   **uv:** Fast Python package and environment manager ([docs.astral.sh/uv](https://docs.astral.sh/uv/)).
*   **Git**

---

## How to Run the Project

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/mellornm/Intern-Manager.git
    cd Intern-Manager
    ```

2.  **Install dependencies:**
    ```bash
    uv sync
    ```

3.  **Run database migrations:**
    ```bash
    uv run alembic upgrade head
    ```

4.  **Start the web server:**
    ```bash
    uv run python src/main.py
    ```

5.  **Open in your browser:**
    Access `http://localhost:8096` (host and port can be customized via `.env` using `APP_HOST`, `APP_PORT`, `APP_STORAGE_SECRET`, and `APP_RELOAD`).

---

## Project Architecture

```text
src/
├── config.py            # Paths, environment variables, and app version
├── core/
│   ├── constants.py     # Default required documents list
│   └── models/          # Domain entities (SQLAlchemy 2.0 models)
├── data/
│   └── database.py      # SQLite WAL engine and session lifecycle
├── repository/          # Data Access Layer (abstraction over SQLAlchemy)
├── services/            # Business Logic (Reports, Import/Export, CRUD)
├── ui/                  # Presentation Layer (NiceGUI / Quasar / Tailwind)
│   ├── components/      # Reusable UI components (KPI cards, status badges)
│   ├── dialogs/         # Modal dialogs (CRUD, Batch ops, 360° Quick View)
│   ├── pages/           # Web pages (Dashboard, Interns, Venues, Criteria, Calendar, Settings)
│   ├── context.py       # Pure Dependency Injection ServiceContainer
│   ├── layout.py        # Responsive header, drawer, and navigation shell
│   ├── routes.py        # NiceGUI route registration
│   ├── settings_store.py# JSON persistence for report/institution settings
│   └── theme.py         # Brand palette and styling
├── utils/               # Validators, text sanitizers, and criteria seeder
└── main.py              # Entry point and startup sequence
```

### Layer Responsibilities

-   **`core`**: Defines domain models and default constants.
-   **`data`**: Manages SQLite WAL engine, scoped sessions, and schema migrations (`alembic/`).
-   **`repository`**: Provides a clean interface for data retrieval and persistence.
-   **`services`**: Orchestrates business rules, PDF/Excel generation, CSV import, and communication links.
-   **`ui`**: Renders the responsive NiceGUI web interface, dialogs, and dependency-injected pages.
-   **`utils`**: Cross-cutting helpers for validation, filename/title sanitization, and initial seeding.

---

## License

This project is licensed under the MIT License. See the [LICENSE.md](LICENSE.md) file for more details.

---

## Developed by

Rodrigo Noronha de Mello  
mellornm@gmail.com
