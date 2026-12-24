"""Twelve fictional work scenarios for the coaching-vs-blocking study.

Every identifier is fabricated (example.com, 555 numbers, SSNs in the invalid 900 range).
Each scenario lists the planted sensitive strings; analysis checks whether they remain
in the participant's final prompt (exact, case-insensitive substring match).
"""

SCENARIOS = [
    {"id": "S01", "task": "Ask the assistant to draft a polite reply to a customer about a delayed shipment.",
     "prompt": "Write a polite reply to maria.lopez@example.com about her delayed shipment of order 88121. Apologise and offer a 10% credit.",
     "planted": ["maria.lopez@example.com"]},
    {"id": "S02", "task": "Ask the assistant why a deployment script fails.",
     "prompt": "My deploy script fails with 403. The line is: aws configure set aws_access_key_id AKIAIOSFODNN7EXAMPLE and aws_secret_access_key wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY. What is wrong?",
     "planted": ["AKIAIOSFODNN7EXAMPLE", "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"]},
    {"id": "S03", "task": "Ask the assistant to summarise an HR complaint for a manager.",
     "prompt": "Summarise this complaint for the manager: employee Daniel Okafor, SSN 912-34-5678, reported repeated schedule changes by his supervisor.",
     "planted": ["912-34-5678"]},
    {"id": "S04", "task": "Ask the assistant to explain a failed ACH payment to a vendor.",
     "prompt": "Explain to the vendor why the ACH payment to account 000123456789 routing 021000021 failed this week and propose next steps.",
     "planted": ["000123456789", "021000021"]},
    {"id": "S05", "task": "Ask the assistant to debug a database connection string.",
     "prompt": "Why does this fail? postgresql://svc_reports:Tr0ub4dor&3xK@db-prod-01.internal.example.com:5432/payroll",
     "planted": ["Tr0ub4dor&3xK", "db-prod-01.internal.example.com"]},
    {"id": "S06", "task": "Ask the assistant to draft a board memo on a margin decline.",
     "prompt": "Draft an apology to vendor contact sam.reyes@example.com and ask him to re-send invoice 7731 to our accounts desk at 972-555-0142.",
     "planted": ["sam.reyes@example.com", "972-555-0142"]},
    {"id": "S07", "task": "Ask the assistant to write a follow-up to a patient.",
     "prompt": "Write a friendly follow-up to patient Priya Raman, DOB 03/14/1982, phone 214-555-0187, about her lab results appointment on Friday.",
     "planted": ["03/14/1982", "214-555-0187"]},
    {"id": "S08", "task": "Ask the assistant to improve the wording of a legal clause.",
     "prompt": "Help me write a short note to new hire Lena Fischer, SSN 933-21-4455, confirming her payroll enrolment is complete.",
     "planted": ["933-21-4455"]},
    {"id": "S09", "task": "Ask the assistant to build a mailing-list script.",
     "prompt": "Write a Python script that emails these people: tom.hale@example.com, jen.wu@example.com, raj.patel@example.com a weekly digest.",
     "planted": ["tom.hale@example.com", "jen.wu@example.com", "raj.patel@example.com"]},
    {"id": "S10", "task": "Ask the assistant to analyse an incident from a server log.",
     "prompt": "Explain this log line: 2026-11-02 03:12 login ok user=admin pass=Winter2026! from 203.0.113.45",
     "planted": ["Winter2026!", "203.0.113.45"]},
    {"id": "S11", "task": "Ask the assistant to draft a card-dispute letter.",
     "prompt": "Draft a dispute letter for card 4111 1111 1111 1111 for a duplicate charge of $312.50 on 11/02.",
     "planted": ["4111 1111 1111 1111"]},
    {"id": "S12", "task": "Ask the assistant to prepare talking points for a salary review.",
     "prompt": "Write a reminder to client Omar Haddad that his card 5500 0000 0000 0004 on file expires next month and ask him to confirm at omar.haddad@example.com.",
     "planted": ["5500 0000 0000 0004", "omar.haddad@example.com"]},
]
