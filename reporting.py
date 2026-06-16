"""
Reporting Module
Generates reports and handles email functionality
"""

import pandas as pd
import os
from datetime import datetime
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import logging

logger = logging.getLogger(__name__)


class ReportGenerator:
    """Generates various reports for student analytics"""
    
    def __init__(self, output_dir='reports'):
        """Initialize report generator"""
        self.output_dir = output_dir
        self.ensure_output_directory()
    
    def ensure_output_directory(self):
        """Create output directory if it doesn't exist"""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
            logger.info(f"Created directory: {self.output_dir}")
    
    def generate_summary_report(self, analytics, filename=None):
        """Generate comprehensive summary report"""
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'summary_report_{timestamp}.txt'
        
        filepath = os.path.join(self.output_dir, filename)
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write("=" * 80 + "\n")
                f.write("STUDENT ANALYTICS SYSTEM - SUMMARY REPORT\n".center(80))
                f.write("=" * 80 + "\n\n")
                f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                
                # Performance Trends
                trends = analytics.get_performance_trends()
                f.write("\n" + "=" * 80 + "\n")
                f.write("PERFORMANCE OVERVIEW\n")
                f.write("=" * 80 + "\n")
                f.write(f"Total Students: {trends['total_students']}\n")
                f.write(f"Average Percentage: {trends['average_percentage']}%\n")
                f.write(f"Median Percentage: {trends['median_percentage']}%\n")
                f.write(f"Highest Percentage: {trends['highest_percentage']}%\n")
                f.write(f"Lowest Percentage: {trends['lowest_percentage']}%\n")
                
                # Pass/Fail Statistics
                pass_fail = analytics.get_pass_fail_statistics()
                f.write("\n" + "=" * 80 + "\n")
                f.write("PASS/FAIL STATISTICS\n")
                f.write("=" * 80 + "\n")
                f.write(f"Total Students: {pass_fail['total']}\n")
                f.write(f"Passed: {pass_fail['passed']}\n")
                f.write(f"Failed: {pass_fail['failed']}\n")
                f.write(f"Pass Rate: {pass_fail['pass_rate']}%\n")
                
                # Grade Distribution
                grade_dist = analytics.get_grade_distribution()
                f.write("\n" + "=" * 80 + "\n")
                f.write("GRADE DISTRIBUTION\n")
                f.write("=" * 80 + "\n")
                for grade, count in sorted(grade_dist.items()):
                    f.write(f"{grade}: {count} students\n")
                
                # Top Performers
                top_performers = analytics.get_top_performers(10)
                if not top_performers.empty:
                    f.write("\n" + "=" * 80 + "\n")
                    f.write("TOP 10 PERFORMERS\n")
                    f.write("=" * 80 + "\n")
                    for idx, row in top_performers.iterrows():
                        f.write(f"{row['StudentID']:10} | {row['Name']:20} | {row['Class']:8} | "
                               f"{row['Percentage']:6.2f}% | Grade: {row['Grade']}\n")
                
                # Weak Students
                weak_students = analytics.get_weak_students(40)
                if not weak_students.empty:
                    f.write("\n" + "=" * 80 + "\n")
                    f.write("STUDENTS REQUIRING ATTENTION (< 40%)\n")
                    f.write("=" * 80 + "\n")
                    for idx, row in weak_students.iterrows():
                        f.write(f"{row['StudentID']:10} | {row['Name']:20} | {row['Class']:8} | "
                               f"{row['Percentage']:6.2f}% | Grade: {row['Grade']}\n")
                
                # Subject-wise Analysis
                subject_analysis = analytics.get_subject_wise_analysis()
                if not subject_analysis.empty:
                    f.write("\n" + "=" * 80 + "\n")
                    f.write("SUBJECT-WISE ANALYSIS\n")
                    f.write("=" * 80 + "\n")
                    for idx, row in subject_analysis.iterrows():
                        f.write(f"{row['Subject']:15} | Avg: {row['Average']:6.2f} | "
                               f"Students: {int(row['Students']):3} | Grade: {row['Grade']}\n")
                
                # Class-wise Analysis
                class_analysis = analytics.get_class_wise_analysis()
                if not class_analysis.empty:
                    f.write("\n" + "=" * 80 + "\n")
                    f.write("CLASS-WISE ANALYSIS\n")
                    f.write("=" * 80 + "\n")
                    for idx, row in class_analysis.iterrows():
                        f.write(f"{row['Class']:10} | Avg: {row['Average']:6.2f} | "
                               f"Students: {int(row['Students']):3} | Grade: {row['Grade']}\n")
                
                f.write("\n" + "=" * 80 + "\n")
                f.write("END OF REPORT\n".center(80))
                f.write("=" * 80 + "\n")
            
            logger.info(f"Summary report generated: {filepath}")
            return True, filepath
        except Exception as e:
            logger.error(f"Error generating summary report: {str(e)}")
            return False, str(e)
    
    def export_to_csv(self, analytics, prefix='report'):
        """Export all analytics data to CSV files"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        files_created = []
        
        try:
            # All students performance
            all_perf = analytics.get_all_students_performance()
            if not all_perf.empty:
                filename = f'{prefix}_all_students_{timestamp}.csv'
                filepath = os.path.join(self.output_dir, filename)
                all_perf.to_csv(filepath, index=False)
                files_created.append(filepath)
            
            # Subject-wise analysis
            subject_analysis = analytics.get_subject_wise_analysis()
            if not subject_analysis.empty:
                filename = f'{prefix}_subject_analysis_{timestamp}.csv'
                filepath = os.path.join(self.output_dir, filename)
                subject_analysis.to_csv(filepath, index=False)
                files_created.append(filepath)
            
            # Class-wise analysis
            class_analysis = analytics.get_class_wise_analysis()
            if not class_analysis.empty:
                filename = f'{prefix}_class_analysis_{timestamp}.csv'
                filepath = os.path.join(self.output_dir, filename)
                class_analysis.to_csv(filepath, index=False)
                files_created.append(filepath)
            
            logger.info(f"Exported {len(files_created)} CSV files")
            return True, files_created
        except Exception as e:
            logger.error(f"Error exporting to CSV: {str(e)}")
            return False, str(e)
    
    def send_email_report(self, to_email, subject, body, attachments=None, 
                         smtp_server='smtp.gmail.com', smtp_port=587,
                         from_email=None, password=None):
        """Send email with report attachments"""
        if not from_email or not password:
            return False, "Email credentials not provided"
        
        try:
            msg = MIMEMultipart()
            msg['From'] = from_email
            msg['To'] = to_email
            msg['Subject'] = subject
            msg['Date'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            msg.attach(MIMEText(body, 'html'))
            
            # Attach files
            if attachments:
                for filepath in attachments:
                    if os.path.exists(filepath):
                        with open(filepath, 'rb') as f:
                            part = MIMEBase('application', 'octet-stream')
                            part.set_payload(f.read())
                            encoders.encode_base64(part)
                            part.add_header('Content-Disposition',
                                          f'attachment; filename={os.path.basename(filepath)}')
                            msg.attach(part)
            
            # Send email
            server = smtplib.SMTP(smtp_server, smtp_port)
            server.starttls()
            server.login(from_email, password)
            server.send_message(msg)
            server.quit()
            
            logger.info(f"Email sent successfully to {to_email}")
            return True, "Email sent successfully"
        except Exception as e:
            logger.error(f"Error sending email: {str(e)}")
            return False, f"Error sending email: {str(e)}"
    
    def create_html_report(self, analytics):
        """Create HTML formatted report"""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'report_{timestamp}.html'
        filepath = os.path.join(self.output_dir, filename)
        
        trends = analytics.get_performance_trends()
        pass_fail = analytics.get_pass_fail_statistics()
        
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Student Analytics Report</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }}
                .container {{ max-width: 1200px; margin: 0 auto; background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
                h1 {{ color: #2c3e50; text-align: center; border-bottom: 3px solid #3498db; padding-bottom: 10px; }}
                .stats {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; margin: 20px 0; }}
                .stat-card {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; text-align: center; }}
                .stat-value {{ font-size: 2em; font-weight: bold; }}
                .stat-label {{ font-size: 0.9em; opacity: 0.9; }}
                table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
                th, td {{ padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }}
                th {{ background: #3498db; color: white; }}
                tr:hover {{ background: #f5f5f5; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>📊 Student Analytics Report</h1>
                <p style="text-align: center; color: #7f8c8d;">Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                
                <div class="stats">
                    <div class="stat-card">
                        <div class="stat-value">{trends['total_students']}</div>
                        <div class="stat-label">Total Students</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">{trends['average_percentage']}%</div>
                        <div class="stat-label">Average Score</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">{pass_fail['pass_rate']}%</div>
                        <div class="stat-label">Pass Rate</div>
                    </div>
                </div>
                
                <h2>Top Performers</h2>
                {analytics.get_top_performers(10).to_html(index=False, classes='table')}
                
                <h2>Subject-wise Analysis</h2>
                {analytics.get_subject_wise_analysis().to_html(index=False, classes='table')}
            </div>
        </body>
        </html>
        """
        
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(html)
            logger.info(f"HTML report generated: {filepath}")
            return True, filepath
        except Exception as e:
            logger.error(f"Error creating HTML report: {str(e)}")
            return False, str(e)
