# HSR Motors - Lead Management System

A web-based CRM application built for car dealerships to manage customer leads, track sales interactions, and analyze performance.

## Overview

The HSR Motors Lead Management System helps sales teams capture leads, manage follow-ups, and monitor conversions in one centralized platform. It replaces scattered spreadsheets with a structured workflow for lead tracking and sales management.

## Key Features

### Lead Management

* View and search all leads in a structured table
* Filter leads by source, status, and assigned salesperson
* Add new leads with duplicate phone number detection
* Update lead status through the sales pipeline

### Lead Details

* Complete customer profile view
* Interaction timeline with timestamps
* Sales notes and follow-up tracking
* Lead scoring (Hot / Warm / Cold)

### Assignment & Follow-ups

* Assign leads to sales team members
* Schedule follow-up reminders
* Configure auto-assignment rules based on lead source

### Analytics Dashboard

* Total leads and conversion metrics
* Lead source distribution
* Sales funnel visualization
* Salesperson performance comparison
* Daily lead generation trends

## Tech Stack

* **Frontend / App Framework:** Streamlit
* **Data Processing:** Pandas
* **Visualization:** Plotly
* **Storage:** CSV-based dataset

## Project Structure

```
LMS/
│
├── app.py
├── requirements.txt
│
├── data/
│   └── leads.csv
│
├── pages/
│   ├── 1_Lead_List.py
│   ├── 2_Lead_Details.py
│   ├── 3_Lead_Management.py
│   └── 4_Dashboard.py
│
└── utils/
    └── lead_functions.py
```

## Installation

### 1. Clone the Repository

```
git clone https://github.com/your-username/hsr-motors-lms.git
cd hsr-motors-lms
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Run the Application

```
streamlit run app.py
```

The application will start at:

```
http://localhost:8501
```

## Lead Lifecycle

```
New → Contacted → Interested → Test Drive Scheduled → Negotiation → Closed Won / Closed Lost
```

## Future Improvements

* WhatsApp integration for customer communication
* Email notifications for follow-ups
* Document upload and storage
* Payment tracking and booking management
* Mobile-friendly version of the application

## Author

Vansh Raipurkar
Product Analyst Assignment

---

HSR Motors Lead Management System
