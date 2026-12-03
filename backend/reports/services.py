"""
Report service layer.
"""

from __future__ import annotations

from typing import List, Dict, Any
import csv
import io
from datetime import datetime

from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors

from reports.repository import ReportRepository


class ReportService:
    """Service for generating PDF and CSV reports."""

    def __init__(self) -> None:
        self.repo = ReportRepository()

    def _style_table(self, data: List[List[Any]]) -> Table:
        table = Table(data, repeatRows=1)
        style = TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1f6f8b")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f2f2f2")]),
            ("ALIGN", (0, 0), (-1, -1), "LEFT"),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ])
        table.setStyle(style)
        return table

    def generate_pdf(self, title: str, data: List[Dict[str, Any]], columns: List[str]) -> bytes:
        """Generate a PDF report and return bytes."""
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4,
                                title=title,
                                leftMargin=40, rightMargin=40, topMargin=40, bottomMargin=40)
        styles = getSampleStyleSheet()
        elements = []
        elements.append(Paragraph(title, styles["Title"]))
        elements.append(Spacer(1, 12))
        elements.append(Paragraph(f"Generated: {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC", styles["Normal"]))
        elements.append(Spacer(1, 20))

        # Build table data
        header = columns
        rows = [header]
        for item in data:
            rows.append([str(item.get(col, "")) for col in columns])
        table = self._style_table(rows)
        elements.append(table)
        doc.build(elements)
        pdf_bytes = buffer.getvalue()
        buffer.close()
        return pdf_bytes

    def generate_csv(self, data: List[Dict[str, Any]], columns: List[str]) -> str:
        """Generate a CSV report and return string."""
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(columns)
        for item in data:
            writer.writerow([item.get(col, "") for col in columns])
        return output.getvalue()

    def patient_report_data(self) -> List[Dict[str, Any]]:
        return self.repo.patient_report()

    def appointment_report_data(self) -> List[Dict[str, Any]]:
        return self.repo.appointment_report()

    def doctor_report_data(self) -> List[Dict[str, Any]]:
        return self.repo.doctor_report()

    def camp_report_data(self) -> List[Dict[str, Any]]:
        return self.repo.camp_report()

    def notification_report_data(self) -> List[Dict[str, Any]]:
        return self.repo.notification_report()
