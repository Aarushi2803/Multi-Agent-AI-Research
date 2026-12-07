import streamlit as st
from io import BytesIO
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak,
    Preformatted
)

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    PageBreak
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors

from pipeline import run_research_pipeline


# =====================================================
# PDF GENERATOR
# =====================================================

def create_pdf(topic, report, feedback):

    buffer = BytesIO()

    doc = SimpleDocTemplate(buffer)

    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    title_style.textColor = colors.darkblue

    heading_style = styles["Heading2"]
    heading_style.textColor = colors.HexColor("#2563EB")

    content = []

    content.append(
        Paragraph(
            "AI MULTI-AGENT RESEARCH REPORT",
            title_style
        )
    )

    content.append(Spacer(1, 20))

    content.append(
        Preformatted(
            report,
            styles["Code"]
        )
    )

    content.append(Spacer(1, 15))

    content.append(
        Paragraph(
            "Research Report",
            heading_style
        )
    )

    content.append(
        Paragraph(
            report,
            styles["BodyText"]
        )
    )

    content.append(PageBreak())

    content.append(
        Paragraph(
            "Critic Review",
            heading_style
        )
    )

    content.append(
            Preformatted(
                feedback,
                styles["Code"]
            )
    )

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

st.title(
    "🔍 AI Multi-Agent Research Assistant"
)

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

        st.warning(
            "Please enter a topic."
        )

    else:

        try:

            progress = st.progress(0)

            status = st.empty()

            status.info(
                "🔍 Searching reliable sources..."
            )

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

            st.error(
                f"Error: {str(e)}"
            )

# =====================================================
# SHOW RESULTS
# =====================================================

if st.session_state.result:

    result = st.session_state.result

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Sources",
        "5"
    )

    col2.metric(
        "Report Words",
        len(
            result["report"].split()
        )
    )

    col3.metric(
        "Status",
        "Complete"
    )

    st.divider()

    # Search Results

    with st.expander(
        "📚 Search Results"
    ):
        st.write(
            result["search_results"]
        )

    # Scraped Content

    with st.expander(
        "🌐 Scraped Content"
    ):
        st.write(
            result["scraped_content"]
        )

    # Report

    st.subheader(
        "📝 Research Report"
    )

    st.markdown(
        result["report"]
    )

    # Critic Review

    st.subheader(
        "🎯 Critic Review"
    )

    st.markdown(
        result["feedback"]
    )

    # PDF

    pdf_file = create_pdf(
        st.session_state.topic,
        result["report"],
        result["feedback"]
    )

    st.download_button(
        label="📥 Download Research Report",
        data=pdf_file,
        file_name=f"{st.session_state.topic}_research_report.pdf",
        mime="application/pdf",
        key="download_pdf"
    ) 