# Court-Data Fetcher & Mini-Dashboard

## ✅ Court Chosen
Delhi High Court  
Official Website: https://delhihighcourt.nic.in/

## 🧩 Project Features
- Simple form for case input
- Scrapes case metadata & most recent orders
- Displays parsed info + downloadable PDF
- Stores query history in SQLite
- Bootstrap-based responsive UI

## 🧪 CAPTCHA Strategy

Delhi High Court may show view-state tokens or CAPTCHA-like challenges.  
For this demo:
- We use a placeholder HTML fetch to simulate scraping  
- In future: headless browser (Playwright), or integrate manual token input

### 🧪 Sample Test Case
Try using the following test case in the UI:

- Case Type: `WPC`  
- Case Number `1234`  
- Filing Year `2024`

You will receive simulated output like:

- Parties John Doe vs State  
- Filing Date 2023-01-01  
- Next Hearing 2025-08-15  
- Latest Order Link [Sample PDF](#)

---

## ⚙️ Setup Instructions
```bash
# Step 1: Clone repo
git clone https://github.com/YOUR_USERNAME/court-data-fetcher.git
cd court-data-fetcher

# Step 2: Create virtual environment
python -m venv venv
# Activate:
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Step 3: Install dependencies
pip install -r requirements.txt

# Step 4: Run the app
python run.py

# Step 5: 
Visit http://127.0.0.1:5000
