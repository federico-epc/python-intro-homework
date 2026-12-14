# warmup 3

import requests
import os

url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"

# Get API key from environment variable
api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

headers = {
    "Authorization": f"Bearer {api_key}"
}

countries = requests.get(url, headers=headers)

if countries.status_code == 200:
    data = countries.json()
    data_list = data["data"]["objects"]

    for item in data_list[:10]:
        print(item["names"]["common"])
else:
    print("Error:", countries.status_code)
