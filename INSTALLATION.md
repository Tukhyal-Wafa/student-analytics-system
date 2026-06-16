# Installation Guide

## What You Need

- Python 3.8 or newer
- pip (comes with Python)
- Internet connection

## Step-by-Step Installation

### 1. Install Python

If Python is not installed:

**Windows:**
1. Download Python from [python.org](https://www.python.org/downloads/)
2. Run the installer
3. ⚠️ **IMPORTANT**: Check "Add Python to PATH" during installation
4. Verify installation:
```bash
python --version
```

**Alternative (Windows):**
```bash
winget install Python.Python.3.12
```

### 2. Install Dependencies

Navigate to the project directory and install required packages:

```bash
cd c:\xampp\htdocs\TEYZIX\Task-no-1
pip install -r requirements.txt
```

Or install manually:
```bash
pip install pandas matplotlib seaborn streamlit plotly Pillow python-dotenv openpyxl
```

### 3. Verify Installation

Check if all packages are installed:
```bash
pip list
```

You should see:
- pandas
- matplotlib
- seaborn
- streamlit
- plotly
- Pillow
- python-dotenv
- openpyxl

### 4. Generate Sample Data

The sample data CSV is already included in `data/students.csv` with 120 records for 20 students.

If you want to regenerate it:
```bash
python create_sample_data.py
```

### 5. Launch the Application

**Option A: Web Dashboard (Recommended)**
```bash
streamlit run dashboard.py
```

The dashboard will open automatically in your browser at `http://localhost:8501`

**Option B: Command Line Interface**
```bash
python student_system.py
```

## 🚀 Quick Start Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Launch web dashboard
streamlit run dashboard.py

# OR use CLI
python student_system.py
```

## 🔧 Troubleshooting

### Python Not Found
- Ensure Python is added to system PATH
- Restart terminal/command prompt after installation
- Try `py` instead of `python` on Windows

### Module Not Found Error
```bash
# Reinstall all dependencies
pip install -r requirements.txt --force-reinstall
```

### Streamlit Not Opening
```bash
# Check if streamlit is installed
streamlit --version

# If not, install it
pip install streamlit

# Try manual launch
python -m streamlit run dashboard.py
```

### Port Already in Use
```bash
# Use different port
streamlit run dashboard.py --server.port 8502
```

### Permission Errors
```bash
# Run as administrator (Windows)
# Right-click Command Prompt > Run as Administrator

# Or use user install
pip install --user -r requirements.txt
```

## 📁 File Structure Verification

Ensure your directory looks like this:
```
Task-no-1/
├── dashboard.py ✓
├── student_system.py ✓
├── data_handler.py ✓
├── analytics.py ✓
├── visualizations.py ✓
├── reporting.py ✓
├── create_sample_data.py ✓
├── requirements.txt ✓
├── README.md ✓
├── INSTALLATION.md ✓
├── data/
│   └── students.csv ✓
├── reports/
└── assets/
```

## 🎯 Next Steps

After successful installation:
1. Open the web dashboard: `streamlit run dashboard.py`
2. Explore the interface
3. Try adding new student records
4. View analytics and generate reports
5. Customize the system as needed

## 💡 Tips

- **First Launch**: May take 30-60 seconds to start
- **Data Persistence**: All changes are saved to `data/students.csv`
- **Reports**: Generated in `reports/` directory
- **Charts**: Saved in `assets/` directory

## 📧 Email Configuration

To use email functionality:
1. Use Gmail or similar SMTP service
2. Enable "Less secure app access" or use App Passwords
3. Enter credentials in the dashboard's email section

## 🔐 Security Notes

- Never commit `.env` files with credentials
- Use app-specific passwords for email
- Keep your `data/students.csv` backed up

## ✅ System Requirements

**Minimum:**
- CPU: Dual-core processor
- RAM: 2 GB
- Disk: 500 MB free space
- OS: Windows 10/11, macOS 10.14+, Linux

**Recommended:**
- CPU: Quad-core processor
- RAM: 4 GB
- Disk: 1 GB free space
- Display: 1920x1080 or higher

## 🆘 Getting Help

If you encounter issues:
1. Check this installation guide
2. Review error messages carefully
3. Verify Python and package versions
4. Check internet connection
5. Try reinstalling dependencies

## 📞 Support Checklist

Before seeking help, ensure:
- [ ] Python is installed and in PATH
- [ ] All dependencies are installed
- [ ] Sample data exists in `data/students.csv`
- [ ] You're in the correct directory
- [ ] No file permission issues
- [ ] Port 8501 is available

## 🎉 Success Indicators

You'll know installation is successful when:
- ✅ No error messages during pip install
- ✅ `streamlit run dashboard.py` opens a browser
- ✅ Dashboard displays sample data
- ✅ All charts render properly
- ✅ You can add/edit/delete records

**Happy analyzing! 📊**
