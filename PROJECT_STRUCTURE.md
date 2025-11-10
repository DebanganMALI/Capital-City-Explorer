# Capital City Explorer - Project Structure

## Overview
This project has been reorganized with a clean `src/` folder structure for better organization and maintainability.

## Directory Structure

```
Nation-Fact-Explorer/
├── src/                        # Source code
│   ├── __init__.py            # Makes src a Python package
│   ├── app.py                 # Streamlit UI entry point
│   └── utils.py               # DBpedia queries, caching, fuzzy matching
│
├── tests/                      # Unit tests
│   ├── test_cache.py          # Cache persistence and TTL tests
│   ├── test_suggestions.py    # Fuzzy matching and alias tests
│   └── test_utils.py          # DBpedia query parsing tests
│
├── .streamlit/                 # Streamlit configuration
│   └── config.toml            # App theme and settings
│
├── .github/                    # CI/CD configuration
│   └── workflows/
│       └── ci.yml             # Automated linting and testing
│
├── .venv/                      # Python virtual environment
│
├── requirements.txt            # Production dependencies
├── dev-requirements.txt        # Development dependencies (pytest, ruff, black)
│
├── Dockerfile                  # Container configuration for deployment
├── .dockerignore              # Files to exclude from Docker image
├── Procfile                   # Heroku deployment configuration
│
├── cache.json                 # DBpedia query cache (auto-generated)
├── countries_index.json       # Country list cache (auto-generated)
├── app.log                    # Application logs (auto-generated)
│
└── README.md                  # Setup and deployment instructions
```

## Running the Application

```powershell
# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Run the app (note the new path)
streamlit run src/app.py
```

## Running Tests

```powershell
# All tests
pytest -v

# Specific test file
pytest tests/test_cache.py -v

# With coverage
pytest --cov=src --cov-report=term-missing
```

## Linting & Formatting

```powershell
# Check code style
ruff check .

# Auto-fix issues
ruff check --fix .

# Format code
black src/ tests/
```

## Key Changes from Previous Structure

### Before:
```
Nation-Fact-Explorer/
├── app.py              # ❌ Root level
├── utils.py            # ❌ Root level
└── tests/
```

### After:
```
Nation-Fact-Explorer/
├── src/                # ✅ Organized in src folder
│   ├── app.py
│   └── utils.py
└── tests/
```

## Import Path Changes

All imports have been updated to use the `src.` prefix:

**Old:**
```python
from utils import get_country_info
import utils
```

**New:**
```python
from src.utils import get_country_info
import src.utils as utils
```

## Deployment Updates

- **Dockerfile**: Updated to `COPY src/ ./src/` and `CMD ["streamlit", "run", "src/app.py", ...]`
- **Procfile**: Updated to `web: streamlit run src/app.py ...`
- **README.md**: Updated run commands to use `src/app.py`

## Testing Status

✅ All 6 tests passing
✅ Ruff linting passes
✅ Black formatting compliant
✅ CI/CD pipeline configured
