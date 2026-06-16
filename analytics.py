"""
Analytics Module
Calculates performance metrics and generates insights
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple


class PerformanceAnalytics:
    """Handles all performance calculations and analytics"""
    
    def __init__(self, data: pd.DataFrame):
        """Initialize analytics with student data"""
        self.data = data
    
    @staticmethod
    def calculate_grade(percentage: float) -> str:
        """Calculate grade based on percentage"""
        if percentage >= 90:
            return 'A+'
        elif percentage >= 80:
            return 'A'
        elif percentage >= 70:
            return 'B+'
        elif percentage >= 60:
            return 'B'
        elif percentage >= 50:
            return 'C+'
        elif percentage >= 40:
            return 'C'
        elif percentage >= 33:
            return 'D'
        else:
            return 'F'
    
    @staticmethod
    def get_grade_color(grade: str) -> str:
        """Get color code for grade"""
        color_map = {
            'A+': '#00C853', 'A': '#64DD17',
            'B+': '#AEEA00', 'B': '#FFD600',
            'C+': '#FFAB00', 'C': '#FF6F00',
            'D': '#FF3D00', 'F': '#D50000'
        }
        return color_map.get(grade, '#757575')
    
    def get_student_performance(self, student_id: str) -> Dict:
        """Calculate comprehensive performance for a student"""
        student_data = self.data[self.data['StudentID'] == student_id]
        
        if student_data.empty:
            return None
        
        total_marks = student_data['Marks'].sum()
        max_marks = len(student_data) * 100
        average = student_data['Marks'].mean()
        percentage = (total_marks / max_marks * 100) if max_marks > 0 else 0
        grade = self.calculate_grade(percentage)
        
        subject_performance = []
        for _, row in student_data.iterrows():
            subject_pct = row['Marks']
            subject_performance.append({
                'subject': row['Subject'],
                'marks': row['Marks'],
                'percentage': subject_pct,
                'grade': self.calculate_grade(subject_pct)
            })
        
        return {
            'student_id': student_id,
            'name': student_data.iloc[0]['Name'],
            'class': student_data.iloc[0]['Class'],
            'total_marks': total_marks,
            'max_marks': max_marks,
            'average': round(average, 2),
            'percentage': round(percentage, 2),
            'grade': grade,
            'subjects': subject_performance,
            'subject_count': len(student_data)
        }
    
    def get_all_students_performance(self) -> pd.DataFrame:
        """Get performance summary for all students"""
        if self.data.empty:
            return pd.DataFrame()
        
        performance_list = []
        
        for student_id in self.data['StudentID'].unique():
            perf = self.get_student_performance(student_id)
            if perf:
                performance_list.append({
                    'StudentID': perf['student_id'],
                    'Name': perf['name'],
                    'Class': perf['class'],
                    'TotalMarks': perf['total_marks'],
                    'Average': perf['average'],
                    'Percentage': perf['percentage'],
                    'Grade': perf['grade'],
                    'Subjects': perf['subject_count']
                })
        
        df = pd.DataFrame(performance_list)
        if not df.empty:
            df = df.sort_values('Percentage', ascending=False)
        return df
    
    def get_top_performers(self, n: int = 10) -> pd.DataFrame:
        """Get top N performing students"""
        all_performance = self.get_all_students_performance()
        if all_performance.empty:
            return pd.DataFrame()
        return all_performance.head(n)
    
    def get_weak_students(self, threshold: float = 40.0) -> pd.DataFrame:
        """Get students performing below threshold"""
        all_performance = self.get_all_students_performance()
        if all_performance.empty:
            return pd.DataFrame()
        return all_performance[all_performance['Percentage'] < threshold]
    
    def get_subject_wise_analysis(self) -> pd.DataFrame:
        """Get subject-wise performance analysis"""
        if self.data.empty:
            return pd.DataFrame()
        
        subject_stats = self.data.groupby('Subject').agg({
            'Marks': ['mean', 'median', 'std', 'min', 'max', 'count']
        }).round(2)
        
        subject_stats.columns = ['Average', 'Median', 'StdDev', 'Min', 'Max', 'Students']
        subject_stats = subject_stats.reset_index()
        subject_stats = subject_stats.sort_values('Average', ascending=False)
        
        # Add grade for average
        subject_stats['Grade'] = subject_stats['Average'].apply(self.calculate_grade)
        
        return subject_stats
    
    def get_class_wise_analysis(self) -> pd.DataFrame:
        """Get class-wise performance comparison"""
        if self.data.empty:
            return pd.DataFrame()
        
        class_stats = self.data.groupby('Class').agg({
            'Marks': ['mean', 'median', 'count']
        }).round(2)
        
        class_stats.columns = ['Average', 'Median', 'TotalRecords']
        class_stats = class_stats.reset_index()
        
        # Count unique students per class
        students_per_class = self.data.groupby('Class')['StudentID'].nunique()
        class_stats['Students'] = class_stats['Class'].map(students_per_class)
        
        class_stats = class_stats.sort_values('Average', ascending=False)
        class_stats['Grade'] = class_stats['Average'].apply(self.calculate_grade)
        
        return class_stats
    
    def get_grade_distribution(self) -> Dict:
        """Get distribution of grades"""
        all_performance = self.get_all_students_performance()
        if all_performance.empty:
            return {}
        
        grade_counts = all_performance['Grade'].value_counts().to_dict()
        return grade_counts
    
    def get_pass_fail_statistics(self) -> Dict:
        """Get pass/fail statistics"""
        all_performance = self.get_all_students_performance()
        if all_performance.empty:
            return {'total': 0, 'passed': 0, 'failed': 0, 'pass_rate': 0}
        
        total = len(all_performance)
        passed = len(all_performance[all_performance['Percentage'] >= 33])
        failed = total - passed
        pass_rate = (passed / total * 100) if total > 0 else 0
        
        return {
            'total': total,
            'passed': passed,
            'failed': failed,
            'pass_rate': round(pass_rate, 2)
        }
    
    def get_performance_trends(self) -> Dict:
        """Get overall performance trends"""
        all_performance = self.get_all_students_performance()
        
        if all_performance.empty:
            return {
                'total_students': 0,
                'average_percentage': 0,
                'highest_percentage': 0,
                'lowest_percentage': 0
            }
        
        return {
            'total_students': len(all_performance),
            'average_percentage': round(all_performance['Percentage'].mean(), 2),
            'highest_percentage': round(all_performance['Percentage'].max(), 2),
            'lowest_percentage': round(all_performance['Percentage'].min(), 2),
            'median_percentage': round(all_performance['Percentage'].median(), 2)
        }
