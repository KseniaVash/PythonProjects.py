import requests
import pytest

URL = 'https://api.pokemonbattle.ru/v2'
headers = {
    'trainer_token' : '17825a6cfa517708b80dad144ef252a6',
    'Content-Type': 'application/json'
    }
TRAINER_ID = '38142'

def test_status_code ():
    response = requests.get(url = f'{URL}/pokemons', params = {'trainer_id' : TRAINER_ID})
    assert response.status_code == 200

def test_part_of_response ():
    response_name = requests.get(url = f'{URL}/pokemons', params = {'trainer_id' : TRAINER_ID})
    assert response_name.json()["data"][0]["name"] == 'New Name'

def test_trainer_name ():
    response_trainer_name = requests.get(url = f'{URL}/trainers', params = {'trainer_id' : TRAINER_ID})
    assert response_trainer_name.json()["data"][0]["trainer_name"] == 'Лев Леонардович'

@pytest.mark.parametrize ('key, value', [('trainer_name', 'Лев Леонардович'), ('id', TRAINER_ID), ('trainer_name', 'Лев Леонардович')])
def test_parametrize (key, value):
    response_parametrize = requests.get(url = f'{URL}/trainers', params = {'trainer_id' : TRAINER_ID})
    assert response_parametrize.json()["data"][0][key] == value 