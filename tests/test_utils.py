import responses
import os
import sys

# ensure project root is on sys.path so tests can import from src
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.utils import get_country_info


SAMPLE_SPARQL_RESPONSE = {
    "head": {
        "vars": [
            "country",
            "label",
            "capitalLabel",
            "population",
            "flag",
            "continentCategory",
            "abstract",
        ]
    },
    "results": {
        "bindings": [
            {
                "country": {"type": "uri", "value": "http://dbpedia.org/resource/Mali"},
                "label": {"type": "literal", "xml:lang": "en", "value": "Mali"},
                "capitalLabel": {
                    "type": "literal",
                    "xml:lang": "en",
                    "value": "Bamako",
                },
                "population": {"type": "literal", "value": "20250834"},
                "flag": {"type": "uri", "value": "https://example.org/mali.png"},
                "continentCategory": {
                    "type": "uri",
                    "value": "http://dbpedia.org/resource/Category:Countries_in_Africa",
                },
                "abstract": {
                    "type": "literal",
                    "xml:lang": "en",
                    "value": "Mali is a landlocked country in West Africa.",
                },
            }
        ]
    },
}


@responses.activate
def test_get_country_info_mali(monkeypatch, tmp_path):
    # Ensure cache file is isolated to tmp_path
    cache_file = tmp_path / "cache.json"
    monkeypatch.setattr("src.utils.CACHE_FILE", str(cache_file))
    
    # register DBpedia SPARQL endpoint mock
    responses.add(
        responses.GET,
        "https://dbpedia.org/sparql",
        json=SAMPLE_SPARQL_RESPONSE,
        status=200,
    )

    info = get_country_info("Mali")
    assert info is not None
    assert info["name"] == "Mali"
    assert info["capital"] == "Bamako"
    assert info["population"] == 20250834
    assert "mali.png" in info["flag"]
    assert info["continent"] == "Africa"
    assert "Mali is a landlocked" in info["abstract"]
