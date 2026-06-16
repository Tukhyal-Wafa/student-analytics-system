"""
Data Handler Module
Manages CSV operations and data validation for student records
"""

import pandas as pd
import os
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class DataHandler:
    """Handles all data operations including CRUD and validation"""
    
    def __init__(self, csv_path='data/students.csv'):
        """Initialize data handler with CSV path"""
        self.csv_path = csv_path
        self.ensure_data_directory()
        self.data = self.load_data()
    
    def ensure_data_directory(self):
        """Create data directory if it doesn't exist"""
        directory = os.path.dirname(self.csv_path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
            logger.info(f"Created directory: {directory}")
    
    def load_data(self):
        """Load student data from CSV file"""
        try:
            if os.path.exists(self.csv_path):
                df = pd.read_csv(self.csv_path)
                logger.info(f"Loaded {len(df)} records from {self.csv_path}")
                return df
            else:
                logger.warning(f"CSV file not found. Creating new dataset.")
                return self.create_empty_dataframe()
        except Exception as e:
            logger.error(f"Error loading data: {str(e)}")
            return self.create_empty_dataframe()
    
    def create_empty_dataframe(self):
        """Create empty dataframe with proper schema"""
        columns = ['StudentID', 'Name', 'Class', 'Subject', 'Marks', 'DateAdded']
        return pd.DataFrame(columns=columns)
    
    def save_data(self):
        """Save current data to CSV file"""
        try:
            self.data.to_csv(self.csv_path, index=False)
            logger.info(f"Data saved successfully to {self.csv_path}")
            return True
        except Exception as e:
            logger.error(f"Error saving data: {str(e)}")
            return False
    
    def validate_record(self, student_id, name, class_name, subject, marks):
        """Validate student record before adding/updating"""
        errors = []
        
        # Validate Student ID
        if not student_id or str(student_id).strip() == '':
            errors.append("Student ID cannot be empty")
        
        # Validate Name
        if not name or str(name).strip() == '':
            errors.append("Name cannot be empty")
        elif len(str(name).strip()) < 2:
            errors.append("Name must be at least 2 characters")
        
        # Validate Class
        if not class_name or str(class_name).strip() == '':
            errors.append("Class cannot be empty")
        
        # Validate Subject
        if not subject or str(subject).strip() == '':
            errors.append("Subject cannot be empty")
        
        # Validate Marks
        try:
            marks_float = float(marks)
            if marks_float < 0 or marks_float > 100:
                errors.append("Marks must be between 0 and 100")
        except (ValueError, TypeError):
            errors.append("Marks must be a valid number")
        
        return len(errors) == 0, errors
    
    def add_student(self, student_id, name, class_name, subject, marks):
        """Add new student record"""
        # Validate data
        is_valid, errors = self.validate_record(student_id, name, class_name, subject, marks)
        if not is_valid:
            return False, errors
        
        try:
            new_record = {
                'StudentID': str(student_id).strip(),
                'Name': str(name).strip().title(),
                'Class': str(class_name).strip(),
                'Subject': str(subject).strip().title(),
                'Marks': float(marks),
                'DateAdded': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
            self.data = pd.concat([self.data, pd.DataFrame([new_record])], ignore_index=True)
            self.save_data()
            logger.info(f"Added student: {student_id} - {name}")
            return True, ["Student added successfully"]
        except Exception as e:
            logger.error(f"Error adding student: {str(e)}")
            return False, [f"Error adding student: {str(e)}"]
    
    def update_student(self, student_id, subject, new_marks):
        """Update student marks for a specific subject"""
        try:
            mask = (self.data['StudentID'] == str(student_id)) & (self.data['Subject'] == subject)
            
            if not self.data[mask].empty:
                self.data.loc[mask, 'Marks'] = float(new_marks)
                self.save_data()
                logger.info(f"Updated marks for {student_id} in {subject}")
                return True, "Marks updated successfully"
            else:
                return False, "Student record not found for this subject"
        except Exception as e:
            logger.error(f"Error updating student: {str(e)}")
            return False, f"Error updating student: {str(e)}"
    
    def delete_student(self, student_id, subject=None):
        """Delete student record(s)"""
        try:
            if subject:
                # Delete specific subject record
                mask = (self.data['StudentID'] == str(student_id)) & (self.data['Subject'] == subject)
                initial_len = len(self.data)
                self.data = self.data[~mask]
                deleted = initial_len - len(self.data)
            else:
                # Delete all records for student
                initial_len = len(self.data)
                self.data = self.data[self.data['StudentID'] != str(student_id)]
                deleted = initial_len - len(self.data)
            
            if deleted > 0:
                self.save_data()
                logger.info(f"Deleted {deleted} record(s) for student {student_id}")
                return True, f"Deleted {deleted} record(s) successfully"
            else:
                return False, "No records found to delete"
        except Exception as e:
            logger.error(f"Error deleting student: {str(e)}")
            return False, f"Error deleting student: {str(e)}"
    
    def get_all_students(self):
        """Get all student records"""
        return self.data
    
    def get_student_by_id(self, student_id):
        """Get all records for a specific student"""
        return self.data[self.data['StudentID'] == str(student_id)]
    
    def get_unique_students(self):
        """Get list of unique students"""
        if self.data.empty:
            return pd.DataFrame()
        return self.data.groupby('StudentID').agg({
            'Name': 'first',
            'Class': 'first'
        }).reset_index()
    
    def get_unique_classes(self):
        """Get list of unique classes"""
        if self.data.empty:
            return []
        return sorted(self.data['Class'].unique().tolist())
    
    def get_unique_subjects(self):
        """Get list of unique subjects"""
        if self.data.empty:
            return []
        return sorted(self.data['Subject'].unique().tolist())
    
    def reload_data(self):
        """Reload data from CSV"""
        self.data = self.load_data()
        return self.data
