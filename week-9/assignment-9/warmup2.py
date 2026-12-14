# Warmup 2
import requests

url = "https://api.agify.io/?name=michael"
response = requests.get(url)
data = response.json()

if response.status_code == 200:
    print("Name:", data["name"])
    print("Predicted age:", data["age"])

    birthday = data.get("birthday", "Not available.")
    print("Birthday:", birthday)

else:
    print("API request failed:", data.get("error", "Unknown error"))