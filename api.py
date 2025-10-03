import requests

user_request = input('Please, enter pokemon ID or name: ')
response = requests.get(f'https://pokeapi.co/api/v2/pokemon/{user_request}/')

if response.status_code != 200:
    print("Wrong name or ID...")
else:
    data = response.json()
    name = data.get("name")
    height = data.get("height")
    weight = data.get("weight")
    base_experience = data.get("base_experience")
    abilities = [ability["ability"]["name"] for ability in data.get("abilities", [])]
    print(f"Pokemon {name}: height - {height}, weight - {weight}, base experience - {base_experience}, abilities - {', '.join(abilities)}")
    