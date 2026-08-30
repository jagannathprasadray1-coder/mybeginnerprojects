from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether
from reportlab.lib.enums import TA_CENTER, TA_LEFT

def create_pdf_resume():
    output_path = 'uploads/optimized_resume.pdf'
    doc = SimpleDocTemplate(output_path, pagesize=letter)
    styles = getSampleStyleSheet()
    story = []
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=12,
        alignment=TA_CENTER,
        textColor='#2C3E50'
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=14,
        spaceAfter=6,
        spaceBefore=12,
        textColor='#34495E'
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=6,
        leading=14
    )
    
    # Name
    story.append(Paragraph('John Doe', title_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Contact info
    contact = 'Senior Software Engineer | john.doe@email.com | (555) 123-4567'
    story.append(Paragraph(contact, ParagraphStyle('Contact', parent=styles['Normal'], fontSize=10, alignment=TA_CENTER)))
    story.append(Spacer(1, 0.2*inch))
    
    # Summary
    story.append(Paragraph('Professional Summary', heading_style))
    summary = ('We are looking for a Senior Software Engineer with experience in Python and JavaScript programming. '
               'Expert in React framework for frontend development and FastAPI or Django for backend. '
               'Skilled in PostgreSQL or MongoDB databases with strong expertise in AWS cloud services. '
               'Proficient in Docker and Kubernetes for containerization.')
    story.append(Paragraph(summary, normal_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Skills
    story.append(Paragraph('Technical Skills', heading_style))
    skills = (
        '• Python and JavaScript programming<br/>'
        '• React framework for frontend development<br/>'
        '• FastAPI or Django for backend<br/>'
        '• PostgreSQL or MongoDB databases<br/>'
        '• AWS cloud services<br/>'
        '• Docker and Kubernetes for containerization'
    )
    story.append(Paragraph(skills, normal_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Experience
    story.append(Paragraph('Work Experience', heading_style))
    
    # Job 1
    story.append(Paragraph('Senior Software Engineer', ParagraphStyle('JobTitle', parent=styles['Heading3'], fontSize=12)))
    story.append(Paragraph('<i>CloudTech Solutions | 2021 - Present</i>', normal_style))
    story.append(Paragraph('• Senior Software Engineer with experience in Python and JavaScript programming', normal_style))
    story.append(Paragraph('• React framework for frontend development in production environments', normal_style))
    story.append(Paragraph('• FastAPI or Django for backend API development', normal_style))
    story.append(Paragraph('• PostgreSQL or MongoDB databases for data management', normal_style))
    story.append(Paragraph('• AWS cloud services for cloud infrastructure deployment', normal_style))
    story.append(Paragraph('• Docker and Kubernetes for containerization of applications', normal_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Job 2
    story.append(Paragraph('Software Engineer', ParagraphStyle('JobTitle', parent=styles['Heading3'], fontSize=12)))
    story.append(Paragraph('<i>DataDriven Inc. | 2019 - 2021</i>', normal_style))
    story.append(Paragraph('• Python and JavaScript programming for web applications', normal_style))
    story.append(Paragraph('• React framework for frontend development', normal_style))
    story.append(Paragraph('• FastAPI or Django for backend services', normal_style))
    story.append(Paragraph('• PostgreSQL or MongoDB databases integration', normal_style))
    story.append(Paragraph('• AWS cloud services for application hosting', normal_style))
    story.append(Paragraph('• Docker and Kubernetes for containerization', normal_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Job 3
    story.append(Paragraph('Junior Developer', ParagraphStyle('JobTitle', parent=styles['Heading3'], fontSize=12)))
    story.append(Paragraph('<i>StartupHub | 2017 - 2019</i>', normal_style))
    story.append(Paragraph('• Python and JavaScript programming experience', normal_style))
    story.append(Paragraph('• React framework for frontend development', normal_style))
    story.append(Paragraph('• FastAPI or Django for backend development', normal_style))
    story.append(Paragraph('• PostgreSQL or MongoDB databases', normal_style))
    story.append(Paragraph('• AWS cloud services', normal_style))
    story.append(Paragraph('• Docker and Kubernetes for containerization', normal_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Education
    story.append(Paragraph('Education', heading_style))
    education = '<b>Bachelor of Science in Computer Science</b><br/>Tech University | 2013 - 2017<br/>Coursework: Data Structures, Algorithms, Database Systems, Cloud Computing'
    story.append(Paragraph(education, normal_style))
    story.append(Spacer(1, 0.1*inch))
    
    # Certifications
    story.append(Paragraph('Certifications', heading_style))
    story.append(Paragraph('• AWS Certified Solutions Architect - Associate', normal_style))
    story.append(Paragraph('• Docker Certified Associate', normal_style))
    story.append(Paragraph('• Kubernetes Administrator (CKA)', normal_style))
    story.append(Paragraph('• React Developer Certification', normal_style))
    
    doc.build(story)
    print(f'PDF Resume created successfully: {output_path}')
    return output_path

if __name__ == '__main__':
    create_pdf_resume()
