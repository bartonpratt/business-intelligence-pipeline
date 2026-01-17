import os
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors


# =========================
# OUTPUT SETUP
# =========================
OUTPUT_DIR = "outputs/reports"
os.makedirs(OUTPUT_DIR, exist_ok=True)


# =========================
# STYLES
# =========================
def get_styles():
    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="SectionTitle",
        fontSize=16,
        leading=20,
        spaceAfter=12,
        fontName="Helvetica-Bold",
        textColor=colors.HexColor("#2E86C1"),
    ))

    styles.add(ParagraphStyle(
        name="SubTitle",
        fontSize=11,
        leading=14,
        spaceAfter=6,
        fontName="Helvetica-Bold",
    ))

    styles.add(ParagraphStyle(
        name="Body",
        fontSize=10,
        leading=14,
    ))

    return styles


# =========================
# HELPERS
# =========================
def section_title(text, styles):
    return [
        Spacer(1, 20),
        Paragraph(text, styles["SectionTitle"]),
        Spacer(1, 6),
    ]


def styled_table(rows, col_widths):
    table = Table(rows, colWidths=col_widths, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#F4F6F6")),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
        ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 8),
        ("TOPPADDING", (0, 0), (-1, 0), 8),
    ]))
    return table


def dict_summary_to_table(title, summary_dict, styles):
    headers = ["Category", "Leads", "Sales", "Transactions", "Revenue"]
    rows = [headers]

    for cat in summary_dict["leads"].keys():
        rows.append([
            cat,
            int(summary_dict["leads"].get(cat, 0)),
            int(summary_dict["sales"].get(cat, 0)),
            int(summary_dict["transactions"].get(cat, 0)),
            f"{summary_dict['revenue'].get(cat, 0):,.2f}",
        ])

    return [
        Paragraph(title, styles["SubTitle"]),
        Spacer(1, 6),
        styled_table(rows, [120, 70, 70, 90, 90]),
        Spacer(1, 16),
    ]


# =========================
# MAIN PDF GENERATOR
# =========================
def generate_pdf(run_id, summary, insights, chart_paths):
    filename = f"run_{run_id}.pdf"
    path = os.path.join(OUTPUT_DIR, filename)

    doc = SimpleDocTemplate(
        path,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40,
    )

    styles = get_styles()
    elements = []

    # -------------------
    # COVER / HEADER
    # -------------------
    elements.append(Paragraph("Business Performance Report", styles["Title"]))
    elements.append(Spacer(1, 10))
    # elements.append(Paragraph(f"Run ID: {run_id}", styles["Body"]))
    # elements.append(Spacer(1, 20))

    # -------------------
    # KPI SECTION
    # -------------------
    elements.extend(section_title("Key Metrics", styles))

    kpi_rows = [
        ["Metric", "Value"],
        ["Total Revenue", f"{summary.total_revenue:,.2f}"],
        ["Total Leads", summary.total_leads],
        ["Total Sales", summary.total_sales],
        ["Transactions", summary.total_transactions],
        ["Average Revenue", f"{summary.avg_revenue:,.2f}"],
    ]

    kpi_table = Table(kpi_rows, colWidths=[220, 140])
    kpi_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2E86C1")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 10),
        ("TOPPADDING", (0, 0), (-1, 0), 10),
    ]))

    elements.append(kpi_table)

    # -------------------
    # DEPARTMENT SUMMARY
    # -------------------
    elements.extend(section_title("Department Performance", styles))
    elements.extend(
        dict_summary_to_table(
            "Department Breakdown",
            summary.department_summary,
            styles
        )
    )

    # -------------------
    # REGION SUMMARY
    # -------------------
    elements.extend(section_title("Regional Performance", styles))
    elements.extend(
        dict_summary_to_table(
            "Region Breakdown",
            summary.region_summary,
            styles
        )
    )

    # -------------------
    # CHARTS
    # -------------------
    elements.extend(section_title("Visual Analysis", styles))

    for name, img_path in chart_paths.items():
        elements.append(Paragraph(name.replace("_", " ").title(), styles["SubTitle"]))
        elements.append(Spacer(1, 6))
        elements.append(Image(img_path, width=420, height=260))
        elements.append(Spacer(1, 16))

    # -------------------
    # AI INSIGHTS
    # -------------------
    elements.extend(section_title("Executive Insights", styles))

    # Overview
    elements.append(Paragraph("<b>Summary</b>", styles["Body"]))
    elements.append(Spacer(1, 6))
    elements.append(Paragraph(insights.overview, styles["Body"]))
    elements.append(Spacer(1, 12))

    # Key Patterns
    if hasattr(insights, "key_patterns"):
        elements.append(Paragraph("<b>Key Patterns</b>", styles["Body"]))
        elements.append(Spacer(1, 6))
        for pattern in insights.key_patterns:
            elements.append(Paragraph(f"• {pattern}", styles["Body"]))
            elements.append(Spacer(1, 4))
        elements.append(Spacer(1, 10))

    # Recommendations
    elements.append(Paragraph("<b>Recommendations</b>", styles["Body"]))
    elements.append(Spacer(1, 6))
    for rec in insights.recommendations:
        elements.append(Paragraph(f"✓ {rec}", styles["Body"]))
        elements.append(Spacer(1, 4))

    # -------------------
    # BUILD
    # -------------------
    doc.build(elements)
    return path
