# 📊 5Paisa Stock Data Scraper & Analysis  
**Bluestock Fintech – Internship Project**

---

## 👤 Author  
**Name:** Vansh Gupta  
**Internship Role:** Software Development Intern (SDE)  
**Offer Letter ID:** BFSD152765  
**Email:** officialvansh200@gmail.com  

---

## 📌 Project Overview

This project was developed as part of the **Bluestock Fintech internship**.  
The goal of this project is to design and implement a system capable of extracting stock-related data from the **5Paisa platform**, processing it into a structured format, validating important attributes, and exporting the results into an Excel file for analysis.

The project demonstrates:
- Web scraping using browser automation
- Handling of dynamically loaded content
- Data cleaning and validation
- Modular project architecture
- Professional documentation and reporting

---

## 🎯 Objectives

- Extract stock listing data from the 5Paisa website
- Handle dynamic web content loading
- Validate company logo URLs
- Export structured data into Excel format
- Maintain clean and modular code structure
- Provide complete technical documentation and reports

---

## 🏗️ Project Architecture

## 📁 Project Architecture

The project follows a modular and scalable structure:

```text
5paisa_scraper/
│
├── scraper/
│   ├── run_scraper.py        # Main scraper execution script
│   └── test_api.py           # API testing utility
│
├── frontend/
│   ├── index.html            # Frontend entry point
│   ├── style.css             # Frontend styling
│   └── app.js                # Frontend logic
│
├── backend/
│   ├── app.py                # Backend application logic
│   └── requirements.txt     # Backend dependencies
│
├── api/
│   ├── main.py               # API entry point
│   └── routes.py             # API route definitions
│
├── database/
│   └── schema.sql            # Database schema
│
├── docs/
│   └── Technical_Documentation.pdf
│
├── reports/
│   └── Daily_Reports.pdf
│
├── requirements.txt          # Project-wide dependencies
├── README.md                 # Project documentation
└── venv/                     # Virtual environment


---

## 🛠️ Technology Stack

- **Programming Language:** Python  
- **Web Automation:** Playwright  
- **Data Processing:** Pandas  
- **Data Export:** Excel (.xlsx)  
- **Frontend:** HTML, CSS, JavaScript  
- **Backend:** Python  
- **Database:** SQL  
- **Version Control:** Git & GitHub  

---

## ⚙️ Setup Instructions (Local Execution)

> ⚠️ This project is intended for **local execution only** due to browser automation constraints.

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/5paisa_scraper.git
cd 5paisa_scraper

2️⃣ Create and Activate Virtual Environment
python3 -m venv venv
source venv/bin/activate

3️⃣ Install Dependencies
pip install -r requirements.txt
playwright install

4️⃣ Run the Scraper
python -m scraper.run_scraper


📤 Output
	•	Generates an Excel (.xlsx) file containing:
	•	Company Name
	•	Stock Symbol
	•	Logo URL (validated)
	•	Duplicate records are removed
	•	Invalid or unreachable logo URLs are filtered out

   🖼️ Logo Validation Methodology

Logo validation is performed by:
	•	Sending HTTP requests to each logo URL
	•	Checking accessibility and response status
	•	Retaining only valid and reachable URLs

This ensures better data quality and reliability.


⚠️ Limitations & Challenges
	•	The 5Paisa website uses dynamic content loading
	•	Public APIs for bulk stock data are restricted or protected
	•	Due to these constraints, the scraper currently collects data from a single visible tab (30 rows)

These limitations are transparently documented, and the architecture allows future upgrades using official APIs.

⸻

📄 Documentation & Reports
	•	Technical Documentation: Detailed system design and implementation explanation (PDF)
	•	Daily Reports: Day-wise progress documentation (10 pages, PDF)

Both documents are included in this repository.

📌 Note on Deployment

This project uses Playwright-based browser automation and therefore is not deployed as a live website.

To run the project:
	•	Clone the repository
	•	Execute locally using terminal commands

This approach follows industry best practices for automation and scraping projects.

⸻

✅ Conclusion

This project demonstrates an end-to-end workflow for data extraction, validation, processing, and reporting.
It reflects practical problem-solving skills, clean coding practices, and professional documentation aligned with real-world software development standards.
