# OpportunityGuard AI — Prototype v0.1

A student-focused opportunity safety assistant. This first version is a deterministic,
rule-based prototype. It flags selected warning signs; it does not verify whether an
internship or organisation is genuine.

## Run on Windows

Open this folder in VS Code, then run these commands in its terminal:

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

## Run tests

```bash
python -m unittest
```

## Safety boundaries

- Never ask for passwords, OTPs, bank/card details, or payment credentials.
- Never claim an offer is verified based only on user-entered details.
- Flag fee requests and pressure for independent review.
- Do not submit applications or contact organisations automatically.

## Next stage

Integrate Amazon Bedrock Managed Agents only after checking college-account permissions,
supported region/model availability, and costs.
