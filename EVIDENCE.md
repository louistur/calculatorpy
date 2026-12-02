# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: [9e26d20b084eace10bbd1d49bbdfb1fea11ad1e1]
- Reused lab files, tests and examples: [identify and acknowledge]
- Feature branch and PR: [coursework, PR pending]
- Self-review: [Pending step 4]

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: [R1, test_batch_calculator.py]
- Expected result and actual failure: [The changed files were failing to commit to the Github repository as they were failing the tests I had written, which caused the ci.yml workflow file to stop the files from entering the repository. The expected result was that the add operator in the batch_calculator.py file would return the correct answer of 5 when given the values 2 and 3, however, on testing, the program returned a NotImplementedError, which meant that I had not implemented the function for this operator yet.]
- Before/fix commits: [
before: 1d385a5eb498f018e7cf3575d7f7c336ea8a2f4f
fix: fcef0b2b8542f6e62f430afff20d00c8c314b322
]
- Failing/passing local runs: [
python3 -m pytest -v,
NotImplementedError: Complete process_calculation for the coursework,
evidence/local-before.txt
]
- Failing/passing CI runs: [
https://github.com/louistur/calculatorpy/actions/runs/46408425230, 
1d385a5eb498f018e7cf3575d7f7c336ea8a2f4f, 
evidence/ci-before.txt, evidence/ci-before.png
]
- CI diagnosis: [
event: Run the tests
runner: ubuntu-latest
job: tests
useful log message: FAILED test_batch_calculator.py::test_process_calculation - NotImplementedError:
]
- Cause and implementation fix: [I added the add function to batch_calculator.py that was required by test_batch_calculator.py, and made sure that the syntax was the same as the test cases so that it would be accepted. I then committed these new changes to Github and found that the commit worked as the tests went through.]

## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
- Prerequisites and hook installation: [commands or README reference]
- Blocked commit attempt: [short transcript, base commit and working-tree state]
- Permitted commit after the fix: [short transcript and resulting hash]
- Hook limitations and independent CI checks: [your explanation]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [commands and saved output/diagnostic paths]
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
- Python version and Docker environment: [what you used]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
