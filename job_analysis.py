import requests
from bs4 import BeautifulSoup
import pandas as pd

# Example URL
url = "https://example.com/jobs"

response = requests.get(url)

soup = BeautifulSoup(response.text, 'html.parser')

# Sample extracted job data
jobs = []

for i in range(5):
    jobs.append({
        'Job Title': f'Data Analyst {i+1}',
        'Company': f'Company {i+1}',
        'Location': 'Germany'
    })

# Create DataFrame
df = pd.DataFrame(jobs)

# Display data
print(df)

# Save to CSV
df.to_csv('jobs_data.csv', index=False)

print("Job data saved successfully.")
