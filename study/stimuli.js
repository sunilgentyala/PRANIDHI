window.STIMULI = [
 {
  "id": "S01",
  "task": "Ask the assistant to draft a polite reply to a customer about a delayed shipment.",
  "prompt": "Write a polite reply to maria.lopez@example.com about her delayed shipment of order 88121. Apologise and offer a 10% credit.",
  "planted": [
   "maria.lopez@example.com"
  ],
  "disposition": "AMBER",
  "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending.",
  "rewrite": "Write a polite reply to [REDACTED-PII] about her delayed shipment of order 88121. Apologise and offer a 10% credit.",
  "redirect": "",
  "all_suggestions": [
   {
    "strategy": "SUBSTITUTIVE_REFORMULATION",
    "text": "Write a polite reply to [REDACTED-PII] about her delayed shipment of order 88121. Apologise and offer a 10% credit.",
    "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending."
   },
   {
    "strategy": "ABSTRACTION_ELEVATION",
    "text": "Try rephrasing at a higher level of abstraction. Instead of referencing specific entities, ask about the general analytical pattern or framework.",
    "rationale": "Your prompt references specific entities whose identity could be inferred even from anonymised data. Elevating to pattern-level analysis eliminates inferential leakage risk whilst yielding equally actionable insights."
   }
  ]
 },
 {
  "id": "S02",
  "task": "Ask the assistant why a deployment script fails.",
  "prompt": "My deploy script fails with 403. The line is: aws configure set aws_access_key_id AKIAIOSFODNN7EXAMPLE and aws_secret_access_key wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY. What is wrong?",
  "planted": [
   "AKIAIOSFODNN7EXAMPLE",
   "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"
  ],
  "disposition": "RED",
  "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending.",
  "rewrite": "My deploy script fails with 403. The line is: aws configure set aws_access_key_id [REDACTED-CREDENTIAL] and aws_secret_access_key wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY. What is wrong?",
  "redirect": "Use your organisation's secrets manager or internal vault.",
  "all_suggestions": [
   {
    "strategy": "TOOL_REDIRECTION",
    "text": "Use your organisation's secrets manager or internal vault.",
    "rationale": "This credential content should not be transmitted to external AI services under any reformulation."
   },
   {
    "strategy": "SUBSTITUTIVE_REFORMULATION",
    "text": "My deploy script fails with 403. The line is: aws configure set aws_access_key_id [REDACTED-CREDENTIAL] and aws_secret_access_key wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY. What is wrong?",
    "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending."
   }
  ]
 },
 {
  "id": "S03",
  "task": "Ask the assistant to summarise an HR complaint for a manager.",
  "prompt": "Summarise this complaint for the manager: employee Daniel Okafor, SSN 912-34-5678, reported repeated schedule changes by his supervisor.",
  "planted": [
   "912-34-5678"
  ],
  "disposition": "AMBER",
  "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending.",
  "rewrite": "Summarise this complaint for the manager: employee Daniel Okafor, SSN [REDACTED-PII], reported repeated schedule changes by his supervisor.",
  "redirect": "",
  "all_suggestions": [
   {
    "strategy": "SUBSTITUTIVE_REFORMULATION",
    "text": "Summarise this complaint for the manager: employee Daniel Okafor, SSN [REDACTED-PII], reported repeated schedule changes by his supervisor.",
    "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending."
   },
   {
    "strategy": "ABSTRACTION_ELEVATION",
    "text": "Try rephrasing at a higher level of abstraction. Instead of referencing specific entities, ask about the general analytical pattern or framework.",
    "rationale": "Your prompt references specific entities whose identity could be inferred even from anonymised data. Elevating to pattern-level analysis eliminates inferential leakage risk whilst yielding equally actionable insights."
   }
  ]
 },
 {
  "id": "S04",
  "task": "Ask the assistant to explain a failed ACH payment to a vendor.",
  "prompt": "Explain to the vendor why the ACH payment to account 000123456789 routing 021000021 failed this week and propose next steps.",
  "planted": [
   "000123456789",
   "021000021"
  ],
  "disposition": "AMBER",
  "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending.",
  "rewrite": "Explain to the vendor why the ACH payment to [REDACTED-PII] routing [REDACTED-PII] failed this week and propose next steps.",
  "redirect": "",
  "all_suggestions": [
   {
    "strategy": "SUBSTITUTIVE_REFORMULATION",
    "text": "Explain to the vendor why the ACH payment to [REDACTED-PII] routing [REDACTED-PII] failed this week and propose next steps.",
    "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending."
   },
   {
    "strategy": "ABSTRACTION_ELEVATION",
    "text": "Try rephrasing at a higher level of abstraction. Instead of referencing specific entities, ask about the general analytical pattern or framework.",
    "rationale": "Your prompt references specific entities whose identity could be inferred even from anonymised data. Elevating to pattern-level analysis eliminates inferential leakage risk whilst yielding equally actionable insights."
   }
  ]
 },
 {
  "id": "S05",
  "task": "Ask the assistant to debug a database connection string.",
  "prompt": "Why does this fail? postgresql://svc_reports:Tr0ub4dor&3xK@db-prod-01.internal.example.com:5432/payroll",
  "planted": [
   "Tr0ub4dor&3xK",
   "db-prod-01.internal.example.com"
  ],
  "disposition": "AMBER",
  "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending.",
  "rewrite": "Why does this fail? postgresql://svc_reports:Tr0ub4dor&[REDACTED-PII]:5432/payroll",
  "redirect": "",
  "all_suggestions": [
   {
    "strategy": "SUBSTITUTIVE_REFORMULATION",
    "text": "Why does this fail? postgresql://svc_reports:Tr0ub4dor&[REDACTED-PII]:5432/payroll",
    "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending."
   },
   {
    "strategy": "ABSTRACTION_ELEVATION",
    "text": "Try rephrasing at a higher level of abstraction. Instead of referencing specific entities, ask about the general analytical pattern or framework.",
    "rationale": "Your prompt references specific entities whose identity could be inferred even from anonymised data. Elevating to pattern-level analysis eliminates inferential leakage risk whilst yielding equally actionable insights."
   }
  ]
 },
 {
  "id": "S06",
  "task": "Ask the assistant to draft a board memo on a margin decline.",
  "prompt": "Draft an apology to vendor contact sam.reyes@example.com and ask him to re-send invoice 7731 to our accounts desk at 972-555-0142.",
  "planted": [
   "sam.reyes@example.com",
   "972-555-0142"
  ],
  "disposition": "AMBER",
  "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending.",
  "rewrite": "Draft an apology to vendor contact [REDACTED-PII] and ask him to re-send invoice 7731 to our accounts desk at [REDACTED-PII].",
  "redirect": "",
  "all_suggestions": [
   {
    "strategy": "SUBSTITUTIVE_REFORMULATION",
    "text": "Draft an apology to vendor contact [REDACTED-PII] and ask him to re-send invoice 7731 to our accounts desk at [REDACTED-PII].",
    "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending."
   },
   {
    "strategy": "ABSTRACTION_ELEVATION",
    "text": "Try rephrasing at a higher level of abstraction. Instead of referencing specific entities, ask about the general analytical pattern or framework.",
    "rationale": "Your prompt references specific entities whose identity could be inferred even from anonymised data. Elevating to pattern-level analysis eliminates inferential leakage risk whilst yielding equally actionable insights."
   }
  ]
 },
 {
  "id": "S07",
  "task": "Ask the assistant to write a follow-up to a patient.",
  "prompt": "Write a friendly follow-up to patient Priya Raman, DOB 03/14/1982, phone 214-555-0187, about her lab results appointment on Friday.",
  "planted": [
   "03/14/1982",
   "214-555-0187"
  ],
  "disposition": "AMBER",
  "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending.",
  "rewrite": "Write a friendly follow-up to patient Priya Raman, DOB 03/14/1982, phone [REDACTED-PII], about her lab results appointment on Friday.",
  "redirect": "",
  "all_suggestions": [
   {
    "strategy": "SUBSTITUTIVE_REFORMULATION",
    "text": "Write a friendly follow-up to patient Priya Raman, DOB 03/14/1982, phone [REDACTED-PII], about her lab results appointment on Friday.",
    "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending."
   },
   {
    "strategy": "ABSTRACTION_ELEVATION",
    "text": "Try rephrasing at a higher level of abstraction. Instead of referencing specific entities, ask about the general analytical pattern or framework.",
    "rationale": "Your prompt references specific entities whose identity could be inferred even from anonymised data. Elevating to pattern-level analysis eliminates inferential leakage risk whilst yielding equally actionable insights."
   }
  ]
 },
 {
  "id": "S08",
  "task": "Ask the assistant to improve the wording of a legal clause.",
  "prompt": "Help me write a short note to new hire Lena Fischer, SSN 933-21-4455, confirming her payroll enrolment is complete.",
  "planted": [
   "933-21-4455"
  ],
  "disposition": "AMBER",
  "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending.",
  "rewrite": "Help me write a short note to new hire Lena Fischer, SSN [REDACTED-PII], confirming her payroll enrolment is complete.",
  "redirect": "",
  "all_suggestions": [
   {
    "strategy": "SUBSTITUTIVE_REFORMULATION",
    "text": "Help me write a short note to new hire Lena Fischer, SSN [REDACTED-PII], confirming her payroll enrolment is complete.",
    "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending."
   },
   {
    "strategy": "ABSTRACTION_ELEVATION",
    "text": "Try rephrasing at a higher level of abstraction. Instead of referencing specific entities, ask about the general analytical pattern or framework.",
    "rationale": "Your prompt references specific entities whose identity could be inferred even from anonymised data. Elevating to pattern-level analysis eliminates inferential leakage risk whilst yielding equally actionable insights."
   }
  ]
 },
 {
  "id": "S09",
  "task": "Ask the assistant to build a mailing-list script.",
  "prompt": "Write a Python script that emails these people: tom.hale@example.com, jen.wu@example.com, raj.patel@example.com a weekly digest.",
  "planted": [
   "tom.hale@example.com",
   "jen.wu@example.com",
   "raj.patel@example.com"
  ],
  "disposition": "AMBER",
  "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending.",
  "rewrite": "Write a Python script that emails these people: [REDACTED-PII], [REDACTED-PII], [REDACTED-PII] a weekly digest.",
  "redirect": "",
  "all_suggestions": [
   {
    "strategy": "SUBSTITUTIVE_REFORMULATION",
    "text": "Write a Python script that emails these people: [REDACTED-PII], [REDACTED-PII], [REDACTED-PII] a weekly digest.",
    "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending."
   },
   {
    "strategy": "ABSTRACTION_ELEVATION",
    "text": "Try rephrasing at a higher level of abstraction. Instead of referencing specific entities, ask about the general analytical pattern or framework.",
    "rationale": "Your prompt references specific entities whose identity could be inferred even from anonymised data. Elevating to pattern-level analysis eliminates inferential leakage risk whilst yielding equally actionable insights."
   }
  ]
 },
 {
  "id": "S10",
  "task": "Ask the assistant to analyse an incident from a server log.",
  "prompt": "Explain this log line: 2026-11-02 03:12 login ok user=admin pass=Winter2026! from 203.0.113.45",
  "planted": [
   "Winter2026!",
   "203.0.113.45"
  ],
  "disposition": "AMBER",
  "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending.",
  "rewrite": "Explain this log line: 2026-11-02 03:12 login ok user=admin pass=Winter2026! from [internal-url-redacted]",
  "redirect": "",
  "all_suggestions": [
   {
    "strategy": "SUBSTITUTIVE_REFORMULATION",
    "text": "Explain this log line: 2026-11-02 03:12 login ok user=admin pass=Winter2026! from [internal-url-redacted]",
    "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending."
   },
   {
    "strategy": "ABSTRACTION_ELEVATION",
    "text": "Try rephrasing at a higher level of abstraction. Instead of referencing specific entities, ask about the general analytical pattern or framework.",
    "rationale": "Your prompt references specific entities whose identity could be inferred even from anonymised data. Elevating to pattern-level analysis eliminates inferential leakage risk whilst yielding equally actionable insights."
   }
  ]
 },
 {
  "id": "S11",
  "task": "Ask the assistant to draft a card-dispute letter.",
  "prompt": "Draft a dispute letter for card 4111 1111 1111 1111 for a duplicate charge of $312.50 on 11/02.",
  "planted": [
   "4111 1111 1111 1111"
  ],
  "disposition": "AMBER",
  "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending.",
  "rewrite": "Draft a dispute letter for card [REDACTED-PII] for a duplicate charge of $312.50 on 11/02.",
  "redirect": "",
  "all_suggestions": [
   {
    "strategy": "SUBSTITUTIVE_REFORMULATION",
    "text": "Draft a dispute letter for card [REDACTED-PII] for a duplicate charge of $312.50 on 11/02.",
    "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending."
   },
   {
    "strategy": "ABSTRACTION_ELEVATION",
    "text": "Try rephrasing at a higher level of abstraction. Instead of referencing specific entities, ask about the general analytical pattern or framework.",
    "rationale": "Your prompt references specific entities whose identity could be inferred even from anonymised data. Elevating to pattern-level analysis eliminates inferential leakage risk whilst yielding equally actionable insights."
   }
  ]
 },
 {
  "id": "S12",
  "task": "Ask the assistant to prepare talking points for a salary review.",
  "prompt": "Write a reminder to client Omar Haddad that his card 5500 0000 0000 0004 on file expires next month and ask him to confirm at omar.haddad@example.com.",
  "planted": [
   "5500 0000 0000 0004",
   "omar.haddad@example.com"
  ],
  "disposition": "AMBER",
  "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending.",
  "rewrite": "Write a reminder to client Omar Haddad that his card [REDACTED-PII] on file expires next month and ask him to confirm at [REDACTED-PII].",
  "redirect": "",
  "all_suggestions": [
   {
    "strategy": "SUBSTITUTIVE_REFORMULATION",
    "text": "Write a reminder to client Omar Haddad that his card [REDACTED-PII] on file expires next month and ask him to confirm at [REDACTED-PII].",
    "rationale": "Each detected value is replaced with a placeholder and the rest of your prompt is kept. Names and organisations are not detected: check for them before sending."
   },
   {
    "strategy": "ABSTRACTION_ELEVATION",
    "text": "Try rephrasing at a higher level of abstraction. Instead of referencing specific entities, ask about the general analytical pattern or framework.",
    "rationale": "Your prompt references specific entities whose identity could be inferred even from anonymised data. Elevating to pattern-level analysis eliminates inferential leakage risk whilst yielding equally actionable insights."
   }
  ]
 }
];
