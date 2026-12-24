<div align="center">

# Odoo Basic Course

**Chapter-by-chapter solution code for Odoo 19 development**

![Odoo](https://img.shields.io/badge/Odoo-19.0-875A7B?style=flat-square&logo=odoo&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-18-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=flat-square&logo=docker&logoColor=white)
![License](https://img.shields.io/badge/License-LGPL--3.0-blue?style=flat-square)

</div>

## Overview

This repository contains the solution code for the **Odoo Basic Course**, a structured learning path for developers starting with Odoo 19. Each chapter is a self-contained snapshot with its own addons, Odoo configuration, and Docker Compose environment, allowing readers to run or compare any stage independently.

The course evolves two complementary addons:

- **`petshop`**: the base Pet Shop application, built from an empty addon into a complete business solution.
- **`petshop_plus`**: an extension addon that customizes `petshop` and Point of Sale through inheritance rather than modifying the base implementation.

## Course Outline

| Chapter | Topic | What you build and learn |
|:-------:|:------|:-------------------------|
| **I** | Overview | Odoo architecture and MVC; Docker-based installation on Ubuntu, macOS, Windows, and VPS; addon installation, upgrades, and debugging |
| **II** | Model | The `petshop` and `zoo` addons; model types and fields; relational, computed, and related fields; ORM decorators; One2many and Many2many commands; wizards |
| **III** | View | Menus and window actions; list, form, Kanban (`t-name="card"`), graph, and pivot views; search views, domains, filters, and grouping |
| **IV** | Controller | HTTP routes and authentication; REST endpoints; JSON-RPC; the Odoo 19 JSON-2 API; external API clients |
| **V** | Inheritance | The `petshop_plus` extension; class, prototype, and delegation model inheritance; XML view inheritance; controller overrides |
| **VI** | Frontend | OWL, QWeb, JavaScript ES modules, and asset bundles; Counter, MyTable, custom field widgets, and client actions; QWeb, CSS, and JavaScript inheritance for Point of Sale |
| **VII** | Other Technical | Security groups and access control; QWeb PDF and HTML reports; mail, chatter, and activities; scheduled actions and automation rules; system parameters; translation |
| **VIII** | Production | Production configuration and reverse proxies; SQL and ORM query optimization; backup and restore; automated deployment with GitHub Actions and Jenkins |

## Repository Structure

Each directory named after a chapter contains the complete solution at that stage. The expanded `VIII-Production` tree below shows the final addon layout; generated PostgreSQL data is intentionally omitted.

```text
odoo-basic-course/
├── .github/
│   └── workflows/
│       └── deploy.yml          # Production deployment workflow
├── I-Overview/
│   ├── addons/
│   │   └── foo/                # Minimal installation example
│   ├── etc/
│   │   └── odoo.conf
│   └── docker-compose.yml
├── II-Model/
│   ├── addons/
│   │   ├── petshop/            # Base application
│   │   └── zoo/                # Practice addon
│   ├── etc/
│   └── docker-compose.yml
├── III-View/
├── IV-Controller/
├── V-Inheritance/               # Introduces petshop_plus
├── VI-Frontend/
├── VII-Other-Technical/
├── VIII-Production/
│   ├── addons/
│   │   ├── petshop/
│   │   │   ├── controllers/    # HTTP and API endpoints
│   │   │   ├── data/           # Mail templates, cron, and parameters
│   │   │   ├── i18n/           # Translation catalogs
│   │   │   ├── models/         # Business models and ORM logic
│   │   │   ├── security/       # Groups, rules, and model access
│   │   │   ├── static/
│   │   │   │   └── src/
│   │   │   │       └── components/
│   │   │   ├── views/          # UI views, menus, and reports
│   │   │   ├── wizard/         # Transient models and wizard views
│   │   │   ├── __init__.py
│   │   │   ├── __manifest__.py
│   │   │   └── standalone_client.py
│   │   └── petshop_plus/
│   │       ├── controllers/    # New routes and controller overrides
│   │       ├── data/           # Extended automation and configuration
│   │       ├── i18n/
│   │       ├── models/         # Inherited and delegated models
│   │       ├── security/
│   │       ├── static/
│   │       │   └── src/
│   │       │       ├── css/    # Point of Sale styling extensions
│   │       │       ├── js/     # JavaScript patches
│   │       │       └── xml/    # QWeb template extensions
│   │       ├── views/          # Inherited views and reports
│   │       ├── __init__.py
│   │       └── __manifest__.py
│   ├── etc/
│   │   └── odoo.conf
│   └── docker-compose.yml
├── .gitignore
├── build_and_run.sh             # Idempotent production deployment script
├── LICENSE
└── README.md
```

## The Petshop Addons

`petshop` provides the stable domain layer: pets, species, cages, meals, vaccines, products, and the workflows that connect them. `petshop_plus` depends on `petshop` and demonstrates how optional customizations can remain isolated, upgradeable, and installable as a separate addon.

| Chapter | `petshop` evolution | `petshop_plus` evolution |
|:-------:|:--------------------|:-------------------------|
| **I** | No application yet; the chapter establishes the runtime with the minimal `foo` addon | Not introduced |
| **II** | Core models, relational and computed fields, constraints, ORM behaviors, and wizards; `zoo` provides additional modeling practice | Not introduced |
| **III** | Complete management interface with actions, menus, list, form, Kanban, search, graph, and pivot views | Not introduced |
| **IV** | HTTP and REST controllers, structured JSON responses, and a standalone external API client | Not introduced |
| **V** | Stable base behavior ready for extension | Class, prototype, and delegation inheritance; inherited views and controller overrides |
| **VI** | OWL Counter and MyTable widgets, custom field badges, dashboard client actions, and ORM service calls | Point of Sale customization through QWeb inheritance, CSS, and JavaScript `patch()` |
| **VII** | Security, QWeb reports, mail and chatter, scheduled jobs, system parameters, and translations | Inherited reports, automation rules, additional cron jobs, extension-level configuration, and translations |
| **VIII** | Raw SQL, `search_read`, and `formatted_read_group` examples for query optimization | Additional optimization examples; both addons are included in the production deployment snapshot |

## Getting Started

### Prerequisites

- [Docker Engine](https://docs.docker.com/get-docker/) with [Docker Compose](https://docs.docker.com/compose/install/)
- Git

### Run a chapter

```bash
# Clone the repository
git clone https://github.com/kyzlab/odoo-basic-course.git
cd odoo-basic-course

# Enter the chapter you want to study
cd II-Model

# Start Odoo and PostgreSQL
docker compose up -d
```

Open [http://localhost:10019](http://localhost:10019). For a fresh local development database, use the default credentials `admin` / `admin`.

> **Port allocation:** Every chapter maps host port `10019` to Odoo. Stop the current chapter with `docker compose down` before starting another one.

## Tech Stack

| Layer | Technology | Role in the course |
|:------|:-----------|:-------------------|
| Application platform | [Odoo 19](https://www.odoo.com/documentation/19.0/) | Framework, ORM, web client, security, reporting, and automation |
| Backend | Python 3.10+, Odoo ORM, HTTP controllers | Models, business logic, wizards, APIs, and query optimization |
| Views and documents | XML, QWeb, XPath | Backend views, reports, template inheritance, and menu definitions |
| Frontend | JavaScript ES modules, [OWL](https://github.com/odoo/owl), QWeb, CSS and SCSS | Components, field widgets, client actions, and Point of Sale extensions |
| Database | PostgreSQL 18 | Persistent application data and relational query examples |
| Local runtime | Docker, Docker Compose | Reproducible, isolated Odoo and PostgreSQL environments for every chapter |
| Production operations | Nginx, shell scripts, backup and restore workflows | Reverse proxying, deployment, recovery, and operational hardening |
| CI/CD | GitHub Actions, Jenkins | Syntax checks and automated deployment to a production server |

## License

This project is licensed under the [LGPL-3.0 License](LICENSE).
