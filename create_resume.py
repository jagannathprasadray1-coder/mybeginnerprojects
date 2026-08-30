from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def create_resume():
    doc = Document()
    
    # Title
    name = doc.add_heading('John Doe', 0)
    name.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Contact info
    contact = doc.add_paragraph()
    contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
    contact.add_run('Senior Software Engineer | john.doe@email.com | (555) 123-4567')
    
    # Summary
    doc.add_heading('Professional Summary', level=1)
    doc.add_paragraph(
        'We are looking for a Senior Software Engineer with experience in Python and JavaScript programming. '
        'Expert in React framework for frontend development and FastAPI or Django for backend. '
        'Skilled in PostgreSQL or MongoDB databases with strong expertise in AWS cloud services. '
        'Proficient in Docker and Kubernetes for containerization.'
    )
    
    # Skills
    doc.add_heading('Technical Skills', level=1)
    skills = doc.add_paragraph()
    skills.add_run('• Python and JavaScript programming\n')
    skills.add_run('• React framework for frontend development\n')
    skills.add_run('• FastAPI or Django for backend\n')
    skills.add_run('• PostgreSQL or MongoDB databases\n')
    skills.add_run('• AWS cloud services\n')
    skills.add_run('• Docker and Kubernetes for containerization')
    
    # Experience
    doc.add_heading('Work Experience', level=1)
    
    # Job 1
    doc.add_heading('Senior Software Engineer', level=2)
    job1 = doc.add_paragraph()
    job1.add_run('CloudTech Solutions | ').italic = True
    job1.add_run('2021 - Present').italic = True
    
    doc.add_paragraph('• Senior Software Engineer with experience in Python and JavaScript programming', style='List Bullet')
    doc.add_paragraph('• React framework for frontend development in production environments', style='List Bullet')
    doc.add_paragraph('• FastAPI or Django for backend API development', style='List Bullet')
    doc.add_paragraph('• PostgreSQL or MongoDB databases for data management', style='List Bullet')
    doc.add_paragraph('• AWS cloud services for cloud infrastructure deployment', style='List Bullet')
    doc.add_paragraph('• Docker and Kubernetes for containerization of applications', style='List Bullet')
    
    # Job 2
    doc.add_heading('Software Engineer', level=2)
    job2 = doc.add_paragraph()
    job2.add_run('DataDriven Inc. | ').italic = True
    job2.add_run('2019 - 2021').italic = True
    
    doc.add_paragraph('• Python and JavaScript programming for web applications', style='List Bullet')
    doc.add_paragraph('• React framework for frontend development', style='List Bullet')
    doc.add_paragraph('• FastAPI or Django for backend services', style='List Bullet')
    doc.add_paragraph('• PostgreSQL or MongoDB databases integration', style='List Bullet')
    doc.add_paragraph('• AWS cloud services for application hosting', style='List Bullet')
    doc.add_paragraph('• Docker and Kubernetes for containerization', style='List Bullet')
    
    # Job 3
    doc.add_heading('Junior Developer', level=2)
    job3 = doc.add_paragraph()
    job3.add_run('StartupHub | ').italic = True
    job3.add_run('2017 - 2019').italic = True
    
    doc.add_paragraph('• Python and JavaScript programming experience', style='List Bullet')
    doc.add_paragraph('• React framework for frontend development', style='List Bullet')
    doc.add_paragraph('• FastAPI or Django for backend development', style='List Bullet')
    doc.add_paragraph('• PostgreSQL or MongoDB databases', style='List Bullet')
    doc.add_paragraph('• AWS cloud services', style='List Bullet')
    doc.add_paragraph('• Docker and Kubernetes for containerization', style='List Bullet')
    
    # Education
    doc.add_heading('Education', level=1)
    edu = doc.add_paragraph()
    edu.add_run('Bachelor of Science in Computer Science\n').bold = True
    edu.add_run('Tech University | 2013 - 2017\n')
    edu.add_run('Coursework: Data Structures, Algorithms, Database Systems, Cloud Computing')
    
    # Certifications
    doc.add_heading('Certifications', level=1)
    doc.add_paragraph('• AWS Certified Solutions Architect - Associate', style='List Bullet')
    doc.add_paragraph('• Docker Certified Associate', style='List Bullet')
    doc.add_paragraph('• Kubernetes Administrator (CKA)', style='List Bullet')
    doc.add_paragraph('• React Developer Certification', style='List Bullet')
    
    # Save
    output_path = 'uploads/optimized_resume.docx'
    doc.save(output_path)
    print(f'Resume created successfully: {output_path}')
    return output_path

if __name__ == '__main__':
    create_resume()
