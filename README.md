# Automated Essay Scoring (AES)

Web application for automated assessment of Portuguese-language essays using natural language processing and pre-trained machine learning models.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2.1-092E20?logo=django)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.5.2-F7931E?logo=scikitlearn&logoColor=white)
![spaCy](https://img.shields.io/badge/spaCy-3.8.5-09A3D5)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite)

## Project overview

This application was developed as part of an undergraduate research project (PIBIC) at the State University of Mato Grosso do Sul (UEMS), investigating artificial intelligence for automated assessment of school essays.

The application brings the research models into a web interface. Users can submit a text, select an assessment criterion and educational corpus through their profile, receive a predicted score, and consult their submission history. Rather than relying on a generative language model, the system extracts linguistic features and uses pre-trained regression models to estimate scores.

The model training and experimental work are available in the companion repository: [Machine Learning for Automated Essay Scoring](https://github.com/GuiBarao/Machine-Learning-for-Automated-Essay-Scoring).

## Features

- User registration and session-based login through Django authentication.
- Submission of Portuguese-language essays through a web interface.
- Selection of assessment criteria and educational corpus in the user profile.
- Linguistic feature extraction using specialized NLP components.
- Score prediction using serialized, pre-trained models.
- Personal submission history containing the text, optional label, selected criterion, corpus, score and submission timestamp.
- Separate model sets for elementary and high-school texts.

## Assessment criteria

The application provides nine feature-specific criteria and one general assessment option. The general option combines features from all nine extractors.

| Criterion | Description |
| --- | --- |
| Spatial autocorrelation | Spatial autocorrelation features |
| Coherence | Textual coherence features |
| Spatial data | Spatial characteristics of the text |
| Lexical diversity | Vocabulary variation |
| Grammar | Grammatical features |
| Readability | Readability-related features |
| Mechanics | Writing mechanics |
| Part-of-speech tags | Grammatical category features |
| Lexical sophistication | Vocabulary sophistication |
| General | Combined features from all nine extractors |

The repository contains 20 serialized model artifacts: ten for the `kaggle` (elementary school) corpus and ten for the `uol` (high school) corpus. The application selects one model per assessment according to the user's configuration.

## Technology stack

| Technology | Purpose |
| --- | --- |
| Python | Application and NLP implementation |
| Django 5.2.1 | Web framework, authentication, views and ORM |
| spaCy 3.8.5 | Portuguese NLP pipeline (`pt_core_news_lg` 3.8.0) |
| scikit-learn 1.5.2 | Machine learning inference |
| joblib 1.4.2 | Loading serialized model artifacts |
| NumPy / pandas | Numerical and linguistic data processing |
| SQLite | User profiles and assessment history |
| HTML / CSS / JavaScript | Web interface |

## Architecture

```mermaid
flowchart TD
    A[Browser / Django templates] --> B[Django assessment view]
    B --> C[User profile: criterion and corpus]
    C --> D[Texto assessment component]
    D --> E[Linguistic feature extractors]
    E --> F[Feature vector]
    C --> G[Model selection]
    G --> H[Pre-trained model artifacts]
    F --> I[Model inference]
    H --> I
    I --> J[Predicted score]
    J --> K[JSON response]
    J --> L[Submission history in SQLite]
    K --> A
```

The `aes` application handles text assessment and inference, while `usuarios` handles authentication, user preferences and submission history. Django templates provide the browser interface. Training is handled separately in the companion research repository; this application loads existing models rather than retraining them on each submission.

## Project structure

```text
Avaliacao-Automatica-de-Textos/
├── aes/
│   ├── models/
│   │   ├── Extratores/    # Linguistic feature extraction
│   │   ├── enums/         # Corpus and assessment model selection
│   │   └── Texto.py      # Assessment and inference orchestration
│   ├── views.py          # Text submission and score response
│   └── urls.py
├── usuarios/             # Authentication, profiles and history
├── config/               # Django configuration
├── templates/            # Assessment and user interface templates
├── static/               # Static assets
├── data/                 # Dictionary and word-frequency resources
├── modelos_am/
│   ├── kaggle/           # Elementary-school model artifacts
│   └── uol/              # High-school model artifacts
├── manage.py
└── requirements.txt
```

## Getting started

### Prerequisites

- Git and Python (Python 3.11 is a suggested starting point for the pinned dependencies; the repository does not specify an exact interpreter version).
- Internet access to install dependencies, including the Portuguese spaCy model referenced in `requirements.txt`.
- Windows is the recommended environment for the current implementation because some resource and model paths use Windows-style separators.

### Installation and execution (Windows PowerShell)

```powershell
git clone https://github.com/GuiBarao/Avaliacao-Automatica-de-Textos.git
cd Avaliacao-Automatica-de-Textos
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. Run the application from the repository root so relative model and data paths resolve correctly. The model artifacts are included in the repository. Use only trusted serialized model files, as joblib deserialization can execute code.

### Usage

1. Register a user and sign in.
2. Open the profile and select an assessment criterion and corpus. New profiles default to general assessment and the elementary-school corpus.
3. Return to the home page, submit an essay and optionally provide a label.
4. Review the predicted score and access the submission history from the profile.

## Application routes

The application uses Django views and session authentication, not a standalone REST API.

| Method | Route | Purpose |
| --- | --- | --- |
| GET | `/` | Assessment page |
| POST | `/submeter_texto` | Submit text and return predicted score |
| GET / POST | `/cadastro/` | Registration |
| GET / POST | `/login/` | Login |
| GET | `/perfil/` | User profile |
| POST | `/ajustar_criterios` | Update assessment criterion |
| POST | `/ajustar_corpus` | Update corpus |
| GET | `/perfil/historico/` | History page |
| GET | `/perfil/historico/get_historico/` | Retrieve the signed-in user's history as JSON |

## Research and engineering context

The project demonstrates the integration of an NLP and machine learning pipeline into a conventional web application: feature extraction, model selection, inference, persistence and presentation. The predicted score is an estimate derived from the selected model and corpus, not a definitive human assessment. Training methodology and evaluation results belong to the companion research repository.

## Current scope and future improvements

This is a research prototype, not a production-ready educational assessment service. Before deployment, the project would benefit from:

- Cross-platform resource paths using `pathlib`.
- Externalized configuration, disabled debug mode and production deployment settings.
- Explicit authentication and CSRF protection for assessment and profile-update endpoints.
- Stronger request validation and consistent HTTP error responses.
- Automated tests covering feature extraction, model inference and user workflows.
- A documented privacy and data-retention policy for submitted essays.

Use synthetic or appropriately anonymized texts when demonstrating the application.

## Author

Guilherme Barão Machado Xavier — undergraduate research project in Information Systems, UEMS (PIBIC).

[GitHub profile](https://github.com/GuiBarao) · [Companion research repository](https://github.com/GuiBarao/Machine-Learning-for-Automated-Essay-Scoring)
