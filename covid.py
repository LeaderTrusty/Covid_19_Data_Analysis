
import json
import pandas as pd
import country_converter as coco


def country_to_continent(country_name):
    """This function takes a country name and returns the continent name."""
    try:
        # Convert country name to continent name
        if country_name == "Diamond Princess" or country_name == "MS Zaandam":
            return "Others"
        country_continent_name = coco.convert(names=country_name, to="continent")
        # If country name is not found, return 'Others'
        if country_continent_name == "not found":
            return "Others"
        return country_continent_name
    except:
        return "Others"


def count(data):
    """This function takes a file path and returns the total number of
    confirmed, deaths, recovered and active cases for each continent."""
    # Read the data from the file
    df = pd.read_csv(data)
    # Fill missing values with 0
    df.fillna(0, inplace=True)
    # Remove rows with missing values
    df = df[df["Confirmed"] == df["Deaths"] + df["Recovered"] + df["Active"]]
    # Convert country name to continent name
    df["Continent"] = df["Country_Region"].apply(country_to_continent)
    # Convert data type to int
    df[["Confirmed", "Deaths", "Recovered", "Active"]] = df[
        ["Confirmed", "Deaths", "Recovered", "Active"]
    ].astype(int)
    # Select columns of interest and change them into dictionary
    df = df[["Continent", "Confirmed", "Deaths", "Recovered", "Active"]]
    result = df.groupby("Continent").sum().to_dict()
    # Add total for each continent
    for key in result.keys():
        result[key]["Total"] = sum(result[key].values())
    return json.dumps(result)

    # Assuming 'cases_country.csv' is the file in your directory
if __name__ == "__main__":
    filepath = "cases_country.csv"
    result_json = count(filepath)
    print(result_json)
