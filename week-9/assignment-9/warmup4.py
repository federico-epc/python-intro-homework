# Warpup 4

import requests

try:
    url = "https://thisurldoesnotexist.example.com"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        print(data)
    else:
       print(f"Request failed: status {response.status_code}")

except requests.exceptions.RequestException as e:
    print(f"Network error: {e}")