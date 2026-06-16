"""
Student Analytics Dashboard
Beautiful, modern UI with animations using Streamlit
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from data_handler import DataHandler
from analytics import PerformanceAnalytics
from visualizations import Visualizer
from reporting import ReportGenerator
import time
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Student Analytics System",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="auto"  # Changed to auto for better mobile experience
)

# Custom CSS for beautiful sage green design with elegant doodles
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');
    @import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css');
    
    /* Global Styles */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Main container with sage green gradient and subtle pattern */
    .main {
        background: linear-gradient(135deg, #E8ECD7 0%, #A8C69F 50%, #5F8D4E 100%);
        padding: 0;
        position: relative;
    }
    
    /* Elegant doodle background pattern */
    .main::before {
        content: "";
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        opacity: 0.03;
        background-image: 
            radial-gradient(circle at 20% 30%, #5F8D4E 1px, transparent 1px),
            radial-gradient(circle at 80% 70%, #5F8D4E 1px, transparent 1px),
            radial-gradient(circle at 50% 50%, #5F8D4E 1px, transparent 1px);
        background-size: 100px 100px, 150px 150px, 200px 200px;
        pointer-events: none;
        z-index: 0;
    }
    
    /* Block container */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        background: rgba(255, 255, 255, 0.98);
        border-radius: 20px;
        margin: 20px;
        box-shadow: 0 10px 40px rgba(95, 141, 78, 0.15);
        backdrop-filter: blur(10px);
        position: relative;
        z-index: 1;
    }
    
    /* Decorative corner elements */
    .block-container::before {
        content: "✦";
        position: absolute;
        top: 20px;
        left: 20px;
        font-size: 24px;
        color: #5F8D4E;
        opacity: 0.2;
    }
    
    .block-container::after {
        content: "✦";
        position: absolute;
        bottom: 20px;
        right: 20px;
        font-size: 24px;
        color: #5F8D4E;
        opacity: 0.2;
    }
    
    /* Header styling */
    h1 {
        color: #2F5233;
        font-family: 'Playfair Display', serif;
        font-weight: 700;
        text-align: center;
        margin-bottom: 2rem;
        animation: fadeInDown 0.8s ease-in-out;
        text-shadow: 2px 2px 4px rgba(95, 141, 78, 0.1);
    }
    
    h2, h3 {
        color: #3D6344;
        font-weight: 600;
        margin-top: 2rem;
    }
    
    /* Metric cards with sage green gradient */
    [data-testid="stMetric"] {
        background: linear-gradient(135deg, #5F8D4E 0%, #A8C69F 100%);
        padding: 25px;
        border-radius: 18px;
        box-shadow: 0 8px 20px rgba(95, 141, 78, 0.25);
        border: 2px solid rgba(255, 255, 255, 0.3);
        color: white;
        animation: slideInUp 0.6s ease-in-out;
        transition: transform 0.3s ease;
    }
    
    [data-testid="stMetric"]:hover {
        transform: translateY(-5px);
    }
    
    [data-testid="stMetric"] label {
        color: rgba(255,255,255,0.9) !important;
        font-size: 0.9rem !important;
        font-weight: 500 !important;
    }
    
    [data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: white !important;
        font-size: 2rem !important;
        font-weight: 700 !important;
    }
    
    /* Icon styles */
    .icon {
        font-size: 1.5rem;
        margin-right: 8px;
        vertical-align: middle;
    }
    
    /* Buttons with sage green theme */
    .stButton > button {
        background: linear-gradient(135deg, #5F8D4E 0%, #7BA35C 100%);
        color: white;
        border: none;
        padding: 14px 32px;
        border-radius: 25px;
        font-weight: 600;
        box-shadow: 0 4px 15px rgba(95, 141, 78, 0.3);
        border: 2px solid rgba(255, 255, 255, 0.2);
        transition: all 0.3s ease;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(95, 141, 78, 0.4);
        background: linear-gradient(135deg, #6FA35D 0%, #8BB46C 100%);
    }
    
    .stButton > button:active {
        transform: translateY(-1px);
    }
    
    /* Input fields with sage green accents */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stSelectbox > div > div > select {
        border: 2px solid #D4E4CC;
        border-radius: 12px;
        padding: 12px;
        transition: all 0.3s ease;
        background: rgba(255, 255, 255, 0.9);
    }
    
    .stTextInput > div > div > input:focus,
    .stNumberInput > div > div > input:focus,
    .stSelectbox > div > div > select:focus {
        border-color: #5F8D4E;
        box-shadow: 0 0 0 3px rgba(95, 141, 78, 0.15);
        outline: none;
    }
    
    /* Sidebar with sage green gradient */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #2F5233 0%, #5F8D4E 100%);
        border-right: 3px solid rgba(168, 198, 159, 0.3);
    }
    
    /* Sidebar toggle button */
    [data-testid="collapsedControl"] {
        background: #5F8D4E;
        color: white;
    }
    
    /* File uploader styling */
    [data-testid="stFileUploader"] {
        background: rgba(255, 255, 255, 0.9);
        border: 2px dashed #5F8D4E;
        border-radius: 12px;
        padding: 20px;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: #2F5233;
        background: rgba(168, 198, 159, 0.1);
    }
    
    [data-testid="stSidebar"] .css-1d391kg {
        color: white;
    }
    
    [data-testid="stSidebar"] h1, 
    [data-testid="stSidebar"] h2, 
    [data-testid="stSidebar"] h3 {
        color: #E8ECD7;
    }
    
    /* Radio buttons in sidebar */
    [data-testid="stSidebar"] .stRadio > label {
        color: #E8ECD7;
    }
    
    /* Success/Error messages with sage theme */
    .stSuccess {
        background: linear-gradient(90deg, #E8F5E9 0%, #C8E6C9 100%);
        border-left: 5px solid #5F8D4E;
        padding: 1rem;
        border-radius: 10px;
        animation: slideInRight 0.5s ease;
        box-shadow: 0 4px 12px rgba(95, 141, 78, 0.15);
    }
    
    .stError {
        background: linear-gradient(90deg, #FFEBEE 0%, #FFCDD2 100%);
        border-left: 5px solid #C62828;
        padding: 1rem;
        border-radius: 10px;
        animation: shake 0.5s ease;
        box-shadow: 0 4px 12px rgba(198, 40, 40, 0.15);
    }
    
    .stWarning {
        background: linear-gradient(90deg, #FFF9E6 0%, #FFE9B3 100%);
        border-left: 5px solid #F57C00;
        padding: 1rem;
        border-radius: 10px;
    }
    
    .stInfo {
        background: linear-gradient(90deg, #E3F2FD 0%, #BBDEFB 100%);
        border-left: 5px solid #1976D2;
        padding: 1rem;
        border-radius: 10px;
    }
    
    /* Elegant leaf doodles */
    .leaf-doodle {
        position: absolute;
        opacity: 0.08;
        pointer-events: none;
    }
    
    /* DataFrames with sage theme */
    .dataframe {
        border: 2px solid #D4E4CC !important;
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 4px 12px rgba(95, 141, 78, 0.1);
        overflow: hidden;
    }
    
    .dataframe thead tr th {
        background: linear-gradient(135deg, #5F8D4E 0%, #7BA35C 100%);
        color: white !important;
        font-weight: 600;
        padding: 14px;
        text-transform: uppercase;
        font-size: 0.85rem;
        letter-spacing: 0.5px;
    }
    
    .dataframe tbody tr:hover {
        background-color: rgba(168, 198, 159, 0.15);
        transition: background-color 0.3s ease;
    }
    
    .dataframe tbody tr:nth-child(even) {
        background-color: rgba(232, 236, 215, 0.3);
    }
    
    /* Animations */
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideInRight {
        from {
            opacity: 0;
            transform: translateX(20px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    @keyframes shake {
        0%, 100% { transform: translateX(0); }
        25% { transform: translateX(-10px); }
        75% { transform: translateX(10px); }
    }
    
    /* Tabs with sage green theme */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        border-bottom: 3px solid #D4E4CC;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: rgba(232, 236, 215, 0.4);
        border-radius: 12px 12px 0 0;
        border: 2px solid transparent;
        padding: 12px 24px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background-color: rgba(168, 198, 159, 0.3);
        border-color: #A8C69F;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #5F8D4E 0%, #7BA35C 100%);
        color: white;
        border-color: #5F8D4E;
        box-shadow: 0 4px 12px rgba(95, 141, 78, 0.25);
    }
    
    /* Loading spinner with sage green */
    .stSpinner > div {
        border-top-color: #5F8D4E !important;
    }
    
    /* Progress bar */
    .stProgress > div > div {
        background-color: #5F8D4E;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'data_handler' not in st.session_state:
    st.session_state.data_handler = DataHandler()
if 'last_refresh' not in st.session_state:
    st.session_state.last_refresh = datetime.now()

def show_animated_header():
    """Display animated header with professional icons"""
    st.markdown("""
        <div style='text-align: center; padding: 20px 0; position: relative;'>
            <div style='position: absolute; left: 20%; top: 0; font-size: 40px; opacity: 0.1;'>🌿</div>
            <div style='position: absolute; right: 20%; top: 0; font-size: 40px; opacity: 0.1;'>🌿</div>
            <h1 style='color: #2F5233; margin-bottom: 10px; font-family: "Playfair Display", serif;'>
                <i class="fas fa-graduation-cap" style="margin-right: 15px; color: #5F8D4E;"></i>
                Student Analytics System
                <i class="fas fa-chart-line" style="margin-left: 15px; color: #5F8D4E;"></i>
            </h1>
            <p style='color: #5F8D4E; font-size: 1.15rem; font-weight: 500; margin-top: 10px;'>
                <i class="fas fa-lightbulb" style="margin-right: 8px;"></i>
                Transforming Data into Insights
            </p>
            <div style='width: 100px; height: 3px; background: linear-gradient(90deg, transparent, #5F8D4E, transparent); margin: 20px auto;'></div>
        </div>
    """, unsafe_allow_html=True)

def create_metric_card(label, value, delta=None, delta_color="normal"):
    """Create animated metric card"""
    st.metric(label=label, value=value, delta=delta, delta_color=delta_color)

def dashboard_overview():
    """Display dashboard overview with key metrics"""
    show_animated_header()
    
    # Load data
    data_handler = st.session_state.data_handler
    data_handler.reload_data()
    
    if data_handler.data.empty:
        st.warning("📝 No data available. Please add student records to get started!")
        return
    
    # Create analytics objects
    analytics = PerformanceAnalytics(data_handler.data)
    visualizer = Visualizer()
    
    # Key metrics in columns
    st.subheader("📈 Key Performance Indicators")
    col1, col2, col3, col4 = st.columns(4)
    
    trends = analytics.get_performance_trends()
    pass_fail = analytics.get_pass_fail_statistics()
    
    with col1:
        create_metric_card("Total Students", trends['total_students'], "👥")
    
    with col2:
        create_metric_card("Average Score", f"{trends['average_percentage']}%", "📊")
    
    with col3:
        create_metric_card("Pass Rate", f"{pass_fail['pass_rate']}%", "✅")
    
    with col4:
        highest = trends['highest_percentage']
        create_metric_card("Highest Score", f"{highest}%", "🏆")
    
    st.markdown("---")
    
    # Charts in tabs
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Grade Distribution", "🏆 Top Performers", 
                                       "📚 Subject Analysis", "🎓 Class Analysis"])
    
    with tab1:
        with st.spinner("Creating visualization..."):
            fig = visualizer.create_grade_distribution_chart(analytics)
            if fig:
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No data available for grade distribution")
    
    with tab2:
        n_top = st.slider("Number of top students to show", 5, 20, 10)
        with st.spinner("Loading top performers..."):
            fig = visualizer.create_top_performers_chart(analytics, n_top)
            if fig:
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No data available for top performers")
    
    with tab3:
        with st.spinner("Analyzing subjects..."):
            fig = visualizer.create_subject_performance_chart(analytics)
            if fig:
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No data available for subject analysis")
    
    with tab4:
        with st.spinner("Analyzing classes..."):
            fig = visualizer.create_class_performance_chart(analytics)
            if fig:
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No data available for class analysis")
    
    # Pass/Fail statistics
    st.markdown("---")
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("✅ Pass/Fail Statistics")
        fig_pass_fail = visualizer.create_pass_fail_chart(analytics)
        if fig_pass_fail:
            st.plotly_chart(fig_pass_fail, use_container_width=True)
    
    with col2:
        st.subheader("📉 Students Needing Attention")
        weak_students = analytics.get_weak_students(40)
        if not weak_students.empty:
            st.dataframe(weak_students[['StudentID', 'Name', 'Class', 'Percentage', 'Grade']], 
                        use_container_width=True, height=400)
        else:
            st.success("🎉 All students are performing above 40%!")

def student_management():
    """Student management interface"""
    st.header("👨‍🎓 Student Management")
    
    data_handler = st.session_state.data_handler
    
    # Tabs for different operations
    tab1, tab2, tab3, tab4 = st.tabs(["➕ Add Student", "✏️ Update Marks", 
                                       "🗑️ Delete Record", "👀 View Students"])
    
    with tab1:
        st.subheader("Add New Student Record")
        
        col1, col2 = st.columns(2)
        
        with col1:
            student_id = st.text_input("Student ID", placeholder="e.g., S001")
            name = st.text_input("Student Name", placeholder="e.g., John Doe")
            class_name = st.text_input("Class", placeholder="e.g., 10-A")
        
        with col2:
            subject = st.text_input("Subject", placeholder="e.g., Mathematics")
            marks = st.number_input("Marks", min_value=0.0, max_value=100.0, value=0.0, step=0.5)
        
        if st.button("➕ Add Student Record", use_container_width=True):
            with st.spinner("Adding student..."):
                success, message = data_handler.add_student(student_id, name, class_name, 
                                                            subject, marks)
                time.sleep(0.3)  # Animation delay
                
                if success:
                    st.success(f"✅ {message[0]}")
                    st.balloons()
                else:
                    for error in message:
                        st.error(f"❌ {error}")
    
    with tab2:
        st.subheader("Update Student Marks")
        
        students = data_handler.get_unique_students()
        
        if students.empty:
            st.info("No students available. Please add students first.")
        else:
            col1, col2 = st.columns(2)
            
            with col1:
                student_options = [f"{row['StudentID']} - {row['Name']}" 
                                 for _, row in students.iterrows()]
                selected_student = st.selectbox("Select Student", student_options)
                
                if selected_student:
                    student_id = selected_student.split(" - ")[0]
                    student_records = data_handler.get_student_by_id(student_id)
                    subjects = student_records['Subject'].tolist()
                    
                    selected_subject = st.selectbox("Select Subject", subjects)
            
            with col2:
                new_marks = st.number_input("New Marks", min_value=0.0, max_value=100.0, 
                                           value=0.0, step=0.5)
            
            if st.button("✏️ Update Marks", use_container_width=True):
                with st.spinner("Updating marks..."):
                    success, message = data_handler.update_student(student_id, 
                                                                   selected_subject, new_marks)
                    time.sleep(0.3)
                    
                    if success:
                        st.success(f"✅ {message}")
                    else:
                        st.error(f"❌ {message}")
    
    with tab3:
        st.subheader("Delete Student Record")
        
        students = data_handler.get_unique_students()
        
        if students.empty:
            st.info("No students available.")
        else:
            col1, col2 = st.columns(2)
            
            with col1:
                student_options = [f"{row['StudentID']} - {row['Name']}" 
                                 for _, row in students.iterrows()]
                selected_student = st.selectbox("Select Student", student_options, key="delete")
                
                if selected_student:
                    student_id = selected_student.split(" - ")[0]
                    student_records = data_handler.get_student_by_id(student_id)
                    subjects = ['All Subjects'] + student_records['Subject'].tolist()
                    
                    selected_subject = st.selectbox("Select Subject to Delete", subjects)
            
            with col2:
                st.warning("⚠️ This action cannot be undone!")
            
            if st.button("🗑️ Delete Record", use_container_width=True):
                with st.spinner("Deleting record..."):
                    subject_to_delete = None if selected_subject == 'All Subjects' else selected_subject
                    success, message = data_handler.delete_student(student_id, subject_to_delete)
                    time.sleep(0.3)
                    
                    if success:
                        st.success(f"✅ {message}")
                    else:
                        st.error(f"❌ {message}")
    
    with tab4:
        st.subheader("View All Students")
        
        search = st.text_input("🔍 Search by Student ID or Name", "")
        
        all_data = data_handler.get_all_students()
        
        if not all_data.empty:
            if search:
                mask = (all_data['StudentID'].str.contains(search, case=False, na=False) | 
                       all_data['Name'].str.contains(search, case=False, na=False))
                filtered_data = all_data[mask]
            else:
                filtered_data = all_data
            
            st.dataframe(filtered_data, use_container_width=True, height=500)
            st.info(f"📊 Showing {len(filtered_data)} records")
        else:
            st.info("No records available.")

def analytics_page():
    """Detailed analytics page"""
    st.header("📊 Detailed Analytics")
    
    data_handler = st.session_state.data_handler
    data_handler.reload_data()
    
    if data_handler.data.empty:
        st.warning("No data available for analytics.")
        return
    
    analytics = PerformanceAnalytics(data_handler.data)
    
    # Subject-wise analysis
    st.subheader("📚 Subject-wise Performance")
    subject_analysis = analytics.get_subject_wise_analysis()
    if not subject_analysis.empty:
        st.dataframe(subject_analysis, use_container_width=True)
    
    st.markdown("---")
    
    # Class-wise analysis
    st.subheader("🎓 Class-wise Performance")
    class_analysis = analytics.get_class_wise_analysis()
    if not class_analysis.empty:
        st.dataframe(class_analysis, use_container_width=True)
    
    st.markdown("---")
    
    # Top and weak students
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🏆 Top Performers")
        n = st.slider("Number of students", 5, 20, 10, key="top")
        top_students = analytics.get_top_performers(n)
        if not top_students.empty:
            st.dataframe(top_students[['StudentID', 'Name', 'Class', 'Percentage', 'Grade']], 
                        use_container_width=True, height=400)
    
    with col2:
        st.subheader("📉 Students Needing Support")
        threshold = st.slider("Below percentage", 20, 50, 40, key="weak")
        weak_students = analytics.get_weak_students(threshold)
        if not weak_students.empty:
            st.dataframe(weak_students[['StudentID', 'Name', 'Class', 'Percentage', 'Grade']], 
                        use_container_width=True, height=400)
        else:
            st.success(f"🎉 No students below {threshold}%!")

def data_import_page():
    """CSV Import/Export page"""
    st.header("📁 Data Import & Export")
    
    data_handler = st.session_state.data_handler
    
    # CSV Upload Section
    st.subheader("📤 Upload Your CSV File")
    st.markdown("""
        <div style='background: rgba(95, 141, 78, 0.1); padding: 15px; border-radius: 10px; border-left: 4px solid #5F8D4E;'>
            <p><i class="fas fa-info-circle"></i> <strong>Upload your own student data CSV file</strong></p>
            <p style='margin: 5px 0; color: #5F8D4E;'>Required columns: StudentID, Name, Class, Subject, Marks</p>
        </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "Choose a CSV file", 
        type=['csv'],
        help="Upload a CSV file with columns: StudentID, Name, Class, Subject, Marks"
    )
    
    if uploaded_file is not None:
        try:
            # Read uploaded CSV
            import io
            uploaded_df = pd.read_csv(uploaded_file)
            
            # Validate required columns
            required_columns = ['StudentID', 'Name', 'Class', 'Subject', 'Marks']
            missing_columns = [col for col in required_columns if col not in uploaded_df.columns]
            
            if missing_columns:
                st.error(f"❌ Missing required columns: {', '.join(missing_columns)}")
                st.info("Required columns: StudentID, Name, Class, Subject, Marks")
            else:
                st.success(f"✅ File validated! Found {len(uploaded_df)} records")
                
                # Preview data
                st.subheader("📊 Data Preview")
                st.dataframe(uploaded_df.head(10), use_container_width=True)
                
                col1, col2 = st.columns(2)
                
                with col1:
                    if st.button("✅ Import Data (Replace Current)", use_container_width=True):
                        # Add DateAdded if not present
                        if 'DateAdded' not in uploaded_df.columns:
                            uploaded_df['DateAdded'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                        
                        # Save to CSV
                        data_handler.data = uploaded_df
                        data_handler.save_data()
                        st.success(f"✅ Imported {len(uploaded_df)} records successfully!")
                        st.balloons()
                        time.sleep(1)
                        st.rerun()
                
                with col2:
                    if st.button("➕ Import Data (Append to Current)", use_container_width=True):
                        # Add DateAdded if not present
                        if 'DateAdded' not in uploaded_df.columns:
                            uploaded_df['DateAdded'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                        
                        # Append to existing data
                        data_handler.data = pd.concat([data_handler.data, uploaded_df], ignore_index=True)
                        data_handler.save_data()
                        st.success(f"✅ Appended {len(uploaded_df)} records successfully!")
                        st.balloons()
                        time.sleep(1)
                        st.rerun()
        
        except Exception as e:
            st.error(f"❌ Error reading file: {str(e)}")
            st.info("Please ensure your CSV file is properly formatted")
    
    st.markdown("---")
    
    # Download Current Data
    st.subheader("📥 Download Current Data")
    
    if not data_handler.data.empty:
        col1, col2 = st.columns(2)
        
        with col1:
            csv = data_handler.data.to_csv(index=False)
            st.download_button(
                label="📥 Download Full Dataset (CSV)",
                data=csv,
                file_name=f"student_data_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv",
                use_container_width=True
            )
        
        with col2:
            # Sample CSV template
            template_df = pd.DataFrame({
                'StudentID': ['S001', 'S002'],
                'Name': ['John Doe', 'Jane Smith'],
                'Class': ['10-A', '10-A'],
                'Subject': ['Mathematics', 'Mathematics'],
                'Marks': [85.5, 92.0]
            })
            template_csv = template_df.to_csv(index=False)
            st.download_button(
                label="📋 Download CSV Template",
                data=template_csv,
                file_name="student_data_template.csv",
                mime="text/csv",
                use_container_width=True
            )
        
        st.info(f"📊 Current database has {len(data_handler.data)} records for {data_handler.data['StudentID'].nunique()} students")
    else:
        st.warning("No data available. Upload a CSV file to get started!")

def reports_page():
    """Reports generation page"""
    st.header("📄 Reports & Export")
    
    data_handler = st.session_state.data_handler
    data_handler.reload_data()
    
    if data_handler.data.empty:
        st.warning("No data available for reports.")
        return
    
    analytics = PerformanceAnalytics(data_handler.data)
    report_gen = ReportGenerator()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📝 Generate Summary Report")
        if st.button("Generate Text Report", use_container_width=True):
            with st.spinner("Generating report..."):
                success, result = report_gen.generate_summary_report(analytics)
                time.sleep(0.5)
                
                if success:
                    st.success(f"✅ Report generated: {result}")
                    with open(result, 'r', encoding='utf-8') as f:
                        st.download_button("⬇️ Download Report", f.read(), 
                                         file_name=result.split('\\')[-1])
                else:
                    st.error(f"❌ Error: {result}")
        
        st.markdown("---")
        
        if st.button("Generate HTML Report", use_container_width=True):
            with st.spinner("Creating HTML report..."):
                success, result = report_gen.create_html_report(analytics)
                time.sleep(0.5)
                
                if success:
                    st.success(f"✅ HTML report created: {result}")
                else:
                    st.error(f"❌ Error: {result}")
    
    with col2:
        st.subheader("📊 Export to CSV")
        if st.button("Export All Data", use_container_width=True):
            with st.spinner("Exporting data..."):
                success, result = report_gen.export_to_csv(analytics)
                time.sleep(0.5)
                
                if success:
                    st.success(f"✅ Exported {len(result)} files")
                    for file in result:
                        st.text(f"📄 {file}")
                else:
                    st.error(f"❌ Error: {result}")
    
    # Email report section
    st.markdown("---")
    st.subheader("📧 Email Reports")
    
    # Quick Send Option (using pre-configured email)
    with st.expander("✉️ Quick Send (Easy - No Setup Needed)", expanded=True):
        st.info("Send reports quickly using the system's default email. Just enter recipient address.")
        
        recipient_quick = st.text_input("Recipient Email Address", key="quick_recipient", 
                                       placeholder="example@school.com")
        subject_quick = st.text_input("Email Subject", 
                                      value=f"Student Analytics Report - {datetime.now().strftime('%B %Y')}", 
                                      key="quick_subject")
        
        if st.button("📧 Send Report (Quick)", use_container_width=True, key="quick_send"):
            if not recipient_quick:
                st.error("Please enter recipient email address")
            else:
                # Try to load credentials from .env file
                try:
                    from dotenv import load_dotenv
                    import os
                    
                    load_dotenv()
                    sender_email = os.getenv('SENDER_EMAIL')
                    sender_password = os.getenv('SENDER_PASSWORD')
                    
                    if sender_email and sender_password:
                        with st.spinner("Generating and sending report..."):
                            # Generate report first
                            success_report, report_path = report_gen.generate_summary_report(analytics)
                            
                            if success_report:
                                # Send email
                                body = f"""
                                <html>
                                <body style='font-family: Arial, sans-serif;'>
                                    <h2 style='color: #5F8D4E;'>Student Analytics Report</h2>
                                    <p>Please find attached the comprehensive student performance report.</p>
                                    <p><strong>Report Generated:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
                                    <hr>
                                    <p style='color: #666; font-size: 0.9em;'>
                                        This is an automated report from the Student Analytics System.
                                    </p>
                                </body>
                                </html>
                                """
                                
                                email_success, message = report_gen.send_email_report(
                                    recipient_quick, subject_quick, body, [report_path],
                                    from_email=sender_email, password=sender_password
                                )
                                
                                if email_success:
                                    st.success(f"✅ Report sent successfully to {recipient_quick}!")
                                    st.balloons()
                                else:
                                    st.error(f"❌ Failed to send: {message}")
                            else:
                                st.error("Failed to generate report")
                    else:
                        st.warning("⚠️ Quick send not configured. Please use manual send below or contact administrator.")
                        st.info("Admin: Create a .env file with SENDER_EMAIL and SENDER_PASSWORD")
                
                except ImportError:
                    st.error("python-dotenv not installed. Use manual send below.")
                except Exception as e:
                    st.error(f"Error: {str(e)}")
    
    # Manual Send Option (user provides their own credentials)
    with st.expander("🔧 Manual Send (Use Your Own Email)", expanded=False):
        st.info("Send using your own email account. You'll need your email credentials.")
        
        col1, col2 = st.columns(2)
        
        with col1:
            to_email = st.text_input("Recipient Email", key="manual_to")
            from_email = st.text_input("Your Email", key="manual_from")
        
        with col2:
            password = st.text_input("Your Email Password", type="password", 
                                    help="For Gmail: Use app password (see EMAIL_SETUP.md)", 
                                    key="manual_pass")
            subject = st.text_input("Email Subject", 
                                  value=f"Student Report - {datetime.now().strftime('%B %Y')}", 
                                  key="manual_subject")
        
        if st.button("📧 Send Email Report (Manual)", use_container_width=True, key="manual_send"):
            if not all([to_email, from_email, password]):
                st.error("Please fill in all fields")
            else:
                with st.spinner("Sending email..."):
                    # Generate report first
                    success, report_path = report_gen.generate_summary_report(analytics)
                    
                    if success:
                        body = """
                        <html>
                        <body>
                        <h2>Student Analytics Report</h2>
                        <p>Please find the attached comprehensive analytics report.</p>
                        <p>Generated by Student Analytics System</p>
                        </body>
                        </html>
                        """
                        
                        email_success, message = report_gen.send_email_report(
                            to_email, subject, body, [report_path],
                            from_email=from_email, password=password
                        )
                        
                        if email_success:
                            st.success(f"✅ Email sent successfully to {to_email}!")
                        else:
                            st.error(f"❌ {message}")
                    else:
                        st.error("Failed to generate report")

def main():
    """Main application"""
    # Sidebar navigation with professional icons
    with st.sidebar:
        st.markdown("""
            <div style='text-align: center; padding: 20px 0;'>
                <i class="fas fa-user-graduate" style="font-size: 64px; color: #E8ECD7; margin-bottom: 15px;"></i>
                <h2 style='color: #E8ECD7; margin: 0; font-family: "Playfair Display", serif;'>
                    <i class="fas fa-bars" style="margin-right: 10px;"></i>Navigation
                </h2>
                <div style='width: 60px; height: 2px; background: #A8C69F; margin: 15px auto;'></div>
            </div>
        """, unsafe_allow_html=True)
        
        page = st.radio(
            "Go to",
            [
                "📊 Dashboard", 
                "📁 Import/Export Data",
                "👤 Manage Students", 
                "📈 Analytics", 
                "📄 Reports"
            ],
            label_visibility="collapsed"
        )
        
        st.markdown("---")
        
        # Stats in sidebar with professional styling
        data_handler = st.session_state.data_handler
        st.markdown(f"""
            <div style='background: rgba(232, 236, 215, 0.2); padding: 15px; border-radius: 10px; margin: 10px 0; border-left: 4px solid #A8C69F;'>
                <p style='color: #E8ECD7; margin: 5px 0;'><i class="fas fa-database"></i> <strong>Total Records:</strong> {len(data_handler.data)}</p>
                <p style='color: #E8ECD7; margin: 5px 0;'><i class="fas fa-users"></i> <strong>Unique Students:</strong> {data_handler.data['StudentID'].nunique() if not data_handler.data.empty else 0}</p>
                <p style='color: #E8ECD7; margin: 5px 0;'><i class="fas fa-clock"></i> <strong>Last Updated:</strong> {st.session_state.last_refresh.strftime('%H:%M:%S')}</p>
            </div>
        """, unsafe_allow_html=True)
        
        if st.button("🔄 Refresh Data", use_container_width=True):
            data_handler.reload_data()
            st.session_state.last_refresh = datetime.now()
            st.rerun()
        
        st.markdown("---")
        st.markdown("""
            <div style='text-align: center; padding: 15px 0;'>
                <p style='color: #A8C69F; font-size: 0.85rem; margin: 5px 0;'>
                    <i class="fas fa-leaf"></i> Powered by TEYZIX
                </p>
                <p style='color: #E8ECD7; font-size: 0.75rem; opacity: 0.7;'>
                    © 2024 Student Analytics
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    # Route to pages
    if page == "📊 Dashboard":
        dashboard_overview()
    elif page == "📁 Import/Export Data":
        data_import_page()
    elif page == "👤 Manage Students":
        student_management()
    elif page == "📈 Analytics":
        analytics_page()
    elif page == "📄 Reports":
        reports_page()

if __name__ == "__main__":
    main()
