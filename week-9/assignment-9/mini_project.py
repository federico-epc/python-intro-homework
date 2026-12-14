
# mini_project

import requests
import os

# Fetch countries from the API

url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"

# Get API key from environment variable
api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

if not api_key:
    raise ValueError("RESTCOUNTRIES_API_KEY environment variable is not set.")

headers = {
    "Authorization": f"Bearer {api_key}"
}

try:
    response = requests.get(url, headers=headers)
    response.raise_for_status()

    data = response.json()

    # Create an empty list to store country dictionaries
    countries = []

    # Go through each country in the API response
    for item in data["data"]["objects"]:

        # Extract the capital name from the capitals list
        capitals = item.get("capitals", [])

        if capitals and isinstance(capitals, list):
            capital = capitals[0].get("name", "N/A")
        else:
            capital = "N/A"

        country = {
            "name": item["names"]["common"],
            "capital": capital,
            "region": item.get("region", "N/A"),
            "population": item.get("population", 0)
        }

        countries.append(country)

except requests.exceptions.RequestException as e:
    print("Error connecting to the API:", e)
    exit()

except (KeyError, ValueError) as e:
    print("Error processing API data:", e)
    exit()


# Display the menu

while True:

    print("\n=== Country Explorer ===")
    print("1. Search by name")
    print("2. Filter by region")
    print("3. Quit")

    choice = input("Choose an option (1-3): ")


    # OPTION 1: Search by country name

    if choice == "1":

        search_term = input("Search: ").lower()

        found = False

        for country in countries:

            if search_term in country["name"].lower():

                print(
                    f'{country["name"]} — '
                    f'Capital: {country["capital"]} | '
                    f'Region: {country["region"]} | '
                    f'Population: {country["population"]:,}'
                )

                found = True

        if not found:
            print("Country not found.")


    # OPTION 2: Filter by region

    elif choice == "2":

        region_name = input("Enter region: ").lower()

        # Find countries belonging to the selected region
        filtered_countries = []

        for country in countries:

            if country["region"].lower() == region_name:
                filtered_countries.append(country)

        # Define a function to get population
        def get_population(country):
            return country["population"]

        # Sort countries by population (largest first)
        filtered_countries.sort(
            key=get_population,
            reverse=True
        )

        if filtered_countries:

            for country in filtered_countries:

                print(
                    f'{country["name"]} — '
                    f'Capital: {country["capital"]} | '
                    f'Population: {country["population"]:,}'
                )

        else:
            print("No countries found in that region.")


    # OPTION 3: Quit

    elif choice == "3":

        print("Goodbye!")
        break

    else:
        print("Invalid option. Please choose 1, 2, or 3.")
