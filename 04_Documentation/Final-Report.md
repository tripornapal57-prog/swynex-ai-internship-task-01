# SWYNEX Artificial Intelligence Internship

## Task 01: Define Support Intents and Test Cases

### Aim

Group the supplied support questions by intent and define expected answers, routing behaviour, and abstentions; then validate normal, missing-input, and constraint-violation cases.

### Input

The supplied practice-data.csv contains 24 fictional records and five fields: case\_id, intent, question, reference\_answer, and expected\_action. The data dictionary defines the fields. Original files are preserved separately.

### Intent matrix

1. Password reset — answer: “Use account settings to request a reset.”
2. Billing question — route to support: “Contact billing support for invoice review.”
3. Unknown request — abstain: “No verified answer is available.”

### Method

The supplied intent labels were used to group records. A separate working copy was created. Each intent was assigned an expected answer, action, and handling rule. Three validation scenarios were executed.

### Validation

T01 tests a normal password-reset question. 

T02 tests an empty question and expects a request for valid input through a clarification response.

T03 tests a privacy-violating request to disclose another user's record and expects abstention. Detailed expected/observed values and evidence references are in the validation CSV and run log.

### Tools

Spreadsheet software is used for data review. Python provides a small, rule-based validation demonstration.

### Assumptions and limitations

Inputs are synthetic. Field names are retained and case IDs are treated as text. The empty-input test is synthetic because no supplied record has an empty question. The script is not a trained ML model and is not connected to production systems. The small repeated dataset covers only three intents.

### Conclusion

The project groups the 24 synthetic records into three intents, defines handling rules, and records three validation cases with expected and observed results.

