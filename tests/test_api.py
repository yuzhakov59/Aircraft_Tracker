import pytest
from unittest.mock import patch, Mock
from src.api import APIAdapter


MOCK_OPENSTREETMAP_RESPONSE = [
    {
        "boundingbox": ["40.909", "41.919", "28.151", "29.311"]
    }
]

MOCK_OPENSKY_RESPONSE = {
    "states": [
        {
            "icao24": "a3a24f",
            "callsign": "AFR273 ",
            "origin_country": "France",
            "time_position": 1678886400,
            "last_contact": 1678886420,
            "longitude": 28.599998,
            # ... другие поля
        }
    ]
}

@pytest.fixture
def api_adapter():
    """Создает экземпляр APIAdapter для каждого теста."""
    return APIAdapter()

@patch('requests.get')
def test_get_aeroplanes_no_data(mock_get, api_adapter):
    """
    Тестирует случай, когда OpenStreetMap не возвращает данных.
    """
    mock_response_osm = Mock()
    mock_response_osm.json.return_value = [] # Пустой ответ
    mock_response_osm.raise_for_status.return_value = None

    mock_get.return_value = mock_response_osm

    country_to_test = "NonExistentCountry"
    with pytest.raises(IndexError):
        api_adapter.get_aeroplanes(country_to_test)
