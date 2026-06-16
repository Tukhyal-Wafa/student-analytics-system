"""
Main Student Analytics System
Command-line interface for the system
"""

from data_handler import DataHandler
from analytics import PerformanceAnalytics
from reporting import ReportGenerator
from visualizations import Visualizer
import os


class StudentSystem:
    """Main system controller"""
    
    def __init__(self):
        """Initialize the system"""
        self.data_handler = DataHandler()
        self.report_gen = ReportGenerator()
        self.visualizer = Visualizer()
        print("✅ Student Analytics System initialized")
    
    def display_menu(self):
        """Display main menu"""
        print("\n" + "="*60)
        print("📊 STUDENT ANALYTICS SYSTEM".center(60))
        print("="*60)
        print("1. 👨‍🎓 Add Student Record")
        print("2. ✏️  Update Student Marks")
        print("3. 🗑️  Delete Student Record")
        print("4. 👀 View All Students")
        print("5. 📊 View Performance Analytics")
        print("6. 🏆 View Top Performers")
        print("7. 📉 View Weak Students")
        print("8. 📚 Subject-wise Analysis")
        print("9. 🎓 Class-wise Analysis")
        print("10. 📄 Generate Reports")
        print("11. 📧 Email Report")
        print("12. 🌐 Launch Web Dashboard")
        print("0. ❌ Exit")
        print("="*60)
    
    def add_student_menu(self):
        """Add student interactive menu"""
        print("\n" + "="*60)
        print("➕ ADD STUDENT RECORD".center(60))
        print("="*60)
        
        student_id = input("Student ID: ").strip()
        name = input("Name: ").strip()
        class_name = input("Class: ").strip()
        subject = input("Subject: ").strip()
        
        try:
            marks = float(input("Marks (0-100): ").strip())
            success, message = self.data_handler.add_student(student_id, name, 
                                                            class_name, subject, marks)
            if success:
                print(f"\n✅ {message[0]}")
            else:
                print("\n❌ Errors:")
                for error in message:
                    print(f"   - {error}")
        except ValueError:
            print("\n❌ Invalid marks value")
    
    def update_student_menu(self):
        """Update student interactive menu"""
        print("\n" + "="*60)
        print("✏️  UPDATE STUDENT MARKS".center(60))
        print("="*60)
        
        student_id = input("Student ID: ").strip()
        subject = input("Subject: ").strip()
        
        try:
            new_marks = float(input("New Marks (0-100): ").strip())
            success, message = self.data_handler.update_student(student_id, subject, new_marks)
            print(f"\n{'✅' if success else '❌'} {message}")
        except ValueError:
            print("\n❌ Invalid marks value")
    
    def delete_student_menu(self):
        """Delete student interactive menu"""
        print("\n" + "="*60)
        print("🗑️  DELETE STUDENT RECORD".center(60))
        print("="*60)
        
        student_id = input("Student ID: ").strip()
        subject = input("Subject (leave blank to delete all): ").strip()
        
        confirm = input(f"\n⚠️  Are you sure? (yes/no): ").strip().lower()
        
        if confirm == 'yes':
            subject = subject if subject else None
            success, message = self.data_handler.delete_student(student_id, subject)
            print(f"\n{'✅' if success else '❌'} {message}")
        else:
            print("\n❌ Delete cancelled")
    
    def view_all_students(self):
        """View all student records"""
        print("\n" + "="*60)
        print("👀 ALL STUDENT RECORDS".center(60))
        print("="*60)
        
        data = self.data_handler.get_all_students()
        
        if data.empty:
            print("\n📝 No records found")
        else:
            print(f"\n{data.to_string()}")
            print(f"\n📊 Total Records: {len(data)}")
    
    def view_analytics(self):
        """View performance analytics"""
        if self.data_handler.data.empty:
            print("\n❌ No data available")
            return
        
        analytics = PerformanceAnalytics(self.data_handler.data)
        
        print("\n" + "="*60)
        print("📊 PERFORMANCE ANALYTICS".center(60))
        print("="*60)
        
        trends = analytics.get_performance_trends()
        pass_fail = analytics.get_pass_fail_statistics()
        
        print(f"\n📈 Overall Statistics:")
        print(f"   Total Students: {trends['total_students']}")
        print(f"   Average Score: {trends['average_percentage']}%")
        print(f"   Highest Score: {trends['highest_percentage']}%")
        print(f"   Lowest Score: {trends['lowest_percentage']}%")
        print(f"   Median Score: {trends['median_percentage']}%")
        
        print(f"\n✅ Pass/Fail Statistics:")
        print(f"   Passed: {pass_fail['passed']}")
        print(f"   Failed: {pass_fail['failed']}")
        print(f"   Pass Rate: {pass_fail['pass_rate']}%")
        
        print(f"\n📊 Grade Distribution:")
        grade_dist = analytics.get_grade_distribution()
        for grade, count in sorted(grade_dist.items()):
            print(f"   {grade}: {count} students")
    
    def view_top_performers(self):
        """View top performing students"""
        if self.data_handler.data.empty:
            print("\n❌ No data available")
            return
        
        analytics = PerformanceAnalytics(self.data_handler.data)
        
        try:
            n = int(input("\nNumber of top students (default 10): ") or "10")
        except ValueError:
            n = 10
        
        top_students = analytics.get_top_performers(n)
        
        print("\n" + "="*60)
        print(f"🏆 TOP {n} PERFORMERS".center(60))
        print("="*60)
        
        if not top_students.empty:
            print(f"\n{top_students.to_string(index=False)}")
        else:
            print("\n📝 No data available")
    
    def view_weak_students(self):
        """View weak students"""
        if self.data_handler.data.empty:
            print("\n❌ No data available")
            return
        
        analytics = PerformanceAnalytics(self.data_handler.data)
        
        try:
            threshold = float(input("\nThreshold percentage (default 40): ") or "40")
        except ValueError:
            threshold = 40.0
        
        weak_students = analytics.get_weak_students(threshold)
        
        print("\n" + "="*60)
        print(f"📉 STUDENTS BELOW {threshold}%".center(60))
        print("="*60)
        
        if not weak_students.empty:
            print(f"\n{weak_students.to_string(index=False)}")
        else:
            print(f"\n🎉 No students below {threshold}%")
    
    def subject_analysis(self):
        """Subject-wise analysis"""
        if self.data_handler.data.empty:
            print("\n❌ No data available")
            return
        
        analytics = PerformanceAnalytics(self.data_handler.data)
        subject_stats = analytics.get_subject_wise_analysis()
        
        print("\n" + "="*60)
        print("📚 SUBJECT-WISE ANALYSIS".center(60))
        print("="*60)
        
        if not subject_stats.empty:
            print(f"\n{subject_stats.to_string(index=False)}")
        else:
            print("\n📝 No data available")
    
    def class_analysis(self):
        """Class-wise analysis"""
        if self.data_handler.data.empty:
            print("\n❌ No data available")
            return
        
        analytics = PerformanceAnalytics(self.data_handler.data)
        class_stats = analytics.get_class_wise_analysis()
        
        print("\n" + "="*60)
        print("🎓 CLASS-WISE ANALYSIS".center(60))
        print("="*60)
        
        if not class_stats.empty:
            print(f"\n{class_stats.to_string(index=False)}")
        else:
            print("\n📝 No data available")
    
    def generate_reports(self):
        """Generate various reports"""
        if self.data_handler.data.empty:
            print("\n❌ No data available")
            return
        
        analytics = PerformanceAnalytics(self.data_handler.data)
        
        print("\n" + "="*60)
        print("📄 GENERATE REPORTS".center(60))
        print("="*60)
        print("1. Text Summary Report")
        print("2. CSV Export (All Data)")
        print("3. HTML Report")
        print("0. Back")
        
        choice = input("\nSelect option: ").strip()
        
        if choice == '1':
            success, result = self.report_gen.generate_summary_report(analytics)
            print(f"\n{'✅' if success else '❌'} {result}")
        elif choice == '2':
            success, result = self.report_gen.export_to_csv(analytics)
            if success:
                print(f"\n✅ Exported {len(result)} files")
                for file in result:
                    print(f"   📄 {file}")
            else:
                print(f"\n❌ {result}")
        elif choice == '3':
            success, result = self.report_gen.create_html_report(analytics)
            print(f"\n{'✅' if success else '❌'} {result}")
    
    def launch_dashboard(self):
        """Launch Streamlit dashboard"""
        print("\n🌐 Launching web dashboard...")
        print("   Press Ctrl+C to stop the server")
        os.system("streamlit run dashboard.py")
    
    def run(self):
        """Run the main system loop"""
        while True:
            self.display_menu()
            choice = input("\nSelect option: ").strip()
            
            if choice == '1':
                self.add_student_menu()
            elif choice == '2':
                self.update_student_menu()
            elif choice == '3':
                self.delete_student_menu()
            elif choice == '4':
                self.view_all_students()
            elif choice == '5':
                self.view_analytics()
            elif choice == '6':
                self.view_top_performers()
            elif choice == '7':
                self.view_weak_students()
            elif choice == '8':
                self.subject_analysis()
            elif choice == '9':
                self.class_analysis()
            elif choice == '10':
                self.generate_reports()
            elif choice == '11':
                print("\n📧 Please use the web dashboard for email functionality")
                print("   Run: streamlit run dashboard.py")
            elif choice == '12':
                self.launch_dashboard()
            elif choice == '0':
                print("\n👋 Thank you for using Student Analytics System!")
                break
            else:
                print("\n❌ Invalid option. Please try again.")
            
            input("\nPress Enter to continue...")


if __name__ == "__main__":
    system = StudentSystem()
    system.run()
