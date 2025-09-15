import requests
import pandas as pd

url = "https://content.fortune.com/wp-json/irving/v1/data/franchise-search-results"  # Fortune API

params = {
    "list_id": "2814608",   # Fortune 500 list
    "page": "1",
    "per_page": "1000"      # get all results
}

response = requests.get(url, params=params)
data = response.json()

# Convert to DataFrame
df = pd.DataFrame(data["items"])  
print(df.head())

# Save to CSV
df.to_csv("fortune500.csv", index=False)