import streamlit as st
from datetime import datetime

from ai.search_engine import TroubleshootingEngine
from ai.reasoning import generate_response
from ai.hardware_parser import detect_hardware_patterns


# =====================================================
# PAGE CONFIG
# =====================================================
st.set_page_config(
    page_title="AI Debug Assistant",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# CUSTOM CSS
# =====================================================
st.markdown(
    """
<style>

html, body, [class*="css"] {
    font-family: "Segoe UI", sans-serif;
}

.stApp {
    background-color: #0E1117;
}

.main-title {
    font-size: 42px;
    font-weight: 700;
    color: white;
    margin-bottom: 5px;
}

.sub-title {
    color: #9CA3AF;
    font-size: 16px;
    margin-bottom: 35px;
}

.section-title {
    font-size: 24px;
    font-weight: 600;
    color: white;
    margin-top: 20px;
    margin-bottom: 20px;
}

.metric-card {
    background-color: #161B22;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #30363D;
}

.case-card {
    background-color: #161B22;
    border: 1px solid #30363D;
    border-radius: 14px;
    padding: 25px;
    margin-bottom: 20px;
}

.case-title {
    font-size: 20px;
    font-weight: 600;
    color: white;
    margin-bottom: 10px;
}

.label {
    color: #9CA3AF;
    font-size: 13px;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.value {
    color: white;
    font-size: 15px;
    margin-bottom: 20px;
}

.pattern-high {
    background-color: rgba(220,38,38,0.12);
    border: 1px solid rgba(220,38,38,0.4);
    border-radius: 10px;
    padding: 15px;
    margin-bottom: 10px;
}

.pattern-medium {
    background-color: rgba(245,158,11,0.12);
    border: 1px solid rgba(245,158,11,0.4);
    border-radius: 10px;
    padding: 15px;
    margin-bottom: 10px;
}

.pattern-low {
    background-color: rgba(59,130,246,0.12);
    border: 1px solid rgba(59,130,246,0.4);
    border-radius: 10px;
    padding: 15px;
    margin-bottom: 10px;
}

textarea {
    font-size: 15px !important;
}

.stButton > button {
    width: 100%;
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    height: 48px;
    border: none;
    font-size: 16px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #1D4ED8;
    color: white;
}

</style>
""",
    unsafe_allow_html=True
)


# =====================================================
# LOAD ENGINE
# =====================================================
@st.cache_resource

def load_engine():

    engine = TroubleshootingEngine()

    return engine


engine = load_engine()


# =====================================================
# SIDEBAR
# =====================================================
with st.sidebar:

    st.markdown(
        """
<div class='main-title' style='font-size:28px;'>
AI Debug Assistant
</div>
""",
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown(
        """
### Platform Capabilities

- Semantic Failure Analysis
- Hardware Pattern Detection
- PCIe / GPU / Memory Correlation
- AI Troubleshooting Recommendations
- Failure Similarity Matching
"""
    )

    st.markdown("---")

    st.markdown(
        f"""
<div style='color:#9CA3AF;font-size:13px;'>
System Status<br>
Loaded Successfully
</div>
""",
        unsafe_allow_html=True
    )


# =====================================================
# HEADER
# =====================================================
st.markdown(
    """
<div class='main-title'>
AI Debug Assistant
</div>
<div class='sub-title'>
Enterprise semantic troubleshooting platform for analysis
</div>
""",
    unsafe_allow_html=True
)


# =====================================================
# INPUT AREA
# =====================================================
st.markdown(
    """
<div class='section-title'>
Failure Log Analysis
</div>
""",
    unsafe_allow_html=True
)

user_log = st.text_area(
    "Failure Log",
    height=240,
    placeholder="Paste system logs, TT2 failures, PCIe issues, GPU drops, thermal alerts, or hardware failures...",
    label_visibility="collapsed"
)


# =====================================================
# ANALYZE BUTTON
# =====================================================
if st.button("Analyze Failure"):

    if not user_log.strip():

        st.warning("Please provide a failure log")

    else:

        # ==============================================
        # SEARCH ENGINE
        # ==============================================
        with st.spinner("Running AI analysis..."):
            
            results = engine.search(
                user_log,
                top_k=1
            )

            patterns = detect_hardware_patterns(
                user_log
            )

            response = generate_response(
                user_log,
                results
            )


        # ==============================================
        # TOP METRICS
        # ==============================================
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(
                f"""
<div class='metric-card'>
<div class='label'>Detected Patterns</div>
<div style='font-size:28px;color:white;font-weight:700;'>
{len(patterns)}
</div>
</div>
""",
                unsafe_allow_html=True
            )

        with col2:
            st.markdown(
                f"""
<div class='metric-card'>
<div class='label'>Retrieved Cases</div>
<div style='font-size:28px;color:white;font-weight:700;'>
{len(results)}
</div>
</div>
""",
                unsafe_allow_html=True
            )

        with col3:
            st.markdown(
                f"""
<div class='metric-card'>
<div class='label'>Analysis Timestamp</div>
<div style='font-size:18px;color:white;font-weight:600;'>
{datetime.now().strftime('%H:%M:%S')}
</div>
</div>
""",
                unsafe_allow_html=True
            )


        # ==============================================
        # HARDWARE PATTERNS
        # ==============================================
        st.markdown(
            """
<div class='section-title'>
Detected Hardware Patterns
</div>
""",
            unsafe_allow_html=True
        )

        if patterns:

            for pattern in patterns:

                severity = pattern["severity"]

                if severity == "HIGH":
                    css_class = "pattern-high"
                elif severity == "MEDIUM":
                    css_class = "pattern-medium"
                else:
                    css_class = "pattern-low"

                st.markdown(
                    f"""
<div class='{css_class}'>
<div style='font-size:17px;font-weight:600;color:white;'>
{pattern['type']}
</div>
<div style='color:#D1D5DB;margin-top:5px;'>
{pattern['description']}
</div>
</div>
""",
                    unsafe_allow_html=True
                )

        else:

            st.info(
                "No hardware patterns detected"
            )


        # ==============================================
        # AI ANALYSIS
        # ==============================================
        st.markdown(
            """
<div class='section-title'>
Most Relevant TSG Cases
</div>
""",
            unsafe_allow_html=True
        )

        for i, result in enumerate(results):

            issue = result["data"]

            score = result["score"]

            confidence = max(
                0,
                min(
                    100,
                    100 - score
                )
            )

            st.markdown(
                f"""
<div class='case-card'>

<div class='case-title'>
CASE {i+1} — {issue.get('test_name')}
</div>

<div class='label'>Confidence</div>
<div class='value'>{confidence:.2f}%</div>

<div class='label'>Symptom</div>
<div class='value'>
{issue.get('symptom_description')}
</div>

<div class='label'>Failure Analysis</div>
<div class='value'>
{issue.get('fail_analysis')}
</div>

<div class='label'>Recommended Actions</div>
<div class='value'>
{issue.get('troubleshooting_actions')}
</div>

</div>
""",
                unsafe_allow_html=True
            )


# =====================================================
# FOOTER
# =====================================================
st.markdown("---")

st.caption(
    "AI Debug Assistant — Enterprise Semantic Troubleshooting Platform"
)
