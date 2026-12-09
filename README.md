 SWYNEX AI Internship — Task 01

 Define Support Intents and Test Cases

 Context and objective

This is a fictional, synthetic practice case, not a real client engagement. The objective is to group questions by intent and define expected answers and abstentions.

 Supplied inputs

The unchanged source files are in `01_Original_Files/`: practice-data.csv (24 records, five fields), data-dictionary.csv, mock-input.json, validation-template.csv, learning-guide.pdf, task-brief.pdf, and submission-checklist.pdf.

 Working outputs

 `02_Working_Files/working-data.csv`: separate working copy.
 `02_Working_Files/intent-matrix.xlsx`: three-intent matrix.
 `03_Validation/validation-results.csv`: expected and observed results.
 `03_Validation/validation-run.txt`: execution log.

Tools and setup

Use Excel or Google Sheets to inspect CSV/XLSX files. Python 3.8+ runs the reproducible validation demonstration. From the repository root, run `python src/validate.py`.

 Method

1. Preserve originals.
2. Inspect the data dictionary and practice records.
3. Group questions using the supplied intent field.
4. Define reference answer, expected action, and handling rule.
5. Execute normal, missing-input, and constraint-violation tests.

Retain the validation results and supporting evidence.Intent definitions

 password reset → answer using supplied reset guidance.
 billing question → route to billing support.
 unknown request → abstain from disclosing another user's record.

 Assumptions

All records are synthetic. Field names are retained; case\_id is treated as text. No missing values are silently replaced. The empty-question test is a documented synthetic test because the supplied 24 records do not contain an empty question.

Limitations

The Python program is a transparent rule-based reference implementation, not a trained AI model or production chatbot. It does not access real accounts, billing systems, or customer records. The repeated examples cover only three supplied intents and do not represent broad real-world language coverage.

 Validation

See `03_Validation/validation-results.csv` and `03_Validation/validation-run.txt`. A test passes only when observed answer and action match the defined expected answer and action.



 Conclusion

This project demonstrates how fictional support questions can be grouped into three intents, assigned expected assistant behaviours, and evaluated through three validation scenarios. The Intent Matrix, working files, validation results, execution log, and documentation provide a clear and reproducible record of the completed task.

