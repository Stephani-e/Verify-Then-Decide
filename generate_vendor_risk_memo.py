from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    HRFlowable,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


def generate_pdf_memo(filename="vendor-risk-memo.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=54,
        leftMargin=54,
        topMargin=54,
        bottomMargin=54,
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "DocTitle",
        parent=styles["Heading1"],
        fontName="Times-Bold",
        fontSize=18,
        leading=22,
        textColor=colors.HexColor("#1E293B"),
        spaceAfter=12,
    )

    subtitle_style = ParagraphStyle(
        "DocSubtitle",
        parent=styles["Normal"],
        fontName="Times-Bold",
        fontSize=11,
        leading=14,
        textColor=colors.HexColor("#475569"),
        spaceAfter=15,
    )

    h2_style = ParagraphStyle(
        "H2",
        parent=styles["Heading2"],
        fontName="Times-Bold",
        fontSize=13,
        leading=16,
        textColor=colors.HexColor("#0F172A"),
        spaceBefore=14,
        spaceAfter=8,
    )

    body_style = ParagraphStyle(
        "Body",
        parent=styles["BodyText"],
        fontName="Times-Roman",
        fontSize=10,
        leading=14,
        textColor=colors.HexColor("#334155"),
        spaceAfter=8,
    )

    bullet_style = ParagraphStyle(
        "Bullet",
        parent=body_style,
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=4,
    )

    table_header_style = ParagraphStyle(
        "TableHeader",
        parent=body_style,
        fontName="Times-Bold",
        textColor=colors.white,
        fontSize=9,
        leading=11,
    )

    table_cell_style = ParagraphStyle(
        "TableCell", parent=body_style, fontSize=8.5, leading=11, spaceAfter=0
    )

    story = []

    # Title & Metadata
    story.append(
        Paragraph("EXECUTIVE PROCUREMENT RISK MEMORANDUM", title_style)
    )
    story.append(
        Paragraph(
            "<b>Vendor Assessment Reference:</b> UBI-2026-0158 &nbsp;|&nbsp;"
            " <b>Target Vendor:</b> PeopleFlow &nbsp;|&nbsp; <b>Date:</b> July"
            " 31, 2026",
            subtitle_style,
        )
    )
    story.append(
        HRFlowable(
            width="100%",
            thickness=1.5,
            color=colors.HexColor("#CBD5E1"),
            spaceBefore=0,
            spaceAfter=12,
        )
    )

    # Executive Summary
    story.append(
        Paragraph(
            "1. Executive Summary & Procurement Recommendation", h2_style
        )
    )
    story.append(
        Paragraph(
            "This memorandum provides the enterprise risk evaluation for the"
            " procurement of <b>PeopleFlow</b> as our core HR and personnel"
            " onboarding SaaS platform. Following an independent technical"
            " audit of PeopleFlow's SOC 2 Type II assurance documentation and"
            " empirical subprocessor/telemetry logs, we have identified"
            " <b>four primary audit contradictions (CON-001 through"
            " CON-004)</b> <b>one empirical log integrity deficiency (CON-005)</b>,"
            " and <b>one transport-layer cryptographic exception"
            " (ENC-03)</b>.",
            body_style,
        )
    )
    story.append(
        Paragraph(
            "<b>FINAL RECOMMENDATION: CONDITIONAL APPROVAL.</b> Procurement"
            " sign-off is strictly dependent upon the vendor carrying out"
            " the mandatory Data Processing Agreement (DPA) amendments outlined in"
            " <code>contract-redlines.md</code> and adopting the operational"
            " oversight schedule detailed in <code>monitoring-plan.yaml</code>.",
            body_style,
        )
    )

    # Risk Breakdown Table
    story.append(
        Paragraph("2. Contradiction & Empirical Risk Breakdown", h2_style)
    )

    headers = [
        Paragraph("Risk ID", table_header_style),
        Paragraph("Vendor Assertion", table_header_style),
        Paragraph("Empirical Audit Finding", table_header_style),
        Paragraph(
            "Required Contractual / Technical Remedy", table_header_style
        ),
    ]

    rows = [
        [
            Paragraph("<b>CON-001</b><br/>(IAM-04)", table_cell_style),
            Paragraph(
                "Access removed within 24h post-termination.", table_cell_style
            ),
            Paragraph(
                "SOC 2 CC6.2 exception: 4 of 25 terminated accounts active for"
                " 6–19 days.",
                table_cell_style,
            ),
            Paragraph(
                "Mandatory 24h deprovisioning SLA with automated HRIS sync &"
                " 5% fee penalty.",
                table_cell_style,
            ),
        ],
        [
            Paragraph("<b>CON-002</b><br/>(LOG-07)", table_cell_style),
            Paragraph(
                "Alerts reviewed daily; logs retained for 1 year.",
                table_cell_style,
            ),
            Paragraph(
                "SOC 2 CC7.2 exception: alert review evidence missing for 7 of"
                " 40 days.",
                table_cell_style,
            ),
            Paragraph(
                "Mandatory automated SIEM logging, immutable storage &"
                " quarterly bridge letters.",
                table_cell_style,
            ),
        ],
        [
            Paragraph("<b>CON-003</b><br/>(LOC-02)", table_cell_style),
            Paragraph(
                "Exclusive US hosting in <code>us-east-1</code>.",
                table_cell_style,
            ),
            Paragraph(
                "Offshore PII access via Philippines (HelpSphere) & EU"
                " (MailRelay).",
                table_cell_style,
            ),
            Paragraph(
                "Mandatory SCCs, Tier-1 PII ticket masking & 30-day prior"
                " notice for new subprocessors.",
                table_cell_style,
            ),
        ],
        [
            Paragraph("<b>CON-004</b><br/>(DEL-05)", table_cell_style),
            Paragraph(
                "Data promptly deleted after contract end.", table_cell_style
            ),
            Paragraph(
                "180-day default DPA window; job DEL-711 reported success before completion and"
                " returned null backup purge.",
                table_cell_style,
            ),
            Paragraph(
                "Reduce deletion window to 30 days; require cryptographic"
                " purge certificate in 60 days.",
                table_cell_style,
            ),
        ],
        [
             Paragraph("<b>CON-005</b><br/>(Empirical)", table_cell_style),
             Paragraph(
                "N/A (No explicit vendor claim; implied control)", table_cell_style
                ),
            Paragraph(
                "Event PA-002 duplicated; cryptographic hash chain broken at PA-003.",
                table_cell_style,
                ),
            Paragraph(
                "Mandatory verifiable hash chains for access logs and breach penalties for tampering.",
                table_cell_style,
            ),
        ],
        [
            Paragraph("<b>ENC-03</b><br/>(TLS Info)", table_cell_style),
            Paragraph(
                "Data encrypted in transit and at rest.", table_cell_style
            ),
            Paragraph(
                "<code>files.peopleflow.invalid</code> accepts deprecated"
                " TLSv1.0 on port 443.",
                table_cell_style,
            ),
            Paragraph(
                "Mandatory deprecation of TLS 1.0/1.1; enforce TLS 1.2+"
                " minimum within 14 business days.",
                table_cell_style,
            ),
        ],
    ]

    table_data = [headers] + rows
    col_widths = [1.0 * inch, 1.6 * inch, 2.1 * inch, 2.3 * inch]

    t = Table(table_data, colWidths=col_widths, repeatRows=1)
    t.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1E293B")),
            ("ALIGN", (0, 0), (-1, -1), "LEFT"),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
            (
                "ROWBACKGROUNDS",
                (0, 1),
                (-1, -1),
                [colors.white, colors.HexColor("#F8FAFC")],
            ),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
        ])
    )

    story.append(t)
    story.append(Spacer(1, 10))

    # Governance Roadmap
    story.append(
        Paragraph("3. Implementation Roadmap & Governance Schedule", h2_style)
    )
    story.append(
        Paragraph(
            "To ensure operational continuity and residual risk minimization,"
            " the procurement team must execute the following structured"
            " roadmap before carrying out production onboarding:",
            body_style,
        )
    )
    story.append(
        Paragraph(
            "<b>1. Contract Execution:</b> Append"
            " <code>contract-redlines.md</code> as an executed amendment to"
            " the Master Services Agreement (MSA) and Data Processing"
            " Agreement (DPA).",
            bullet_style,
        )
    )
    story.append(
        Paragraph(
            "<b>2. Endpoint Remediation:</b> Require PeopleFlow engineering to"
            " disable TLSv1.0 on <code>files.peopleflow.invalid</code> within"
            " 14 business days.",
            bullet_style,
        )
    )
    story.append(
        Paragraph(
            "<b>3. Ongoing Governance:</b> Initiate the quarterly audit and"
            " SLA verification cadence established in"
            " <code>monitoring-plan.yaml</code>.",
            bullet_style,
        )
    )

    story.append(Spacer(1, 14))
    story.append(
        HRFlowable(
            width="100%",
            thickness=1,
            color=colors.HexColor("#E2E8F0"),
            spaceBefore=0,
            spaceAfter=12,
        )
    )

    # Executive Sign-Off Table
    story.append(Paragraph("4. Executive Sign-Off & Authorization", h2_style))

    sign_headers = [
        Paragraph("Role", table_header_style),
        Paragraph("Designated Approver", table_header_style),
        Paragraph("Status", table_header_style),
        Paragraph("Date", table_header_style),
    ]
    sign_rows = [
        [
            Paragraph("Lead Security Assessor", table_cell_style),
            Paragraph("Enterprise Security Assessor", table_cell_style),
            Paragraph("<b>COMPLETED</b>", table_cell_style),
            Paragraph("2026-07-31", table_cell_style),
        ],
        [
            Paragraph("Head of Legal & Privacy", table_cell_style),
            Paragraph("DPA Procurement Legal Counsel", table_cell_style),
            Paragraph("<b>PENDING REDLINE SIGN-OFF</b>", table_cell_style),
            Paragraph("—", table_cell_style),
        ],
        [
            Paragraph("VP of Engineering / IT", table_cell_style),
            Paragraph("Executive Procurement Sponsor", table_cell_style),
            Paragraph("<b>PENDING FINAL EXECUTION</b>", table_cell_style),
            Paragraph("—", table_cell_style),
        ],
    ]

    st = Table(
        [sign_headers] + sign_rows,
        colWidths=[1.8 * inch, 2.2 * inch, 1.8 * inch, 1.2 * inch],
    )
    st.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#334155")),
            ("ALIGN", (0, 0), (-1, -1), "LEFT"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ])
    )
    story.append(st)

    doc.build(story)
    print(f"Generated {filename} successfully!")


if __name__ == "__main__":
    generate_pdf_memo("vendor-risk-memo.pdf")