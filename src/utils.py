import requests
import json
import os
import time
import unicodedata
import re
import logging
from typing import Optional, Dict, List, Tuple

try:
    from rapidfuzz import process, fuzz  # type: ignore
except Exception:
    process = None
    fuzz = None

# setup simple file logger
LOG_FILE = os.path.join(os.path.dirname(__file__), "app.log")
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

CACHE_FILE = os.path.join(os.path.dirname(__file__), "cache.json")
CACHE_TTL = 7 * 24 * 3600  # 7 days
COUNTRIES_FILE = os.path.join(os.path.dirname(__file__), "countries_index.json")
COUNTRIES_TTL = 30 * 24 * 3600  # 30 days for index

# Small alias map for common country-name variants -> DBpedia label likely to match
ALIASES = {
    "usa": "United States",
    "us": "United States",
    "united states of america": "United States",
    "ivory coast": "Côte d'Ivoire",
    "cote d ivoire": "Côte d'Ivoire",
    "south korea": "South Korea",
    "north korea": "North Korea",
    "uk": "United Kingdom",
    "britain": "United Kingdom",
    "russia": "Russia",
    "venezuela": "Venezuela",
}


def normalize_text(s: str) -> str:
    """Normalize text for fuzzy matching: lower, remove diacritics, collapse whitespace and punctuation."""
    if not s:
        return ""
    s = s.strip().lower()
    # remove diacritics
    s = unicodedata.normalize("NFKD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    # replace punctuation with spaces
    s = re.sub(r"[^\w\s]", " ", s)
    # fallback: remove common punctuation manually for Python's limited regex support on Windows
    s = re.sub(r"[\-_,.'\"()]", " ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def find_best_country_match(name: str, threshold: int = 75) -> Optional[str]:
    """Try to find the best country label for `name`.

    Returns the matched DBpedia label (string) if confidence >= threshold, otherwise None.
    Uses the alias map first, then rapidfuzz (if available), with a substring fallback.
    """
    if not name:
        return None
    key = name.strip().lower()
    # alias map
    if key in ALIASES:
        return ALIASES[key]

    items = build_country_index()
    if not items:
        return None

    labels = [label for label, uri in items]

    # use rapidfuzz for best match when available
    if process and fuzz:
        try:
            best = process.extractOne(name, labels, scorer=fuzz.WRatio)
            if best:
                label, score, _ = best
                if score >= threshold:
                    return label
        except Exception:
            pass

    # fallback: case-insensitive substring match
    low = name.lower()
    for label in labels:
        if low == label.lower():
            return label
    for label in labels:
        if low in label.lower() or label.lower() in low:
            return label

    return None


def _load_cache() -> Dict:
    try:
        if os.path.exists(CACHE_FILE):
            with open(CACHE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
    except Exception:
        return {}
    return {}


def _save_cache(cache: Dict):
    try:
        with open(CACHE_FILE, "w", encoding="utf-8") as f:
            json.dump(cache, f, ensure_ascii=False, indent=2)
    except Exception:
        pass


def _sparql_query(query: str) -> Dict:
    url = "https://dbpedia.org/sparql"
    headers = {"Accept": "application/sparql-results+json"}
    try:
        r = requests.get(
            url, params={"query": query, "format": "json"}, headers=headers, timeout=15
        )
        r.raise_for_status()
        return r.json()
    except Exception as e:
        logging.error(f"SPARQL query failed: {e}")
        raise


def build_country_index(force: bool = False) -> List[Tuple[str, str]]:
    """Build or load a local index of (label, uri) for countries from DBpedia.

    Returns a list of tuples [(label, uri), ...]
    """
    now = int(time.time())
    try:
        if os.path.exists(COUNTRIES_FILE) and not force:
            with open(COUNTRIES_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                if now - data.get("_ts", 0) < COUNTRIES_TTL:
                    return data.get("items", [])
    except Exception:
        pass

    q = """
    PREFIX dbo: <http://dbpedia.org/ontology/>
    PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
    SELECT DISTINCT ?country ?label WHERE {
      ?country a dbo:Country .
      ?country rdfs:label ?label .
      FILTER (langMatches(lang(?label),"EN")) .
    } LIMIT 1000
    """
    try:
        res = _sparql_query(q)
        binds = res.get("results", {}).get("bindings", [])
    except Exception:
        binds = []

    items: List[Tuple[str, str]] = []
    for b in binds:
        label = b.get("label", {}).get("value")
        uri = b.get("country", {}).get("value")
        if label and uri:
            items.append((label, uri))

    try:
        with open(COUNTRIES_FILE, "w", encoding="utf-8") as f:
            json.dump({"_ts": now, "items": items}, f, ensure_ascii=False)
    except Exception:
        pass

    return items


def suggest_countries(query: str, limit: int = 6) -> List[str]:
    """Return a list of suggested country labels for the query using fuzzy matching.

    If rapidfuzz is not available, falls back to a simple substring match.
    """
    query = (query or "").strip()
    if not query:
        return []

    items = build_country_index()
    labels = [label for label, uri in items]

    # try to use normalized matching: prefer rapidfuzz when available
    if process and fuzz:
        try:
            results = process.extract(query, labels, scorer=fuzz.WRatio, limit=limit)
            # results: List of tuples (label, score, index)
            return [r[0] for r in results if r[1] > 30]
        except Exception:
            pass

    # fallback to substring match on normalized strings
    qnorm = normalize_text(query)
    matches = []
    for label in labels:
        if qnorm in normalize_text(label):
            matches.append(label)
            if len(matches) >= limit:
                break
    return matches


def format_population(n: int) -> str:
    try:
        return f"{int(n):,}"
    except Exception:
        return str(n)


def get_country_info(name: str) -> Optional[Dict]:
    """Return a dict with keys: name, capital, population, flag, continent, abstract, dbpedia_uri

    Uses DBpedia SPARQL endpoint. Results are cached to a local JSON file for a short TTL.
    """
    if not name:
        return None
    key = name.strip().lower()
    cache = _load_cache()
    now = int(time.time())
    if key in cache and now - cache[key].get("_ts", 0) < CACHE_TTL:
        logging.info(f"Cache hit for '{name}'")
        return cache[key]["data"]

    logging.info(f"Cache miss for '{name}', querying DBpedia")

    safe = name.replace('"', '\\"')
    q = f"""
    PREFIX dbo: <http://dbpedia.org/ontology/>
    PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
    PREFIX dct: <http://purl.org/dc/terms/>
    SELECT DISTINCT ?country ?label ?capitalLabel ?population ?flag ?continentCategory ?abstract WHERE {{
      ?country a dbo:Country .
      ?country rdfs:label ?label .
      FILTER (langMatches(lang(?label),"EN")) .
      FILTER (lcase(str(?label)) = lcase("{safe}")) .
      OPTIONAL {{ ?country dbo:capital ?capital . ?capital rdfs:label ?capitalLabel . FILTER(langMatches(lang(?capitalLabel),"EN")) }}
      OPTIONAL {{ ?country dbo:populationTotal ?population }}
      OPTIONAL {{ ?country dbo:thumbnail ?flag }}
      OPTIONAL {{ ?country dct:subject ?continentCategory . FILTER(regex(str(?continentCategory), "Countries_in_(Africa|Asia|Europe|North_America|South_America|Oceania|Antarctica)", "i")) }}
      OPTIONAL {{ ?country dbo:abstract ?abstract . FILTER(langMatches(lang(?abstract),"EN")) }}
    }} LIMIT 1
    """

    try:
        res = _sparql_query(q)
        binds = res.get("results", {}).get("bindings", [])
    except Exception:
        binds = []

    # fallback: looser match using regex
    if not binds:
        q2 = f"""
        PREFIX dbo: <http://dbpedia.org/ontology/>
        PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
        PREFIX dct: <http://purl.org/dc/terms/>
        SELECT DISTINCT ?country ?label ?capitalLabel ?population ?flag ?continentCategory ?abstract WHERE {{
          ?country a dbo:Country .
          ?country rdfs:label ?label .
          FILTER (langMatches(lang(?label),"EN")) .
          FILTER regex(str(?label),"{safe}","i") .
          OPTIONAL {{ ?country dbo:capital ?capital . ?capital rdfs:label ?capitalLabel . FILTER(langMatches(lang(?capitalLabel),"EN")) }}
          OPTIONAL {{ ?country dbo:populationTotal ?population }}
          OPTIONAL {{ ?country dbo:thumbnail ?flag }}
          OPTIONAL {{ ?country dct:subject ?continentCategory . FILTER(regex(str(?continentCategory), "Countries_in_(Africa|Asia|Europe|North_America|South_America|Oceania|Antarctica)", "i")) }}
          OPTIONAL {{ ?country dbo:abstract ?abstract . FILTER(langMatches(lang(?abstract),"EN")) }}
        }} LIMIT 1
        """
        try:
            res = _sparql_query(q2)
            binds = res.get("results", {}).get("bindings", [])
        except Exception:
            binds = []

    if not binds:
        data = None
    else:
        b = binds[0]

        def v(k):
            return b.get(k, {}).get("value")

        population_raw = v("population")
        population = None
        if population_raw:
            try:
                population = int(float(population_raw))
            except Exception:
                population = None

        # Extract continent from category URL
        continent = None
        continent_cat = v("continentCategory")
        if continent_cat:
            import re

            match = re.search(
                r"Countries_in_(Africa|Asia|Europe|North_America|South_America|Oceania|Antarctica)",
                continent_cat,
                re.IGNORECASE,
            )
            if match:
                continent = match.group(1).replace("_", " ")

        data = {
            "dbpedia_uri": v("country"),
            "name": v("label") or name,
            "capital": v("capitalLabel"),
            "population": population,
            "flag": v("flag"),
            "continent": continent,
            "abstract": v("abstract"),
        }

    cache[key] = {"_ts": now, "data": data}
    try:
        _save_cache(cache)
    except Exception:
        pass

    return data


if __name__ == "__main__":
    print(get_country_info("Mali"))
