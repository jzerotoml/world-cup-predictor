import requests

url = "http://127.0.0.1:5000/simular"

data = {
    "equipo_a": "Spain",
    "equipo_b": "Brazil"
}

response = requests.post(url, json=data)

print(response.json())