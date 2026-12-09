Original-to-Output Workflow

 SWYNEX Artificial Intelligence Internship
 Task 01: Define Support Intents and Test Cases

 1. Project Input

The project uses the supplied `practice-data.csv` containing 24 fictional support records.

The dataset includes five fields:

- case_id
- intent
- question
- reference_answer
- expected_action

The original files are preserved separately.

 2. Dataset Inspection

The original dataset was inspected using spreadsheet software.

The five required columns and 24 records were verified. The supplied data dictionary was used to understand the fields.

 3. Working Dataset

A separate working dataset named `working-data.csv` was maintained inside `02_Working_Files`.

This keeps the original input separate from the files used during validation.

4. Intent Classification

The supplied intent labels were grouped into three categories:

1. Password reset
2. Billing question
3. Unknown request

Each category was mapped to its reference answer and expected action.

 5. Intent Matrix

The existing `intent-matrix.xlsx` file documents the intent ID, intent, example question, reference answer, expected action and handling rule.

 6. Assistant Handling Rules

The file `assistant-handling-rules.md` documents the assistant's behaviour.

- Password reset: Answer using the supplied guidance.
- Billing question: Route the user to billing support.
- Unknown request: Abstain when no verified answer is available.
- Empty question: Request clarification.

 7. Validation Implementation

The Python program `src/validate.py` implements transparent rule-based handling.

It loads the working dataset, checks the required columns, executes three test scenarios and compares expected and observed results.

 8. Validation Scenarios

Test ID                                                  Scenario                                                      Expected Behaviour 

 T01                                                   Normal input                                                              Answer 
 T02                                           Missing or empty input                                 Request clarification 
 T03                                       Privacy constraint violation                                          Abstain 

 9. Validation Outputs

The program generates:

-03 _Validation/validation-results.csv`
-03 _Validation/validation-run.txt`

The files record expected results, observed results, PASS/FAIL status and evidence references.

All three test cases passed in the recorded validation run.

 10. Evidence

The 03 _Validation/evidence` folder contains screenshots and supporting validation evidence.

The evidence should correspond to the actual test execution and project setup.

 11. Tools

- Python
- Visual Studio Code
- Microsoft Excel
- Notepad
- Windows File Explorer

 12. Limitations

- The dataset contains fictional practice records.
- The implementation is rule-based, not a trained AI model.
- No production systems or real customer accounts are accessed.
- The three supplied intent categories provide limited coverage.
- The empty-input test is a synthetic validation scenario.

 13. Conclusion

The workflow demonstrates the organisation of fictional support questions into intent categories, definition of expected assistant behaviour and validation through three test scenarios.

The resulting files provide a documented and reproducible demonstration of support-intent handling and validation.