import requests
from bs4 import BeautifulSoup

def fetch_case_data(case_type, case_number, year):
    # Simulate court scraping
    url = "https://delhihighcourt.nic.in/some_endpoint"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    
    data = {
        "parties": "John Doe vs State",
        "filing_date": "2023-01-01",
        "next_hearing": "2025-08-15",
        "order_link": "https://example.com/order.pdf"
    }
    return data, response.text