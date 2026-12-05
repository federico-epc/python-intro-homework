# warmup 3

import requests

url = "https://api.restcountries.com/countries/v5/region/Europe?response_fields=names.common,population"
headers = {"Authorization":"Bearer rc_live_879821d6a8f7431c967e055d04f2cf6c"}
countries = requests.get(url,headers=headers)

if countries.status_code == 200:
    data = countries.json()
    data_list=data["data"]["objects"]
    for item in data_list[:10]:
        print(item["names"]["common"])
else:
    print("Error:", countries.status_code)