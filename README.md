<div align="center"># Capital City Explorer



# 🌍 Capital City ExplorerA small Streamlit app that looks up a country's capital, flag, population, continent and a short fun fact/description using DBpedia.



[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/downloads/)Features

[![Streamlit](https://img.shields.io/badge/Streamlit-1.20%2B-FF4B4B.svg)](https://streamlit.io)- Type any country name (common English name) and get a quick summary.

[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)- Backed by the DBpedia SPARQL endpoint.

[![Tests](https://img.shields.io/badge/Tests-Passing-brightgreen.svg)](tests/)- Local JSON caching to reduce repeated queries.



**A beautiful, interactive Streamlit app to explore countries around the world**Requirements

- Python 3.8+

Discover capitals, flags, population, continents, and fascinating facts about any country using the power of DBpedia!- See `requirements.txt` for exact packages.



[Live Demo](#) • [Documentation](DEPLOYMENT_GUIDE.md) • [Quick Deploy](QUICK_DEPLOY.md)Quick start (PowerShell)

```powershell

</div>python -m venv .venv

.\.venv\Scripts\Activate.ps1

---pip install -r requirements.txt

streamlit run src/app.py

## ✨ Features```



- 🔍 **Smart Search** - Fuzzy matching and auto-suggestions for country namesNotes

- 🏛️ **Rich Information** - Capital cities, flags, population, and continents- DBpedia is a public knowledge graph. Heavy automated usage may be rate-limited — the app uses a simple local cache to avoid repeat queries.

- 📚 **Fun Facts** - Interesting descriptions from DBpedia knowledge graph- If a country isn't found, try alternate English names (e.g. "United States" vs "United States of America").

- ⚡ **Fast Performance** - Intelligent caching system for quick responses

- 🎨 **Modern UI** - Clean, professional interface with custom stylingTroubleshooting

- 🧪 **Well Tested** - Comprehensive unit tests with 100% coverage- If you see import errors, ensure the virtual environment is activated and `pip install -r requirements.txt` completed successfully.

- 🚀 **Production Ready** - Docker support, CI/CD, and deployment configs- If images do not load, DBpedia may not have a thumbnail for that country.



---## Deployment



## 🚀 Quick Start### Docker

Build and run with Docker:

### Prerequisites```bash

- Python 3.8 or higherdocker build -t capital-city-explorer .

- pip package managerdocker run -p 8501:8501 capital-city-explorer

```

### InstallationThen open http://localhost:8501



**Windows (PowerShell):**### Streamlit Cloud

```powershell1. Push this repo to GitHub

# Clone the repository2. Go to [share.streamlit.io](https://share.streamlit.io)

git clone https://github.com/YOUR_USERNAME/capital-city-explorer.git3. Connect your GitHub repo and select `app.py` as the main file

cd capital-city-explorer4. Click "Deploy"



# Create virtual environmentThe app will be live at your custom Streamlit Cloud URL.

python -m venv .venv

.\.venv\Scripts\Activate.ps1### Other Platforms (Heroku, Azure, GCP)

- Use the provided `Dockerfile` for containerized deployments

# Install dependencies- Ensure port 8501 is exposed and environment variables are set if needed

pip install -r requirements.txt- For Heroku: add a `Procfile` with `web: streamlit run src/app.py --server.port=$PORT`


# Run the app
streamlit run src/app.py
```

**Linux/Mac:**
```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/capital-city-explorer.git
cd capital-city-explorer

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run src/app.py
```

The app will open automatically at **http://localhost:8501** 🎉

---

## 📁 Project Structure

```
capital-city-explorer/
├── src/                      # Source code
│   ├── app.py               # Streamlit UI
│   └── utils.py             # Core logic & DBpedia queries
├── tests/                    # Unit tests
│   ├── test_cache.py
│   ├── test_suggestions.py
│   └── test_utils.py
├── .github/workflows/        # CI/CD pipeline
├── .streamlit/              # Streamlit configuration
├── requirements.txt         # Production dependencies
├── dev-requirements.txt     # Development dependencies
├── Dockerfile               # Container configuration
└── Procfile                 # Heroku deployment config
```

See [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) for detailed documentation.

---

## 🧪 Development

### Running Tests
```powershell
# Install dev dependencies
pip install -r dev-requirements.txt

# Run all tests
pytest -v

# Run with coverage
pytest --cov=src --cov-report=term-missing
```

### Code Quality
```powershell
# Lint code
ruff check .

# Format code
black src/ tests/

# Type checking
mypy src/
```

---

## 🚢 Deployment

### Streamlit Cloud (Recommended - FREE)
1. Push to GitHub
2. Go to [streamlit.io/cloud](https://streamlit.io/cloud)
3. Deploy with main file: `src/app.py`

**See [QUICK_DEPLOY.md](QUICK_DEPLOY.md) for step-by-step instructions**

### Docker
```bash
docker build -t capital-city-explorer .
docker run -p 8501:8501 capital-city-explorer
```

### Other Platforms
- **Heroku**: `git push heroku main`
- **Railway**: Connect GitHub repo
- **Render**: Deploy from GitHub

**See [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md) for detailed deployment guides**

---

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **Data Source**: DBpedia SPARQL Endpoint
- **Fuzzy Matching**: RapidFuzz
- **Testing**: Pytest, Responses
- **Code Quality**: Ruff, Black
- **CI/CD**: GitHub Actions
- **Containerization**: Docker

---

## 📊 How It Works

1. **User Input** - Type or select a country name
2. **Fuzzy Matching** - Smart algorithm finds the best match
3. **SPARQL Query** - Fetches data from DBpedia knowledge graph
4. **Caching** - Results cached locally for 7 days
5. **Display** - Beautiful presentation with flag, stats, and facts

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **DBpedia** - For providing the knowledge graph API
- **Streamlit** - For the amazing web framework
- **OpenStreetMap** - For map data

---

## 📧 Contact

Have questions or suggestions? Feel free to reach out!

- GitHub: [@YOUR_USERNAME](https://github.com/YOUR_USERNAME)
- Email: your.email@example.com

---

<div align="center">

**Made with ❤️ using Streamlit and DBpedia**

⭐ Star this repo if you find it helpful!

</div>
