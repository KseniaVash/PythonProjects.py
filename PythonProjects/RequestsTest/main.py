import requests

URL = 'https://api.pokemonbattle.ru/v2'

headers = {
    'trainer_token' : '17825a6cfa517708b80dad144ef252a6',
    'Content-Type': 'application/json'
    }
body_registration = {
    "name": "Бульбазавр",
    "photo_id": 12
}

body_confirmation = {
    "pokemon_id": "373896",
    "name": "New Name",
    "photo_id": 2
}

body_pokeball = {
    "pokemon_id": "373896"
}

'''respons = requests.post(url = f'{URL}/pokemons', headers = headers,  json = body_registration)
print(respons.text)'''

'''respons_confirmation = requests.put(url = f'{URL}/pokemons', headers = headers, json = body_confirmation)
print(respons_confirmation.text)'''

respons_pokeball = requests.post(url = f'{URL}/trainers/add_pokeballpip', headers = headers, json = body_pokeball)
print(respons_pokeball.text)

