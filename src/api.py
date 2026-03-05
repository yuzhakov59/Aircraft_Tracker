from requests import get
from abc import ABC, abstractmethod


class api_abc(ABC):

    @abstractmethod
    def get_aeroplanes(self):
        pass


class APIAdapter(api_abc):

    def __init__(self) -> None:
        self.__openstreetmap_url = 'https://nominatim.openstreetmap.org/search'
        self.__opensky_url = 'https://opensky-network.org/api/states/all?'
        self.aeroplanes = None

    def get_aeroplanes(self, country: str) -> None:

        headers_nominatim = {
            'User-Agent': 'test-app/1.0',
        }

        params_nominatim = {
            'country': country,
            'format': 'json',
            'limit': 1,
        }

        response = get(url=self.__openstreetmap_url, params=params_nominatim, headers=headers_nominatim)

        data = response.json()

        geo_coordinates = data[0].get('boundingbox')

        params = {
            'lamin': geo_coordinates[0],
            'lamax': geo_coordinates[1],
            'lomin': geo_coordinates[2],
            'lomax': geo_coordinates[3],
        }

        response = get(url=self.__opensky_url, params=params)

        self.aeroplanes = response.json()

        return self.aeroplanes
