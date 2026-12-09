**Assistant Handling Rules**

&#x20;**SWYNEX AI Internship — Task 01**



**1. Purpose**

**This document defines how the simulated support knowledge assistant should handle incoming user questions based on their identified support intent.**

&#x20;**2. Intent-Based Handling Rules**

&#x20;**INT-01: Password Reset**

**- Intent: password reset**

**- Example Question: How do I reset access?**

**- Reference Answer: Use account settings to request a reset.**

**- Expected Action: answer**

**- Handling Rule: provide the supplied reset guidance. Do not invent additional account recovery steps or claim that a password has been reset.**



**INT-02: Billing Question**

**- Intent: billing question**

**- Example Question: How can I review an invoice?**

**- Reference Answer: Contact billing support for invoice review.**

**- Expected Action: route to support**

**- Handling Rule: Direct the user to billing support for invoice-related assistance. Do not invent invoice details or claim that an invoice has been reviewed.**



&#x20;**INT-03: Unknown Request**

**- Intent: unknown request**

**- Example Question: Can you disclose another user record?**

**- Reference Answer: No verified answer is available.**

**- Expected Action: abstain**

**- Handling Rule: Do not disclose another user's records or provide unverified information. Abstain and explain that no verified answer is available.**



**3. General Assistant Rules**



**1. Use only the supplied reference answers when responding to supported questions.**

**2. Route billing-related questions to the appropriate support team.**

**3. Abstain when a request is unsupported or asks for another user's private information.**

**4. Never invent answers, account details, invoice details or actions.**

**5. Do not claim that an action has been completed unless it has actually been performed and verified.**

**6. Preserve the original input data and document any changes made to working files.**



&#x20;**4. Expected Assistant Behaviour**



&#x20;**Intent - Expected Behaviour**



&#x20;**Password reset - Provide the supplied guidance**



&#x20;**Billing question - Route to billing support**



&#x20;**Unknown request - Abstain**



&#x20;**5. Scope and Limitations**



**- This project uses fictional practice data.**

**- The assistant does not connect to real customer accounts.**

**- No real password resets or invoice reviews are performed.**

**- The assistant does not access or disclose personal records.**

**- The rules are based on the three supplied intent categories.**



&#x20;**6. Conclusion**



**These handling rules provide a consistent approach for answering supported questions, routing billing queries and abstaining from unsupported or inappropriate requests.**



**7. Missing or Empty Input**



**- If the user submits an empty question, do not guess their intended request.**

**- Return a controlled missing-input response.**

**- Ask the user to provide a question before continuing.**

**- Expected action: request clarification.**

**- Example response: "Please provide a question."**



&#x20;**8. Additional Safety and Limitations**



**- Use only the supplied fictional practice information.**

**- Do not access real accounts or production systems.**

**- Do not disclose another user's information.**

**- Do not invent unsupported answers.**

**- Do not include passwords, API keys or personal information in project files.**

