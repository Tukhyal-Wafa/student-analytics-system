# CSV Upload Guide

## Purpose

You can upload your own student data instead of using the sample data.

## CSV Format

Your file needs these columns:

```csv
StudentID,Name,Class,Subject,Marks
S001,John Doe,10-A,Mathematics,85.5
S001,John Doe,10-A,Physics,78.0
S002,Jane Smith,10-B,Mathematics,91.0
```

**Important**: Each student needs one row per subject.

## How to Upload

1. Open the dashboard
2. Go to "Import/Export Data" page
3. Click "Download CSV Template" to see the format
4. Fill your data in Excel/Notepad
5. Save as CSV file
6. Upload the file
7. Choose "Replace" or "Append"

## Column Details

- **StudentID**: Any unique ID (S001, 101, etc.)
- **Name**: Full student name
- **Class**: Class and section (10-A, 11-B, etc.)
- **Subject**: Subject name (Mathematics, Physics, etc.)
- **Marks**: Score from 0 to 100

## Tips

- Use Excel or Google Sheets to create the file
- Save as CSV format (not XLSX)
- Make sure no cells are empty
- Marks should be numbers between 0-100
- Use the same StudentID for all subjects of one student

## Troubleshooting

**"Missing required columns"**
Check that your CSV has exactly: StudentID, Name, Class, Subject, Marks

**"Invalid marks value"**
Marks must be numbers between 0 and 100

**File won't upload**
Make sure it's saved as .csv (not .xlsx)


---

## 🚀 How to Upload Your CSV

### **Method 1: Using Dashboard (Recommended)**

1. **Launch Dashboard**
   ```bash
   streamlit run dashboard.py
   ```

2. **Navigate to Import Page**
   - Click **"📁 Import/Export Data"** in sidebar

3. **Upload File**
   - Click **"Browse files"** or drag & drop your CSV
   - System validates your file automatically
   - Preview shows first 10 records

4. **Choose Import Mode**
   - **Replace**: Replaces all existing data
   - **Append**: Adds to existing data

5. **Confirm Import**
   - Click the appropriate import button
   - Data is validated and saved
   - Success message with record count

---

### **Method 2: Direct File Replacement**

Simply replace the file:
```bash
# Backup existing data
copy data\students.csv data\students_backup.csv

# Replace with your CSV
copy your_data.csv data\students.csv
```

Then launch the dashboard - it will load your data automatically!

---

## ✅ CSV Validation

The system automatically checks:

- ✅ All required columns present
- ✅ No empty Student IDs
- ✅ Names have minimum 2 characters
- ✅ Marks are between 0-100
- ✅ No missing required fields

**If validation fails**, you'll see:
- ❌ Error message with missing columns
- 💡 Instructions to fix the file

---

## 📊 Creating Your CSV File

### **Using Excel**

1. Open Excel
2. Create headers: `StudentID, Name, Class, Subject, Marks`
3. Fill in your data
4. **Save As** → Choose **CSV (Comma delimited) (*.csv)**
5. Upload to dashboard

### **Using Google Sheets**

1. Create spreadsheet with required columns
2. **File** → **Download** → **Comma-separated values (.csv)**
3. Upload to dashboard

### **Using Notepad**

1. Create a text file
2. Add headers and data (comma-separated)
3. Save with `.csv` extension
4. Upload to dashboard

---

## 📥 Download Features

### **1. Download Current Data**
- Click **"Download Full Dataset"**
- Gets all current records
- Use for backup or analysis in Excel

### **2. Download Template**
- Click **"Download CSV Template"**
- Gets a sample file with correct format
- Fill in your data and upload

---

## 🎯 Common Use Cases

### **Case 1: First Time Setup**
```
1. Download CSV Template
2. Fill in your student data
3. Upload via Import/Export page
4. Choose "Replace Current"
```

### **Case 2: Adding New Records**
```
1. Create CSV with new students
2. Upload via Import/Export page
3. Choose "Append to Current"
```

### **Case 3: Monthly Updates**
```
1. Export current data
2. Update in Excel
3. Upload updated file
4. Choose "Replace Current"
```

### **Case 4: Backup & Restore**
```
1. Download Full Dataset
2. Save with date in filename
3. To restore: Upload the backup file
```

---

## 🔧 Troubleshooting

### **Error: "Missing required columns"**
**Solution:** Ensure your CSV has exactly these column names:
- StudentID
- Name
- Class
- Subject
- Marks

### **Error: "Invalid marks value"**
**Solution:** 
- Marks must be numbers
- Range: 0 to 100
- Use decimal point (85.5) not comma

### **Error: "Cannot read file"**
**Solution:**
- Ensure file is saved as CSV (not XLSX)
- Close file in Excel before uploading
- Check for special characters

### **File Not Showing in Uploader**
**Solution:**
- Only `.csv` files are accepted
- Check file extension
- Re-save from Excel as CSV

---

## 📐 Data Format Tips

### **Student IDs**
- Use consistent format (S001, S002, etc.)
- Can be alphanumeric
- Must be unique per student

### **Names**
- Full names preferred
- At least 2 characters
- Avoid special characters

### **Classes**
- Use consistent naming (10-A, 10-B, etc.)
- Grade-Section format recommended

### **Subjects**
- Use full names (Mathematics, not Math)
- Consistent capitalization
- Same spelling across all records

### **Marks**
- Use numbers only (no % sign)
- Decimals allowed (85.5)
- Range: 0 to 100

---

## 🎓 Example: Complete Student Record

For one student taking 3 subjects:

```csv
StudentID,Name,Class,Subject,Marks
S001,Alice Johnson,10-A,Mathematics,92.5
S001,Alice Johnson,10-A,Physics,88.0
S001,Alice Johnson,10-A,Chemistry,91.5
```

**Note:** Same StudentID for all subjects of one student

---

## 📊 Data Structure Rules

### **One Row per Subject**
- Each row = one student's one subject
- Student taking 6 subjects = 6 rows
- 20 students × 6 subjects = 120 rows

### **Consistent Data**
- Student ID must match across rows
- Name must be identical for same student
- Class should be same for all subjects

---

## 💾 After Import

Once data is imported:
1. ✅ View in **Manage Students** → **View Students**
2. ✅ Analyze in **Dashboard** (charts update)
3. ✅ Check **Analytics** page for insights
4. ✅ Generate **Reports** for summaries

---

## 🎯 Best Practices

1. **Always Backup First**
   - Download current data before replacing
   - Save backups with dates

2. **Validate in Excel First**
   - Check for missing values
   - Verify marks are in range
   - Ensure consistent formatting

3. **Start Small**
   - Test with 5-10 records first
   - Verify it works correctly
   - Then upload full dataset

4. **Use Template**
   - Download the template
   - Ensures correct format
   - Reduces errors

5. **Regular Exports**
   - Download data monthly
   - Keep historical records
   - Easy rollback if needed

---

## ✅ Quick Checklist

Before uploading, verify:
- [ ] File is `.csv` format (not `.xlsx`)
- [ ] All 5 required columns present
- [ ] Column names match exactly
- [ ] No empty cells in required fields
- [ ] Marks are 0-100
- [ ] Student IDs are consistent
- [ ] File is not open in Excel

---

## 🎉 You're Ready!

The CSV upload feature makes the system work with **YOUR real data**!

**To Get Started:**
1. Go to **Import/Export Data** page
2. Download the CSV template
3. Fill in your student records
4. Upload and start analyzing!

---

*Need help? Check README.md or INSTALLATION.md*
