# Student Analytics System

A Python-based system for processing student academic records and generating performance insights.

## Features

### Core Features
- Student record management (Add, Update, Delete, View)
- Performance calculations (Total, Average, Percentage, Grades)
- Analytics (Top performers, weak students, subject/class analysis)
- CSV data storage and import/export
- Report generation (Text, CSV, HTML formats)

### Additional Features
- Interactive charts with Plotly
- Web dashboard using Streamlit
- Email report functionality
- Search and filter options

## Quick Start

### Installation

1. Install required packages:
```bash
pip install -r requirements.txt
```

2. Launch the web dashboard:
```bash
streamlit run dashboard.py
```

Or run the command-line version:
```bash
python student_system.py
```

Sample data is already included in `data/students.csv` with 120 records.

## 📁 Project Structure

```
Task-no-1/
├── dashboard.py           # Streamlit web interface
├── student_system.py      # CLI interface
├── data_handler.py        # Data management & CRUD
├── analytics.py           # Performance calculations
├── visualizations.py      # Chart generation
├── reporting.py           # Report generation & email
├── create_sample_data.py  # Sample data generator
├── requirements.txt       # Python dependencies
├── README.md             # Documentation
├── data/
│   └── students.csv      # Student records database
├── reports/              # Generated reports
└── assets/               # Visualizations
```

## Usage

### Web Dashboard

The dashboard has 5 pages:

- **Dashboard**: Shows KPIs and charts
- **Import/Export Data**: Upload your CSV files or download template
- **Manage Students**: Add, update, delete, view records
- **Analytics**: Detailed statistics and insights
- **Reports**: Generate and export reports

### Uploading Your Data

1. Open dashboard and go to "Import/Export Data"
2. Click "Download CSV Template" to get the format
3. Fill in your student records in Excel/CSV
4. Upload the file
5. Choose to Replace or Append data

Required columns: StudentID, Name, Class, Subject, Marks

### CLI Interface

Menu options:
1. Add Student Record
2. Update Student Marks
3. Delete Student Record
4. View All Students
5. View Performance Analytics
6. View Top Performers
7. View Weak Students
8. Subject-wise Analysis
9. Class-wise Analysis
10. Generate Reports
11. Email Report
12. Launch Web Dashboard

## Data Format

CSV files should have these columns:
- StudentID: Unique ID for each student
- Name: Student full name
- Class: Class/section (e.g., 10-A)
- Subject: Subject name
- Marks: Score between 0-100

## Grading System

- A+: 90-100%
- A: 80-89%
- B+: 70-79%
- B: 60-69%
- C+: 50-59%
- C: 40-49%
- D: 33-39%
- F: Below 33% (Fail)

Pass mark is 33%.

## What the System Does

### Analytics
- Calculates total marks, averages, and percentages
- Assigns grades automatically
- Identifies top performing students
- Finds students who need help (below certain percentage)
- Shows subject-wise and class-wise comparisons

### Visualizations
- Grade distribution pie chart
- Top performers bar chart
- Subject performance chart
- Class comparison chart
- Pass/fail statistics

### Reports
You can generate reports in three formats:
- Text files (comprehensive summaries)
- CSV files (for Excel)
- HTML files (for viewing in browser)

### Email Reports
The system can email reports automatically. You need:
- Gmail account with app password (see EMAIL_SETUP.md)
- Recipient email address

Reports get sent as email attachments.

## 🎨 UI Features

### Design Principles
- ✨ **Minimalistic**: Clean, uncluttered interface
- 🎨 **Modern**: Gradient backgrounds, smooth transitions
- 📱 **Responsive**: Works on all screen sizes
- 🎭 **Animated**: Smooth fade-ins and slide effects
- 🌈 **Colorful**: Purple-blue gradient theme

### Animations
- Fade-in effects on load
- Slide-up transitions
- Hover effects on cards
- Smooth page transitions
- Loading spinners

## 🔒 Error Handling

- Input validation for all fields
- Graceful error messages
- Data integrity checks
- CSV file corruption protection
- Missing data handling

## 📦 Dependencies

```
pandas==2.1.4
matplotlib==3.8.2
seaborn==0.13.0
streamlit==1.29.0
plotly==5.18.0
Pillow==10.1.0
python-dotenv==1.0.0
openpyxl==3.1.2
```

## Sample Data

The system comes with sample data:
- 20 students
- 6 subjects each
- 120 total records
- Mix of good and weak performers

You can replace this with your own data using the CSV upload feature.

## Files Included

- `dashboard.py` - Web interface
- `student_system.py` - Command-line version
- `data_handler.py` - Database operations
- `analytics.py` - Performance calculations
- `visualizations.py` - Chart generation
- `reporting.py` - Report generation
- `requirements.txt` - Required packages
- Sample data in `data/students.csv`

## Getting Help

If something doesn't work:
1. Check INSTALLATION.md for setup issues
2. See CSV_UPLOAD_GUIDE.md for data import help
3. Read EMAIL_SETUP.md for email configuration
4. Make sure all packages are installed

## Notes

This system was built for analyzing student academic performance. It takes CSV files with student marks and generates insights, charts, and reports to help track student progress.
