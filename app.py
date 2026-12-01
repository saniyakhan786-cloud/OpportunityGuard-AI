
import streamlit as st
from rules import assess_opportunity

st.set_page_config(
    page_title="OpportunityGuard AI",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ OpportunityGuard AI")
st.subheader("Student Opportunity Safety Assistant")

st.caption("Helping students identify suspicious internship and job-offer warning signs.")

st.info(
    "Privacy first: Enter only public opportunity details. "
    "Never enter passwords, OTPs, bank details or personal information."
)

with st.form("opportunity_form"):
    st.markdown("### Opportunity details")

    title = st.text_input("Internship / Job title")
    organisation = st.text_input("Organisation name")
    stipend = st.text_input("Promised stipend (optional)")
    fee = st.number_input(
        "Registration or training fee requested (₹)",
        min_value=0,
        step=100
    )

    st.markdown("### Security and pressure checks")

    asks_password = st.checkbox("Password requested")
    asks_otp = st.checkbox("OTP requested")
    asks_bank = st.checkbox("Bank or card details requested")
    pressure = st.checkbox("Pressure to pay or decide immediately")

    submitted = st.form_submit_button(
        "🔍 Analyse warning signs",
        use_container_width=True
    )

if submitted:
    data = {
        "title": title,
        "organisation": organisation,
        "stipend": stipend,
        "fee": fee,
        "asks_password": asks_password,
        "asks_otp": asks_otp,
        "asks_bank": asks_bank,
        "pressure": pressure
    }

    result = assess_opportunity(data)

    st.divider()
    st.markdown("## Assessment")

    if result["level"] == "high":
        st.error("HIGH RISK — Critical warning signs found")
    elif result["level"] == "review":
        st.warning("REVIEW REQUIRED — Verify independently")
    else:
        st.success("NO LISTED WARNING SIGNS SELECTED")

    if result["warnings"]:
        st.markdown("### Detected warning signs")
        for warning in result["warnings"]:
            st.write("⚠️", warning)
    else:
        st.write("No selected warning signs were detected.")

    st.markdown("### Recommended next steps")
    for step in result["next_steps"]:
        st.write("✓", step)

    st.markdown("### Verification status")
    st.info(result["verification_status"])
    st.caption(result["disclaimer"])

st.divider()
st.caption("OpportunityGuard AI | Student Safety Project | Prototype")
