
import streamlit as st
from io import BytesIO
from xml.sax.saxutils import escape, quoteattr

import markdown
from bs4 import BeautifulSoup, NavigableString, Tag

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
    Preformatted,
    Table,
    TableStyle,
    HRFlowable
)

from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch

from pipeline import run_research_pipeline


# =====================================================
# MARKDOWN TO REPORTLAB CONVERTER
# =====================================================

def render_inline(element):

    if isinstance(element, NavigableString):
        return escape(str(element))

    if not isinstance(element, Tag):
        return ""

    tag = element.name.lower()

    content = "".join(
        render_inline(child)
        for child in element.children
    )

    if tag in ["strong", "b"]:
        return f"<b>{content}</b>"

    elif tag in ["em", "i"]:
        return f"<i>{content}</i>"

    elif tag == "u":
        return f"<u>{content}</u>"

    elif tag == "code":
        return f'<font name="Courier">{content}</font>'

    elif tag == "a":
        href = element.get("href", "")

        if href.startswith(("http://", "https://", "mailto:")):
            return (
                f'<link href={quoteattr(href)} color="blue">'
                f'{content}</link>'
            )

        return content

    elif tag == "br":
        return "<br/>"

    else:
        return content


def markdown_to_flowables(text, styles, doc_width):

    html = markdown.markdown(
        text or "",
        extensions=[
            "tables",
            "fenced_code",
            "sane_lists"
        ]
    )

    soup = BeautifulSoup(html, "html.parser")

    elements = []

    for element in soup.children:

        if isinstance(element, NavigableString):
            continue

        if not isinstance(element, Tag):
            continue

        tag = element.name

        # Headings
        if tag in ["h1", "h2", "h3", "h4"]:

            heading_style = styles[
                "Heading1" if tag == "h1"
                else "Heading2" if tag == "h2"
                else "Heading3"
            ]

            elements.append(
                Paragraph(
                    render_inline(element),
                    heading_style
                )
            )

            elements.append(Spacer(1, 8))

        # Paragraphs
        elif tag == "p":

            elements.append(
                Paragraph(
                    render_inline(element),
                    styles["CustomBody"]
                )
            )

            elements.append(Spacer(1, 8))

        # Bullet and numbered lists
        elif tag in ["ul", "ol"]:

            ordered = tag == "ol"

            for index, li in enumerate(
                element.find_all("li", recursive=False)
            ):

                bullet = (
                    f"{index + 1}."
                    if ordered else "•"
                )

                elements.append(
                    Paragraph(
                        f"{bullet} {render_inline(li)}",
                        styles["CustomBullet"]
                    )
                )

                elements.append(Spacer(1, 4))

        # Markdown tables
        elif tag == "table":

            rows = []

            for tr in element.find_all("tr"):

                cells = []

                for cell in tr.find_all(
                    ["th", "td"],
                    recursive=False
                ):

                    cells.append(
                        Paragraph(
                            render_inline(cell),
                            styles["TableCell"]
                        )
                    )

                if cells:
                    rows.append(cells)

            if rows:

                column_count = max(
                    len(row) for row in rows
                )

                # Keep all rows the same length
                for row in rows:
                    while len(row) < column_count:
                        row.append(
                            Paragraph("", styles["TableCell"])
                        )

                col_width = doc_width / column_count

                table = Table(
                    rows,
                    colWidths=[col_width] * column_count,
                    repeatRows=1,
                    hAlign="LEFT"
                )

                table.setStyle(
                    TableStyle([
                        ("BACKGROUND", (0, 0), (-1, 0),
                         colors.HexColor("#DBEAFE")),

                        ("TEXTCOLOR", (0, 0), (-1, 0),
                         colors.HexColor("#1E3A8A")),

                        ("FONTNAME", (0, 0), (-1, 0),
                         "Helvetica-Bold"),

                        ("GRID", (0, 0), (-1, -1),
                         0.5, colors.HexColor("#CBD5E1")),

                        ("VALIGN", (0, 0), (-1, -1), "TOP"),

                        ("LEFTPADDING", (0, 0), (-1, -1), 6),
                        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                        ("TOPPADDING", (0, 0), (-1, -1), 7),
                        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                    ])
                )

                elements.append(table)
                elements.append(Spacer(1, 12))

        # Code blocks
        elif tag == "pre":

            code = element.get_text()

            elements.append(
                Preformatted(
                    escape(code),
                    styles["Code"]
                )
            )

            elements.append(Spacer(1, 10))

        # Horizontal line
        elif tag == "hr":

            elements.append(
                HRFlowable(
                    width="100%",
                    thickness=0.7,
                    color=colors.HexColor("#CBD5E1"),
                    spaceBefore=8,
                    spaceAfter=12
                )
            )

        # Blockquotes
        elif tag == "blockquote":

            for paragraph in element.find_all(
                "p",
                recursive=False
            ):

                elements.append(
                    Paragraph(
                        render_inline(paragraph),
                        styles["Quote"]
                    )
                )

                elements.append(Spacer(1, 6))

    return elements


# =====================================================
# PDF GENERATOR
# =====================================================

def create_pdf(topic, report, feedback):

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=(595.27, 841.89),
        rightMargin=50,
        leftMargin=50,
        topMargin=55,
        bottomMargin=50,
        title=f"{topic} - Research Report",
        author="AI Multi-Agent Research Assistant"
    )

    styles = getSampleStyleSheet()

    # Custom styles
    styles.add(
        ParagraphStyle(
            name="CustomBody",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=9.5,
            leading=15,
            spaceAfter=6,
            textColor=colors.HexColor("#334155"),
            alignment=0
        )
    )

    styles.add(
        ParagraphStyle(
            name="CustomBullet",
            parent=styles["BodyText"],
            fontSize=9.5,
            leading=14,
            leftIndent=15,
            textColor=colors.HexColor("#334155")
        )
    )

    styles.add(
        ParagraphStyle(
            name="TableCell",
            parent=styles["BodyText"],
            fontSize=8,
            leading=11,
            textColor=colors.HexColor("#334155")
        )
    )

    styles.add(
        ParagraphStyle(
            name="Quote",
            parent=styles["BodyText"],
            leftIndent=20,
            fontSize=9,
            leading=14,
            textColor=colors.HexColor("#475569"),
            borderColor=colors.HexColor("#2563EB"),
            borderWidth=1,
            borderPadding=8
        )
    )

    styles["Title"].textColor = colors.HexColor("#1E3A8A")
    styles["Title"].fontSize = 23

    styles["Heading1"].textColor = colors.HexColor("#1D4ED8")
    styles["Heading2"].textColor = colors.HexColor("#2563EB")
    styles["Heading3"].textColor = colors.HexColor("#475569")

    # Content
    content = []

    # Main title
    content.append(
        Paragraph(
            "AI MULTI-AGENT RESEARCH REPORT",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 10))

    # Research topic
    content.append(
        Paragraph(
            f"<b>Research Topic:</b> {escape(topic)}",
            styles["CustomBody"]
        )
    )

    content.append(Spacer(1, 25))

    # Research report
    content.extend(
        markdown_to_flowables(
            report,
            styles,
            doc.width
        )
    )

    # Critic review on a separate page
    content.append(PageBreak())

    content.append(
        Paragraph(
            "CRITIC REVIEW",
            styles["Heading1"]
        )
    )

    content.append(Spacer(1, 15))

    content.extend(
        markdown_to_flowables(
            feedback,
            styles,
            doc.width
        )
    )

    # Generate PDF
    doc.build(content)

    pdf = buffer.getvalue()

    buffer.close()

    return pdf


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="AI Research Assistant",
    page_icon="🔍",
    layout="wide"
)


# =====================================================
# SESSION STATE
# =====================================================

if "result" not in st.session_state:
    st.session_state.result = None

if "topic" not in st.session_state:
    st.session_state.topic = ""


# =====================================================
# HEADER
# =====================================================

st.title("🔍 AI Multi-Agent Research Assistant")

st.caption(
    "Search • Scrape • Analyze • Write • Critique"
)

st.markdown(
"""
This platform uses AI agents to:

- Search trusted sources
- Scrape websites
- Generate research reports
- Review report quality
- Export reports as PDF
"""
)


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.header("⚙ Settings")

    st.checkbox(
        "Detailed Research",
        value=True
    )

    st.checkbox(
        "Enable Critic Review",
        value=True
    )

    st.divider()

    st.markdown(
"""
### Tech Stack

- LangChain
- Groq
- Tavily
- Streamlit
"""
    )


# =====================================================
# INPUT
# =====================================================

topic = st.text_input(
    "Research Topic",
    placeholder="Example: IPL, AI Agents, Quantum Computing..."
)


# =====================================================
# START BUTTON
# =====================================================

if st.button(
    "🚀 Start Research",
    use_container_width=True
):

    if not topic.strip():

        st.warning("Please enter a topic.")

    else:

        try:

            progress = st.progress(0)
            status = st.empty()

            status.info("🔍 Searching reliable sources...")

            progress.progress(25)

            st.session_state.topic = topic

            st.session_state.result = run_research_pipeline(
                topic
            )

            progress.progress(100)

            status.success(
                "✅ Research Completed Successfully"
            )

        except Exception as e:

            st.error(f"Error: {str(e)}")


# =====================================================
# SHOW RESULTS
# =====================================================

if st.session_state.result:

    result = st.session_state.result

    col1, col2, col3 = st.columns(3)

    col1.metric("Sources", "5")

    col2.metric(
        "Report Words",
        len(result["report"].split())
    )

    col3.metric("Status", "Complete")

    st.divider()

    # Search results
    with st.expander("📚 Search Results"):
        st.write(result["search_results"])

    # Scraped content
    with st.expander("🌐 Scraped Content"):
        st.write(result["scraped_content"])

    # Research report
    st.subheader("📝 Research Report")

    st.markdown(result["report"])

    # Critic review
    st.subheader("🎯 Critic Review")

    st.markdown(result["feedback"])

    # PDF download
    try:

        pdf_file = create_pdf(
            st.session_state.topic,
            result["report"],
            result["feedback"]
        )

        safe_filename = "".join(
            c if c.isalnum() or c in "-_" else "_"
            for c in st.session_state.topic
        )

        st.download_button(
            label="📥 Download Research Report",
            data=pdf_file,
            file_name=f"{safe_filename}_research_report.pdf",
            mime="application/pdf",
            key="download_pdf"
        )

    except Exception as e:

        st.error(f"PDF generation error: {str(e)}")
