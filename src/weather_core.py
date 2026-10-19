"""Offline weather-provider boundary; network adapters can be added later."""
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Weather:
    location: str
    temperature_c: float
    condition: str


class WeatherProvider(Protocol):
    def fetch(self, location: str) -> Weather: ...


class MockWeatherProvider:
    def __init__(self, weather: Weather | None = None) -> None:
        self.weather = weather or Weather("fixture", 20.0, "clear")

    def fetch(self, location: str) -> Weather:
        if not location.strip():
            raise ValueError("location must not be empty")
        return Weather(location.strip(), self.weather.temperature_c, self.weather.condition)
