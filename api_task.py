import requests

url = "https://catfact.ninja/fact"

response = requests.get(url)

data = response.json()

print("\n🐱 Random Cat Fact")
print("--------------------")
print(data["fact"])