"""
Create Sample Student Data
Generates realistic sample data for testing
"""

import pandas as pd
import random
from datetime import datetime, timedelta
import os

# Sample data
STUDENTS = [
    ("S001", "Alice Johnson", "10-A"),
    ("S002", "Bob Smith", "10-A"),
    ("S003", "Charlie Brown", "10-A"),
    ("S004", "Diana Prince", "10-B"),
    ("S005", "Edward Norton", "10-B"),
    ("S006", "Fiona Apple", "10-B"),
    ("S007", "George Martin", "11-A"),
    ("S008", "Hannah Montana", "11-A"),
    ("S009", "Ivan Drago", "11-A"),
    ("S010", "Julia Roberts", "11-B"),
    ("S011", "Kevin Hart", "11-B"),
    ("S012", "Laura Palmer", "11-B"),
    ("S013", "Michael Jordan", "12-A"),
    ("S014", "Nina Simone", "12-A"),
    ("S015", "Oscar Wilde", "12-A"),
    ("S016", "Patricia Hill", "12-B"),
    ("S017", "Quincy Jones", "12-B"),
    ("S018", "Rachel Green", "12-B"),
    ("S019", "Samuel Jackson", "10-A"),
    ("S020", "Tina Turner", "10-B")
]

SUBJECTS = ["Mathematics", "Physics", "Chemistry", "Biology", "English", "History"]

def generate_marks(performance_level="average"):
    """Generate marks based on performance level"""
    if performance_level == "excellent":
        return round(random.uniform(85, 100), 2)
    elif performance_level == "good":
        return round(random.uniform(70, 85), 2)
    elif performance_level == "average":
        return round(random.uniform(50, 70), 2)
    else:  # weak
        return round(random.uniform(20, 50), 2)

def create_sample_data():
    """Create comprehensive sample dataset"""
    records = []
    
    for student_id, name, class_name in STUDENTS:
        # Assign random performance level
        performance = random.choice(["excellent", "good", "good", "average", "average", "weak"])
        
        for subject in SUBJECTS:
            # Add some randomness to marks
            marks = generate_marks(performance)
            
            # Add slight variation per subject
            variation = random.uniform(-5, 5)
            marks = max(0, min(100, marks + variation))
            
            date_added = datetime.now() - timedelta(days=random.randint(0, 30))
            
            records.append({
                'StudentID': student_id,
                'Name': name,
                'Class': class_name,
                'Subject': subject,
                'Marks': round(marks, 2),
                'DateAdded': date_added.strftime('%Y-%m-%d %H:%M:%S')
            })
    
    df = pd.DataFrame(records)
    
    # Ensure data directory exists
    os.makedirs('data', exist_ok=True)
    
    # Save to CSV
    csv_path = 'data/students.csv'
    df.to_csv(csv_path, index=False)
    print(f"✅ Sample data created successfully!")
    print(f"📁 File: {csv_path}")
    print(f"📊 Total records: {len(df)}")
    print(f"👥 Total students: {df['StudentID'].nunique()}")
    print(f"📚 Subjects: {', '.join(SUBJECTS)}")
    
    return df

if __name__ == "__main__":
    create_sample_data()
