
def assess_opportunity(data):
    warnings = []

    # Check registration or application fees
    try:
        fee = float(data.get("fee", 0) or 0)
    except (ValueError, TypeError):
        fee = 0
        warnings.append(
            "Fee amount could not be understood. Verify it independently."
        )

    if fee > 0:
        warnings.append(
            "A fee is being requested. Verify the organisation before paying."
        )

    # Security checks
    security_checks = {
        "asks_password": (
            "CRITICAL: A password request is unsafe. Never share passwords."
        ),
        "asks_otp": (
            "CRITICAL: An OTP request is unsafe. Never share OTPs."
        ),
        "asks_bank": (
            "CRITICAL: Bank/card details are requested. Do not share them."
        )
    }

    for key, message in security_checks.items():
        if data.get(key):
            warnings.append(message)

    # Pressure check
    if data.get("pressure"):
        warnings.append(
            "Urgent pressure to pay or decide may be a warning sign."
        )

    # Risk classification
    high_risk = any(
        data.get(key)
        for key in ("asks_password", "asks_otp", "asks_bank")
    )

    if high_risk:
        level = "high"
    elif warnings:
        level = "review"
    else:
        level = "no_listed_warning_signs"

    # Recommended actions
    next_steps = [
        "Visit the organisation's official website independently.",
        "Verify the recruiter and job role through official channels.",
        "Never share passwords, OTPs or banking credentials.",
        "Avoid paying unexpected recruitment or registration fees.",
        "Consult your college placement office if uncertain."
    ]

    return {
        "level": level,
        "warnings": warnings,
        "next_steps": next_steps,
        "verification_status": "Not independently verified",
        "disclaimer": (
            "This tool identifies warning signs. "
            "It cannot confirm whether an opportunity is genuine or fake."
        )
    }
