import requests

def consultar_pokemon():
        url= "https://pokeapi.co/api/v2/pokemon/charmeleon"
        
        response = requests.get(url)
        data = response.json()
    
        print(f"Nombre: {data.get('name')}")  
        print(f"Peso: {data.get('weight')}")
        print(f"Altura: {data.get('height')}")

consultar_pokemon()
