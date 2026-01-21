import requests
def consultar_pokemon():
	url= "https://pokeapi.co/api/v2/pokemon/charmeleon"
	try:
		response = requests.get(url,timeout=5)
		if response.status_code==404:
			print("Error 404 pokemon no encontrado")
			return
		data = response.json()	
		print(f"Nombre: {data.get('name')}")  
		print(f"Peso: {data.get('weight')}")
		print(f"Altura: {data.get('height')}")
	except requests.exception.Timeout:
		print("La Petición tomo mas tiempo de lo esperado :C")	
consultar_pokemon()