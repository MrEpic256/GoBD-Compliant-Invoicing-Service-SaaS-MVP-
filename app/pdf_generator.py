from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.enums import TA_LEFT, TA_RIGHT, TA_CENTER
from datetime import datetime
from typing import Optional
import os

# Use standard PostScript fonts (always available)
FONT_NAME = 'Helvetica'
FONT_BOLD = 'Helvetica-Bold'


def format_currency(amount: float) -> str:
    """Format amount as EUR currency"""
    return f"{amount:,.2f} €"


def format_date(date: datetime) -> str:
    """Format date as DD.MM.YYYY (German format)"""
    return date.strftime("%d.%m.%Y")


def generate_invoice_pdf(invoice_data: dict, output_path: str) -> str:
    """
    Generate GoBD-compliant invoice PDF
    
    Args:
        invoice_data: Dictionary containing all invoice information
        output_path: Path where PDF will be saved
    
    Returns:
        Path to generated PDF file
    """
    # Create directory if it doesn't exist
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        print(f"Output directory: {output_dir}")
    
    # Create PDF document
    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2*cm,
        bottomMargin=2*cm
    )
    
    # Container for PDF elements
    elements = []
    
    # Styles with Unicode support
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontName=FONT_BOLD,
        fontSize=24,
        textColor=colors.HexColor('#1a1a1a'),
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontName=FONT_BOLD,
        fontSize=12,
        textColor=colors.HexColor('#333333'),
        spaceAfter=6,
        spaceBefore=12
    )
    
    normal_style = ParagraphStyle(
        'CustomNormal',
        parent=styles['Normal'],
        fontName=FONT_NAME,
        fontSize=10,
        textColor=colors.HexColor('#1a1a1a')
    )
    
    # Title
    elements.append(Paragraph("RECHNUNG", title_style))
    elements.append(Spacer(1, 0.5*cm))
    
    # Seller and Client Information (Two columns)
    seller = invoice_data['user']
    client = invoice_data['client']
    
    # Handle None values
    seller_name = seller.get('name') or 'N/A'
    seller_address = seller.get('address') or 'N/A'
    seller_steuernummer = seller.get('steuernummer') or 'N/A'
    seller_ust = seller.get('ust_id_nr') or 'N/A'
    
    client_name = client.get('company_name') or 'N/A'
    client_address = client.get('address') or 'N/A'
    
    info_data = [
        [
            Paragraph("Rechnungssteller:", heading_style),
            Paragraph("Rechnungsempfänger:", heading_style)
        ],
        [
            Paragraph(f"{seller_name}<br/>{seller_address}", normal_style),
            Paragraph(f"{client_name}<br/>{client_address}", normal_style)
        ],
        [
            Paragraph(f"Steuernummer: {seller_steuernummer}<br/>"
                     f"USt-IdNr: {seller_ust}", normal_style),
            Paragraph("", normal_style)
        ]
    ]
    
    info_table = Table(info_data, colWidths=[8.5*cm, 8.5*cm])
    info_table.setStyle(TableStyle([
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
    ]))
    elements.append(info_table)
    elements.append(Spacer(1, 1*cm))
    
    # Invoice Details
    invoice = invoice_data['invoice']
    details_data = [
        ["Rechnungsnummer:", invoice['invoice_number']],
        ["Rechnungsdatum:", format_date(invoice['invoice_date'])],
        ["Leistungsdatum:", format_date(invoice['service_date'])],
    ]
    
    if invoice.get('service_date_end'):
        details_data[-1] = [
            "Leistungszeitraum:",
            f"{format_date(invoice['service_date'])} - {format_date(invoice['service_date_end'])}"
        ]
    
    details_table = Table(details_data, colWidths=[5*cm, 12*cm])
    details_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (0, -1), FONT_BOLD),
        ('FONTNAME', (1, 0), (1, -1), FONT_NAME),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('LEFTPADDING', (0, 0), (-1, -1), 0),
        ('RIGHTPADDING', (0, 0), (-1, -1), 0),
    ]))
    elements.append(details_table)
    elements.append(Spacer(1, 1*cm))
    
    # Invoice Items Table
    elements.append(Paragraph("Leistungen:", heading_style))
    elements.append(Spacer(1, 0.3*cm))
    
    items_data = [
        ["Pos.", "Beschreibung", "Menge", "Einzelpreis", "Gesamtpreis"]
    ]
    
    for item in invoice_data['items']:
        items_data.append([
            str(item['position']),
            item['description'],
            f"{item['quantity']:.2f}",
            format_currency(item['unit_price']),
            format_currency(item['total_price'])
        ])
    
    items_table = Table(
        items_data,
        colWidths=[1.5*cm, 8*cm, 2*cm, 3*cm, 3*cm]
    )
    items_table.setStyle(TableStyle([
        # Header
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#f0f0f0')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.HexColor('#1a1a1a')),
        ('FONTNAME', (0, 0), (-1, 0), FONT_BOLD),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        
        # Body
        ('FONTNAME', (0, 1), (-1, -1), FONT_NAME),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('ALIGN', (0, 0), (0, -1), 'CENTER'),
        ('ALIGN', (2, 0), (2, -1), 'CENTER'),
        ('ALIGN', (3, 0), (-1, -1), 'RIGHT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        
        # Grid
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#fafafa')]),
    ]))
    elements.append(items_table)
    elements.append(Spacer(1, 0.5*cm))
    
    # Totals
    totals_data = [
        ["Nettobetrag:", format_currency(invoice['net_amount'])],
        [f"MwSt ({invoice['tax_rate']:.0f}%):", format_currency(invoice['tax_amount'])],
        ["", ""],
        ["Gesamtbetrag:", format_currency(invoice['gross_amount'])]
    ]
    
    totals_table = Table(totals_data, colWidths=[14*cm, 3*cm])
    totals_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (-1, 2), FONT_NAME),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('ALIGN', (0, 0), (-1, -1), 'RIGHT'),
        ('LINEABOVE', (0, 3), (-1, 3), 1.5, colors.black),
        ('FONTNAME', (0, 3), (-1, 3), FONT_BOLD),
        ('FONTSIZE', (0, 3), (-1, 3), 12),
    ]))
    elements.append(totals_table)
    elements.append(Spacer(1, 1*cm))
    
    # Payment Information
    elements.append(Paragraph("Zahlungsinformationen:", heading_style))
    
    seller_bank_name = seller.get('bank_name') or 'N/A'
    seller_iban = seller.get('iban') or seller.get('bank_account') or 'N/A'
    seller_bic = seller.get('bic') or 'N/A'
    
    payment_info = f"""
    Kontoinhaber: {seller_name}<br/>
    Bank: {seller_bank_name}<br/>
    IBAN: {seller_iban}<br/>
    BIC: {seller_bic}<br/>
    <br/>
    Verwendungszweck: {invoice['invoice_number']}
    """
    elements.append(Paragraph(payment_info, normal_style))
    elements.append(Spacer(1, 1*cm))
    
    # Footer with GoBD note
    footer_style = ParagraphStyle(
        'Footer',
        parent=styles['Normal'],
        fontSize=8,
        textColor=colors.grey,
        alignment=TA_CENTER
    )
    elements.append(Spacer(1, 2*cm))
    elements.append(Paragraph(
        f"Dieses Dokument wurde elektronisch erstellt und ist ohne Unterschrift gültig.<br/>"
        f"Erstellt am: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}",
        footer_style
    ))
    
    # Build PDF
    try:
        doc.build(elements)
        print(f"PDF generated successfully: {output_path}")
        return output_path
    except Exception as e:
        print(f"Error building PDF: {str(e)}")
        raise
