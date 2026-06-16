"""
Visualization Module
Creates beautiful charts and graphs for analytics
"""

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10


class Visualizer:
    """Creates various visualizations for student analytics"""
    
    def __init__(self, output_dir='assets'):
        """Initialize visualizer"""
        self.output_dir = output_dir
        self.ensure_output_directory()
        # Sage green color palette
        self.color_palette = ['#5F8D4E', '#A8C69F', '#7BA35C', '#E8ECD7', '#3D6344', '#93B48A']
    
    def ensure_output_directory(self):
        """Create output directory if it doesn't exist"""
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
    
    def create_grade_distribution_chart(self, analytics):
        """Create grade distribution pie chart"""
        grade_dist = analytics.get_grade_distribution()
        
        if not grade_dist:
            return None
        
        grades = list(grade_dist.keys())
        counts = list(grade_dist.values())
        
        fig = go.Figure(data=[go.Pie(
            labels=grades,
            values=counts,
            hole=0.4,
            marker=dict(colors=['#5F8D4E', '#7BA35C', '#A8C69F', '#C4D9B8', '#D4E4CC', '#E8ECD7', '#FFA07A', '#FF6347']),
            textinfo='label+percent',
            textfont=dict(size=14, color='white', family='Inter')
        )])
        
        fig.update_layout(
            title="Grade Distribution",
            showlegend=True,
            height=500,
            font=dict(family="Arial, sans-serif", size=14)
        )
        
        return fig
    
    def create_class_performance_chart(self, analytics):
        """Create class-wise performance bar chart"""
        class_analysis = analytics.get_class_wise_analysis()
        
        if class_analysis.empty:
            return None
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=class_analysis['Class'],
            y=class_analysis['Average'],
            text=class_analysis['Average'].round(2),
            textposition='outside',
            marker=dict(
                color=class_analysis['Average'],
                colorscale=[[0, '#E8ECD7'], [0.5, '#A8C69F'], [1, '#5F8D4E']],
                showscale=True
            ),
            name='Average Marks'
        ))
        
        fig.update_layout(
            title="Class-wise Average Performance",
            xaxis_title="Class",
            yaxis_title="Average Marks",
            height=500,
            showlegend=False
        )
        
        return fig
    
    def create_subject_performance_chart(self, analytics):
        """Create subject-wise performance bar chart"""
        subject_analysis = analytics.get_subject_wise_analysis()
        
        if subject_analysis.empty:
            return None
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=subject_analysis['Subject'],
            y=subject_analysis['Average'],
            text=subject_analysis['Average'].round(2),
            textposition='outside',
            marker=dict(
                color=subject_analysis['Average'],
                colorscale=[[0, '#D4E4CC'], [0.5, '#7BA35C'], [1, '#2F5233']],
                showscale=True
            ),
            name='Average Marks'
        ))
        
        fig.update_layout(
            title="Subject-wise Average Performance",
            xaxis_title="Subject",
            yaxis_title="Average Marks",
            height=500
        )
        
        return fig
    
    def create_top_performers_chart(self, analytics, n=10):
        """Create top performers horizontal bar chart"""
        top_performers = analytics.get_top_performers(n)
        
        if top_performers.empty:
            return None
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            y=top_performers['Name'],
            x=top_performers['Percentage'],
            orientation='h',
            text=top_performers['Percentage'].round(2).astype(str) + '%',
            textposition='outside',
            marker=dict(
                color=top_performers['Percentage'],
                colorscale=[[0, '#C4D9B8'], [0.5, '#7BA35C'], [1, '#2F5233']],
                showscale=True,
                line=dict(color='white', width=2)
            )
        ))
        
        fig.update_layout(
            title=f"Top {n} Performers",
            xaxis_title="Percentage",
            yaxis_title="Student Name",
            height=600,
            yaxis=dict(autorange="reversed")
        )
        
        return fig
    
    def create_pass_fail_chart(self, analytics):
        """Create pass/fail statistics chart"""
        stats = analytics.get_pass_fail_statistics()
        
        if stats['total'] == 0:
            return None
        
        fig = go.Figure()
        
        fig.add_trace(go.Bar(
            x=['Passed', 'Failed'],
            y=[stats['passed'], stats['failed']],
            text=[stats['passed'], stats['failed']],
            textposition='outside',
            marker=dict(
                color=['#5F8D4E', '#D32F2F'],
                line=dict(color='white', width=2)
            ),
            textfont=dict(size=16, color='#2F5233', family='Inter')
        ))
        
        fig.update_layout(
            title=f"Pass/Fail Statistics (Pass Rate: {stats['pass_rate']}%)",
            yaxis_title="Number of Students",
            height=400,
            showlegend=False
        )
        
        return fig
    
    def create_performance_distribution_chart(self, analytics):
        """Create performance distribution histogram"""
        all_perf = analytics.get_all_students_performance()
        
        if all_perf.empty:
            return None
        
        fig = go.Figure()
        
        fig.add_trace(go.Histogram(
            x=all_perf['Percentage'],
            nbinsx=20,
            marker=dict(
                color='#5F8D4E',
                line=dict(color='white', width=2),
                opacity=0.85
            ),
            name='Students'
        ))
        
        fig.update_layout(
            title="Performance Distribution",
            xaxis_title="Percentage",
            yaxis_title="Number of Students",
            height=400,
            showlegend=False
        )
        
        return fig
