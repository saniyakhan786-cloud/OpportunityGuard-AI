# 🛡️ OpportunityGuard AI

### Student Opportunity Safety Assistant

OpportunityGuard AI is a student-focused safety assistant designed to identify suspicious warning signs in internship and job opportunities.

It helps students recognise potentially unsafe requests, such as OTP sharing, password requests, bank details, unexpected fees, and pressure to make immediate decisions.

## 🎯 Problem Statement

Students often receive internship and job offers without knowing how to recognise suspicious requests. OpportunityGuard AI aims to make students more aware of these warning signs.

## 💡 Key Features

- Detects password and OTP requests.
- Flags requests for bank or card details.
- Identifies unexpected registration or training fees.
- Flags pressure to pay or decide immediately.
- Provides recommended safety steps.
- Uses a privacy-first approach.

## 🛠️ Technology Stack

- Python
- Streamlit
- Rule-based assessment logic

## 🚀 Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 🧪 Run Tests

```bash
python -m unittest -v
```

## 🔐 Safety and Privacy

- Never enter passwords, OTPs, or banking credentials.
- The application does not independently verify organisations or offers.
- Results are warning indicators, not proof of fraud or authenticity.
- Users should independently verify opportunities through official channels.

## 📌 Project Status

Prototype v0.1 — Core warning detection and local tests implemented.

## 🔮 Future Scope

- Explore Amazon Bedrock Managed Agents integration, subject to account access and permissions.
- Improve opportunity risk assessment.
- Add more warning-sign categories.
- Develop a student-friendly verification guidance workflow.

---

**Built as a student safety project.**
