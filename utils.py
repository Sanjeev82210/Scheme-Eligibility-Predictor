"""
Utility Functions Module
Provides helper functions for PDF generation, explanations, and more
"""

import pandas as pd
from io import BytesIO
from reportlab.lib.pagesizes import letter, A4
from reportlab.pdfgen import canvas
from reportlab.lib.utils import ImageReader
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Image
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import inch
from datetime import datetime
import os


class PDFReportGenerator:
    """Generate comprehensive PDF reports for scheme eligibility"""
    
    def __init__(self):
        self.scheme_info = {
            "S001": {
                "name": "PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)",
                "description": "Direct income support to farmers with landholdings up to 2 hectares. Provides ₹6,000 per year in three equal installments.",
                "eligibility": "Farmers/Cultivators with annual income ≤ ₹2,50,000",
                "benefits": "Financial assistance, Direct bank transfer, No middlemen"
            },
            "S002": {
                "name": "National Scholarship for Students",
                "description": "Financial assistance for meritorious students from economically weaker sections to pursue higher education.",
                "eligibility": "Students aged 14-25 with family income ≤ ₹3,00,000",
                "benefits": "Tuition fee support, Living allowance, Book allowance"
            },
            "S003": {
                "name": "Women Entrepreneurship Program",
                "description": "Support scheme for women entrepreneurs to start and grow their businesses with subsidized loans and training.",
                "eligibility": "Women in Entrepreneur/MSME/Self-Employed categories",
                "benefits": "Low-interest loans, Business training, Mentorship, Marketing support"
            },
            "S004": {
                "name": "Senior Citizen Pension Yojana",
                "description": "Monthly pension scheme for senior citizens to ensure financial security in old age.",
                "eligibility": "Citizens aged ≥ 60 years with income ≤ ₹6,00,000",
                "benefits": "Monthly pension, Healthcare benefits, Travel concessions"
            },
            "S005": {
                "name": "Telangana State Skill Mission",
                "description": "Skill development and employment program for youth in Telangana to enhance employability.",
                "eligibility": "Youth aged 18-35 residing in Telangana",
                "benefits": "Free skill training, Job placement assistance, Certification"
            },
            "S006": {
                "name": "SC/ST Welfare Scheme",
                "description": "Comprehensive welfare program for Scheduled Caste and Scheduled Tribe communities covering education, employment, and social security.",
                "eligibility": "SC/ST category individuals with income ≤ ₹4,00,000",
                "benefits": "Education scholarships, Employment support, Housing assistance"
            },
            "S007": {
                "name": "MSME Support Scheme",
                "description": "Support program for Micro, Small, and Medium Enterprises with credit facilities and technology upgradation.",
                "eligibility": "MSME/Entrepreneur with income ≤ ₹5,00,000",
                "benefits": "Working capital loans, Technology support, Export assistance"
            }
        }
    
    def generate_detailed_report(self, form_data, predictions, model_metrics=None):
        """Generate comprehensive PDF report with predictions and details"""
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4, 
                               rightMargin=50, leftMargin=50,
                               topMargin=50, bottomMargin=50)
        
        # Container for the 'Flowable' objects
        elements = []
        
        # Define styles
        styles = getSampleStyleSheet()
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=20,
            textColor=colors.HexColor('#2C3E50'),
            spaceAfter=30,
            alignment=1  # Center
        )
        
        heading_style = ParagraphStyle(
            'CustomHeading',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#34495E'),
            spaceAfter=12,
            spaceBefore=12
        )
        
        normal_style = styles['Normal']
        normal_style.fontSize = 10
        
        # Title
        title = Paragraph("Government Scheme Eligibility Report", title_style)
        elements.append(title)
        elements.append(Spacer(1, 20))
        
        # Report metadata
        report_date = datetime.now().strftime("%B %d, %Y at %I:%M %p")
        metadata = Paragraph(f"<b>Report Generated:</b> {report_date}", normal_style)
        elements.append(metadata)
        elements.append(Spacer(1, 20))
        
        # User Information Section
        user_info_heading = Paragraph("Applicant Information", heading_style)
        elements.append(user_info_heading)
        
        user_data = [
            ['Field', 'Value'],
            ['Age', f"{form_data.get('age', 'N/A')} years"],
            ['Annual Income', f"₹{float(form_data.get('income', 0)):,.2f}"],
            ['Occupation', form_data.get('occupation', 'N/A')],
            ['Category', form_data.get('category', 'N/A')],
            ['Location', form_data.get('location', 'N/A')],
            ['Education', form_data.get('education', 'N/A')],
            ['Family Size', form_data.get('family_size', 'N/A')],
            ['Work Experience', f"{form_data.get('years_experience', 'N/A')} years"]
        ]
        
        user_table = Table(user_data, colWidths=[2.5*inch, 3.5*inch])
        user_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#3498DB')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTNAME', (0, 1), (0, -1), 'Helvetica-Bold'),
        ]))
        
        elements.append(user_table)
        elements.append(Spacer(1, 30))
        
        # Eligibility Results Section
        eligible_schemes = [p for p in predictions if p['eligible'] and p['probability'] > 50]
        
        if eligible_schemes:
            # Eligible Schemes
            eligible_heading = Paragraph(
                f"<font color='green'><b>✓ Eligible Schemes ({len(eligible_schemes)})</b></font>", 
                heading_style
            )
            elements.append(eligible_heading)
            elements.append(Spacer(1, 10))
            
            for pred in eligible_schemes:
                scheme_id = pred['scheme_id']
                scheme_details = self.scheme_info.get(scheme_id, {})
                
                # Scheme name with confidence
                scheme_title = Paragraph(
                    f"<b>{scheme_id}: {pred['scheme_name']}</b> "
                    f"<font color='green'>(Confidence: {pred['probability']:.1f}%)</font>",
                    normal_style
                )
                elements.append(scheme_title)
                elements.append(Spacer(1, 5))
                
                # Description
                if 'description' in scheme_details:
                    desc = Paragraph(f"<i>{scheme_details['description']}</i>", normal_style)
                    elements.append(desc)
                    elements.append(Spacer(1, 5))
                
                # Eligibility criteria
                if 'eligibility' in scheme_details:
                    eligibility = Paragraph(
                        f"<b>Eligibility:</b> {scheme_details['eligibility']}", 
                        normal_style
                    )
                    elements.append(eligibility)
                    elements.append(Spacer(1, 5))
                
                # Benefits
                if 'benefits' in scheme_details:
                    benefits = Paragraph(
                        f"<b>Benefits:</b> {scheme_details['benefits']}", 
                        normal_style
                    )
                    elements.append(benefits)
                    elements.append(Spacer(1, 5))
                
                # Explanation
                explanation = Paragraph(
                    f"<b>Why Eligible:</b> {pred.get('explanation', 'Based on your profile parameters.')}", 
                    normal_style
                )
                elements.append(explanation)
                elements.append(Spacer(1, 15))
        
        else:
            # No eligible schemes
            no_eligible = Paragraph(
                "<font color='red'><b>❌ No Eligible Schemes Found</b></font>", 
                heading_style
            )
            elements.append(no_eligible)
            elements.append(Spacer(1, 10))
            
            reasons = Paragraph(
                "Based on your profile, you do not currently meet the eligibility criteria for any schemes. "
                "This could be due to:<br/>"
                "• Income exceeds the threshold limits<br/>"
                "• Age does not fall within required range<br/>"
                "• Occupation category not covered<br/>"
                "• Location or category restrictions<br/><br/>"
                "Please review the scheme criteria and update your information if needed.",
                normal_style
            )
            elements.append(reasons)
            elements.append(Spacer(1, 20))
        
        # All Schemes Summary
        elements.append(PageBreak())
        summary_heading = Paragraph("All Schemes - Prediction Summary", heading_style)
        elements.append(summary_heading)
        elements.append(Spacer(1, 10))
        
        summary_data = [['Scheme ID', 'Scheme Name', 'Confidence', 'Status']]
        for pred in sorted(predictions, key=lambda x: x['probability'], reverse=True):
            status = '✓ Eligible' if pred['eligible'] and pred['probability'] > 50 else '✗ Not Eligible'
            summary_data.append([
                pred['scheme_id'],
                pred['scheme_name'][:35],
                f"{pred['probability']:.1f}%",
                status
            ])
        
        summary_table = Table(summary_data, colWidths=[0.8*inch, 2.7*inch, 1.2*inch, 1.3*inch])
        summary_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2C3E50')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.lightgrey),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('FONTSIZE', (0, 1), (-1, -1), 9),
        ]))
        
        elements.append(summary_table)
        elements.append(Spacer(1, 30))
        
        # Footer
        footer_text = Paragraph(
            "<i>This is a computer-generated report based on AI/ML predictions. "
            "Please verify eligibility criteria with respective scheme authorities before applying. "
            "For more information, visit official government portals.</i>",
            normal_style
        )
        elements.append(Spacer(1, 20))
        elements.append(footer_text)
        
        # Build PDF
        doc.build(elements)
        buffer.seek(0)
        return buffer


class ExplanationGenerator:
    """Generate human-readable explanations for predictions"""
    
    def __init__(self):
        pass
    
    def generate_explanation(self, scheme_id, form_data, probability):
        """Generate detailed explanation for scheme eligibility"""
        age = int(form_data.get('age', 0))
        income = float(form_data.get('income', 0))
        occupation = form_data.get('occupation', 'Unknown')
        category = form_data.get('category', 'Unknown')
        location = form_data.get('location', 'Unknown')
        education = form_data.get('education', 'Unknown')
        
        explanations = {
            'S001': f"You are eligible for PM-KISAN because you work as a {occupation.lower()} "
                   f"with an annual income of ₹{income:,.0f}, which is below the threshold of ₹2.5 lakh. "
                   f"This scheme provides direct financial support to farmers.",
            
            'S002': f"As a {occupation.lower()} aged {age} years with family income of ₹{income:,.0f} "
                   f"(below ₹3 lakh threshold), you qualify for the National Scholarship program. "
                   f"Your {education.lower()} education level makes you eligible for this support.",
            
            'S003': f"Being from the {category} category and working as a {occupation.lower()}, "
                   f"you are eligible for the Women Entrepreneurship Program. This scheme provides "
                   f"financial assistance and training to women entrepreneurs.",
            
            'S004': f"At {age} years of age and with an annual income of ₹{income:,.0f} "
                   f"(below ₹6 lakh threshold), you qualify for the Senior Citizen Pension Yojana. "
                   f"This provides monthly pension and healthcare benefits.",
            
            'S005': f"As a {age}-year-old resident of {location}, you are eligible for the Telangana "
                   f"State Skill Mission. This program targets youth aged 18-35 for skill development "
                   f"and job placement assistance.",
            
            'S006': f"Belonging to the {category} category with an annual income of ₹{income:,.0f} "
                   f"(below ₹4 lakh), you qualify for the SC/ST Welfare Scheme. This provides "
                   f"comprehensive support including education, employment, and housing assistance.",
            
            'S007': f"As a {occupation.lower()} with income of ₹{income:,.0f} (below ₹5 lakh threshold), "
                   f"you are eligible for MSME Support Scheme. This program provides working capital loans, "
                   f"technology support, and export assistance to small businesses."
        }
        
        return explanations.get(scheme_id, 
                               f"Based on your profile (Age: {age}, Income: ₹{income:,.0f}, "
                               f"Occupation: {occupation}), you meet the criteria for this scheme.")


def format_currency(amount):
    """Format currency in Indian Rupee style"""
    amount = float(amount)
    if amount >= 10000000:  # 1 Crore
        return f"₹{amount/10000000:.2f} Cr"
    elif amount >= 100000:  # 1 Lakh
        return f"₹{amount/100000:.2f} L"
    elif amount >= 1000:  # 1 Thousand
        return f"₹{amount/1000:.2f} K"
    else:
        return f"₹{amount:.2f}"


def validate_user_input(form_data):
    """Validate user input data"""
    errors = []
    
    # Age validation
    try:
        age = int(form_data.get('age', 0))
        if age < 0 or age > 120:
            errors.append("Age must be between 0 and 120")
    except:
        errors.append("Invalid age format")
    
    # Income validation
    try:
        income = float(form_data.get('income', 0))
        if income < 0:
            errors.append("Income cannot be negative")
    except:
        errors.append("Invalid income format")
    
    # Required fields
    required_fields = ['occupation', 'category', 'location']
    for field in required_fields:
        if not form_data.get(field):
            errors.append(f"{field.capitalize()} is required")
    
    return errors


if __name__ == "__main__":
    # Test PDF generation
    test_form_data = {
        'age': 25,
        'income': 200000,
        'occupation': 'Student',
        'category': 'General',
        'location': 'Delhi',
        'education': 'Undergraduate',
        'family_size': 4,
        'years_experience': 1
    }
    
    test_predictions = [
        {
            'scheme_id': 'S002',
            'scheme_name': 'National Scholarship for Students',
            'probability': 95.5,
            'eligible': True,
            'explanation': 'Based on your student status and income level.'
        }
    ]
    
    pdf_gen = PDFReportGenerator()
    pdf_buffer = pdf_gen.generate_detailed_report(test_form_data, test_predictions)
    
    # Save test PDF
    with open('test_report.pdf', 'wb') as f:
        f.write(pdf_buffer.read())
    
    print("✓ Test PDF generated successfully!")
