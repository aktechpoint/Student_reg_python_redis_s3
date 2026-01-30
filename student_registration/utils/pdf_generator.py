from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Image as RLImage
from reportlab.lib.units import inch
from io import BytesIO
from datetime import datetime
import PyPDF2
import os


class PDFGenerator:
    """Generate registration certificate PDF with password protection"""
    
    INSTITUTE_NAME = "Abhisekit"
    INSTITUTE_ADDRESS = "Professional Institute of Excellence"
    
    def __init__(self):
        self.styles = getSampleStyleSheet()
        self._create_custom_styles()
    
    def _create_custom_styles(self):
        """Create custom paragraph styles"""
        self.title_style = ParagraphStyle(
            'CustomTitle',
            parent=self.styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#1e40af'),
            spaceAfter=30,
            alignment=1,  # Center
            fontName='Helvetica-Bold'
        )
        
        self.heading_style = ParagraphStyle(
            'CustomHeading',
            parent=self.styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#1e3a8a'),
            spaceAfter=12,
            fontName='Helvetica-Bold'
        )
        
        self.normal_style = ParagraphStyle(
            'CustomNormal',
            parent=self.styles['Normal'],
            fontSize=11,
            spaceAfter=8,
            textColor=colors.HexColor('#374151')
        )
        
        self.label_style = ParagraphStyle(
            'Label',
            parent=self.styles['Normal'],
            fontSize=10,
            textColor=colors.HexColor('#6b7280'),
            fontName='Helvetica-Bold'
        )
    
    def generate_certificate(self, student, education, address):
        """Generate registration certificate PDF"""
        pdf_buffer = BytesIO()
        
        # Create PDF document
        doc = SimpleDocTemplate(
            pdf_buffer,
            pagesize=letter,
            rightMargin=0.75*inch,
            leftMargin=0.75*inch,
            topMargin=0.75*inch,
            bottomMargin=0.75*inch,
            title='Registration Certificate'
        )
        
        # Build content
        elements = []
        
        # Header
        elements.append(Spacer(1, 0.3*inch))
        
        # Institute Name
        title = Paragraph(self.INSTITUTE_NAME, self.title_style)
        elements.append(title)
        
        subtitle = Paragraph("Student Registration Certificate", self.heading_style)
        elements.append(subtitle)
        
        elements.append(Spacer(1, 0.2*inch))
        
        # Certificate message
        cert_message = f"""
        <font color="#1e40af"><b>This is to certify that</b></font><br/><br/>
        <b><font size="14">{student.first_name.upper()} {student.last_name.upper()}</font></b><br/><br/>
        <font color="#374151">has successfully completed the registration process with</font><br/>
        <b>{self.INSTITUTE_NAME}</b><br/><br/>
        <font color="#374151">Registration ID: <b>{student.registration_id}</b></font><br/>
        <font color="#374151">Registration Date: <b>{student.submitted_at.strftime('%d %B, %Y')}</b></font>
        """
        elements.append(Paragraph(cert_message, self.normal_style))
        
        elements.append(Spacer(1, 0.3*inch))
        
        # Student Details Section
        elements.append(Paragraph("Registered Information", self.heading_style))
        
        student_data = [
            ['Field', 'Details'],
            ['Name', f"{student.first_name} {student.last_name}"],
            ['Email', student.email],
            ['Phone', student.phone],
            ['Date of Birth', student.date_of_birth.strftime('%d-%m-%Y')],
            ['Gender', student.get_gender_display()],
            ['Nationality', student.nationality],
            ['Aadhar Number', f"***{student.aadhar_number[-4:]}"],
            ['PAN Number', f"***{student.pan_number[-4:]}"],
        ]
        
        student_table = Table(student_data, colWidths=[2*inch, 3*inch])
        student_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e40af')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 11),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f3f4f6')),
            ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#e5e7eb')),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9fafb')]),
            ('FONTSIZE', (0, 1), (-1, -1), 10),
            ('TOPPADDING', (0, 1), (-1, -1), 8),
            ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
        ]))
        
        elements.append(student_table)
        elements.append(Spacer(1, 0.2*inch))
        
        # Education Details
        if education and (education.class_10_board or education.graduation_university):
            elements.append(Paragraph("Educational Qualifications", self.heading_style))
            
            edu_data = [['Level', 'Board/University', 'Year', 'Percentage/CGPA']]
            
            if education.class_10_board:
                edu_data.append(['10th', education.class_10_board, str(education.class_10_year or '-'), f"{education.class_10_percentage or '-'}%"])
            
            if education.class_12_board:
                edu_data.append(['12th', education.class_12_board, str(education.class_12_year or '-'), f"{education.class_12_percentage or '-'}%"])
            
            if education.graduation_university:
                edu_data.append(['Graduation', education.graduation_university, str(education.graduation_year or '-'), f"{education.graduation_cgpa or '-'}"])
            
            if education.post_graduation_university:
                edu_data.append(['Post-Graduation', education.post_graduation_university, str(education.post_graduation_year or '-'), f"{education.post_graduation_cgpa or '-'}"])
            
            if len(edu_data) > 1:
                edu_table = Table(edu_data, colWidths=[1.2*inch, 2*inch, 1*inch, 1.3*inch])
                edu_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e40af')),
                    ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                    ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                    ('FONTSIZE', (0, 0), (-1, 0), 10),
                    ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                    ('BACKGROUND', (0, 1), (-1, -1), colors.HexColor('#f3f4f6')),
                    ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#e5e7eb')),
                    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f9fafb')]),
                    ('FONTSIZE', (0, 1), (-1, -1), 9),
                ]))
                elements.append(edu_table)
                elements.append(Spacer(1, 0.2*inch))
        
        # Footer
        elements.append(Spacer(1, 0.3*inch))
        footer_text = f"""
        <font size="9" color="#6b7280">
        <b>Certificate Generated:</b> {datetime.now().strftime('%d %B, %Y at %I:%M %p')}<br/>
        <b>Certificate ID:</b> {student.registration_id}<br/><br/>
        This is an electronically generated certificate and is valid without signature.<br/>
        For verification, please contact {self.INSTITUTE_NAME} using your registration ID.
        </font>
        """
        elements.append(Paragraph(footer_text, self.label_style))
        
        # Build PDF
        doc.build(elements)
        pdf_buffer.seek(0)
        return pdf_buffer
    
    @staticmethod
    def add_password_protection(pdf_buffer, password):
        """Add password protection to PDF"""
        try:
            pdf_reader = PyPDF2.PdfReader(pdf_buffer)
            pdf_writer = PyPDF2.PdfWriter()
            
            # Add all pages
            for page in pdf_reader.pages:
                pdf_writer.add_page(page)
            
            # Encrypt with password
            pdf_writer.encrypt(password, user_password=password)
            
            # Write to new buffer
            output_buffer = BytesIO()
            pdf_writer.write(output_buffer)
            output_buffer.seek(0)
            
            return output_buffer
        except Exception as e:
            # If encryption fails, return original
            pdf_buffer.seek(0)
            return pdf_buffer


class CertificateService:
    """Service to generate and send certificates"""
    
    @staticmethod
    def generate_password(student):
        """Generate password: first 4 letters of name + DOB in DDMMYYYY format"""
        first_name = student.first_name[:4].upper()
        dob = student.date_of_birth.strftime('%d%m%Y')
        password = first_name + dob
        return password
    
    @staticmethod
    def generate_certificate_pdf(student, education, address):
        """Generate certificate PDF with password protection"""
        pdf_generator = PDFGenerator()
        
        # Generate PDF
        pdf_buffer = pdf_generator.generate_certificate(student, education, address)
        
        # Generate password
        password = CertificateService.generate_password(student)
        
        # Add password protection
        protected_pdf = pdf_generator.add_password_protection(pdf_buffer, password)
        
        return protected_pdf, password
