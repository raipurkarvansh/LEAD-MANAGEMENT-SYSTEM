# 🚗 HSR Motors - Lead Management System

A comprehensive CRM application for car dealerships to manage leads, track customer interactions, and analyze sales performance.

## 📋 Features

### 1. Lead List
- View all leads in a searchable table
- Filter by source, status, and salesperson
- Add new leads with duplicate detection
- Quick search by name or phone number

### 2. Lead Details
- Complete customer information display
- Lead status management
- Interaction timeline tracking
- Sales notes with timestamps
- Lead scoring (Hot/Warm/Cold)

### 3. Lead Management
- Assign leads to salespeople
- Schedule follow-ups with reminders
- Bulk update lead status
- Auto-assignment rules configuration
- View upcoming follow-ups

### 4. Analytics Dashboard
- Total leads and conversion metrics
- Lead distribution by source (pie chart)
- Sales funnel visualization
- Salesperson performance comparison
- Daily lead generation trends
- Popular car models and cities

## 🛠️ Tech Stack

- **Frontend/App**: Streamlit
- **Data Processing**: Pandas
- **Visualizations**: Plotly
- **Data Storage**: CSV

## 📁 Project Structure

```
LMS/
│
├── app.py                          # Main application entry point
├── requirements.txt                # Python dependencies
│
├── data/
│   └── leads.csv                   # Lead database (CSV format)
│
├── pages/
│   ├── 1_Lead_List.py             # Lead listing and search
│   ├── 2_Lead_Details.py          # Individual lead details
│   ├── 3_Lead_Management.py       # Lead assignment and scheduling
│   └── 4_Dashboard.py             # Analytics and reports
│
└── utils/
    └── lead_functions.py          # Helper functions for lead operations
```

## 🚀 Installation & Setup

### Step 1: Install Python
Make sure you have Python 3.8 or higher installed on your system.

### Step 2: Install Dependencies
Open terminal/command prompt in the project directory and run:

```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
streamlit run app.py
```

The application will open automatically in your default browser at `http://localhost:8501`

## 📖 How to Use

### Getting Started
1. Launch the app using `streamlit run app.py`
2. The home page shows pending follow-ups and quick navigation
3. Use the sidebar to navigate between different modules

### Managing Leads

#### Adding a New Lead
1. Go to **Lead List** page
2. Expand "➕ Add New Lead" section
3. Fill in customer details:
   - Name, Phone, Email, City
   - Budget, Car Model, Lead Source
   - Assign to a salesperson
4. Click "Add Lead"
5. System will check for duplicate phone numbers

#### Viewing Lead Details
1. Go to **Lead List** page
2. Note the Lead ID you want to view
3. Navigate to **Lead Details** page
4. Select the Lead ID from dropdown
5. View complete information, timeline, and notes

#### Updating Lead Status
1. Go to **Lead Details** page
2. Select the lead
3. Choose new status from dropdown
4. Click "Update Status"

Status flow:
```
New → Contacted → Interested → Test Drive Scheduled → Negotiation → Closed Won/Lost
```

#### Assigning Leads
1. Go to **Lead Management** page
2. Select "👤 Assign Salesperson" tab
3. Choose lead and salesperson
4. Click "Assign Lead"

#### Scheduling Follow-ups
1. Go to **Lead Management** page
2. Select "📅 Schedule Follow-up" tab
3. Choose lead, date, and time
4. Enable reminder if needed
5. Click "Schedule Follow-up"

### Analytics & Reports

#### Dashboard Metrics
1. Go to **Dashboard** page
2. View key metrics:
   - Total Leads
   - Contacted Leads
   - Cars Sold
   - Conversion Rate

#### Sales Funnel
- Visual representation of lead progression
- Shows drop-off at each stage
- Helps identify bottlenecks

#### Salesperson Performance
- Compare leads handled vs cars sold
- View conversion percentages
- Identify top performers

## 🎯 Lead Scoring System

Leads are automatically scored from 0-100:

- **🔥 Hot (80-100)**: High priority, ready to buy
- **🌡️ Warm (50-79)**: Interested, needs nurturing
- **❄️ Cold (0-49)**: Low interest, long-term follow-up

## 📊 Lead Sources

The system tracks leads from:
- Facebook Ads
- Google Ads
- Twitter Ads
- Website Form
- Offline Events

## 🚗 Available Car Models

- Creta
- Nexon
- Seltos
- Venue
- Fortuner
- Swift
- Alto
- Compass

## 👥 Sales Team

Default salespeople:
- Amit
- Rahul
- Neha

## ⚙️ Smart Features

### 1. Duplicate Detection
- Automatically checks phone numbers
- Warns before creating duplicate leads

### 2. Follow-up Reminders
- Shows pending follow-ups on home page
- Alerts for overdue follow-ups

### 3. Lead Scoring
- Automatic categorization (Hot/Warm/Cold)
- Helps prioritize high-value leads

### 4. Auto-Assignment Rules
- Facebook leads → Amit
- Google Ads leads → Rahul
- Website leads → Neha
- Twitter Ads leads → Amit
- Offline Event leads → Rahul

## 📝 Sample Data

The system comes with 15 sample leads covering:
- Different lead sources
- Various lead statuses
- Multiple car models
- Different cities across India
- Range of budgets

## 🔧 Customization

### Adding New Car Models
Edit `pages/1_Lead_List.py` line 67:
```python
car = st.selectbox("Car Model*", ["Creta", "Nexon", "Your New Model"])
```

### Adding New Salespeople
Edit `pages/1_Lead_List.py` line 69:
```python
salesperson = st.selectbox("Assign To*", ["Amit", "Rahul", "Your New Person"])
```

### Modifying Lead Sources
Edit `pages/1_Lead_List.py` line 68:
```python
source = st.selectbox("Lead Source*", ["Facebook", "Your New Source"])
```

## 📱 User Interface

- **Responsive Design**: Works on desktop and tablets
- **Clean Layout**: Easy navigation with sidebar
- **Color-Coded Status**: Visual indicators for lead stages
- **Interactive Charts**: Hover for detailed information
- **Real-time Updates**: Changes reflect immediately

## 🔒 Data Storage

- Data stored in CSV format (`data/leads.csv`)
- Easy to backup and export
- Can be migrated to database (MySQL, PostgreSQL) for production

## 🐛 Troubleshooting

### App won't start
```bash
# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

### Data not loading
- Check if `data/leads.csv` exists
- Verify CSV format is correct
- Ensure no special characters in data

### Charts not displaying
```bash
# Reinstall plotly
pip install plotly --upgrade
```

## 📈 Future Enhancements

- Email notifications for follow-ups
- SMS integration
- WhatsApp messaging
- Document upload (ID proof, agreements)
- Payment tracking
- Test drive scheduling calendar
- Mobile app version
- Multi-language support

## 👨‍💻 Development

Built with:
- Python 3.8+
- Streamlit for web interface
- Pandas for data manipulation
- Plotly for interactive charts

## 📄 License

This project is for educational purposes.

## 🤝 Support

For issues or questions:
1. Check the troubleshooting section
2. Review the code comments
3. Test with sample data first

## 🎓 Learning Outcomes

This project demonstrates:
- Building web apps with Streamlit
- Data management with Pandas
- Creating interactive dashboards
- Implementing CRUD operations
- Business logic implementation
- User interface design

---

**HSR Motors Lead Management System v1.0**

*Simplifying car sales, one lead at a time* 🚗✨
