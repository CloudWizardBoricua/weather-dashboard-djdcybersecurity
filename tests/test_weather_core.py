import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from weather_core import MockWeatherProvider


def test_mock_weather_provider_is_offline():
    result = MockWeatherProvider().fetch(" San Juan ")
    assert result.location == "San Juan"
    assert result.condition == "clear"


def test_blank_location_is_rejected():
    try:
        MockWeatherProvider().fetch(" ")
    except ValueError:
        pass
    else:
        raise AssertionError("blank locations should fail")
