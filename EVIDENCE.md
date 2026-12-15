\# Coursework evidence

Use these headings to organise your own results and explanations. Replace bracketed prompts and remove unused prompts. Supplied headings are permitted reuse; the evidence and explanation must be your own. Refer to short saved logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI runs as PDFs or screenshots, with short log excerpts, in `evidence/` and give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final release checks. Record the final release hash, CI run and fresh-checkout outcome in the separately submitted `SUBMISSION.txt`, outside the repository, and submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: \[9e26d20b084eace10bbd1d49bbdfb1fea11ad1e1\]

- Reused lab files, tests and examples: \[identify and acknowledge\]

- Feature branch and PR: \[coursework, PR pending\]

- Self-review: \[Pending step 4\]

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: \[R1, test\_batch\_calculator.py\]

- Expected result and actual failure: \[The changed files were failing to commit to the Github repository as they were failing the tests I had written, which caused the ci.yml workflow file to stop the files from entering the repository. The expected result was that the add operator in the batch\_calculator.py file would return the correct answer of 5 when given the values 2 and 3, however, on testing, the program returned a NotImplementedError, which meant that I had not implemented the function for this operator yet.\]

- Before/fix commits: \[ before: 1d385a5eb498f018e7cf3575d7f7c336ea8a2f4f fix: fcef0b2b8542f6e62f430afff20d00c8c314b322 \]

- Failing/passing local runs: \[ python3 -m pytest -v, NotImplementedError: Complete process\_calculation for the coursework, evidence/local-before.txt \]

- Failing/passing CI runs: \[ [https://github.com/louistur/calculatorpy/actions/runs/46408425230](https://github.com/louistur/calculatorpy/actions/runs/46408425230), 1d385a5eb498f018e7cf3575d7f7c336ea8a2f4f, evidence/ci-before.txt, evidence/ci-before.png \]

- CI diagnosis: \[ event: Run the tests runner: ubuntu-latest job: tests useful log message: FAILED test\_batch\_calculator.py::test\_process\_calculation - NotImplementedError: \]

- Cause and implementation fix: \[I added the add function to batch\_calculator.py that was required by test\_batch\_calculator.py, and made sure that the syntax was the same as the test cases so that it would be accepted. I then committed these new changes to Github and found that the commit worked as the tests went through.\]

## 3. Repeatable checks and local hook

- Common check script: \[scripts/check.sh, ./check.sh in scripts folder after running chmod +x check.sh\]

- Prerequisites and hook installation: \[requires python3 and pytest installed, may require chmod +x check.sh to make the file executable\]

- Blocked commit attempt: \[I introduced a bug in my calculator program to test the check.sh and ci.yml files, and they blocked the push from occuring due to the ruleset in place. evidence/failed-commit.png\]

- Permitted commit after the fix: \[I fixed the program and the commit went through without issue, it was no longer blocked by the ruleset as the tests were successful. Resulting hash: 1025c89e01fb2883ed1c5cbfdb7cce535dcf6aeb\]

- Hook limitations and independent CI checks: \[Due to the limitations of git, the hook file needs to be present in 2 different locations, which means that a copy needs to be made from the .git folder (which cannot be committed to github) and a seperate folder that can be committed to github.\]

The hook may use the same failure case as section 2 or another case. A blocked commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: \[python3 batch\_runner.py testexam.csv testoutput.txt\]

- Container build/run commands and image tag: \[to build either podman build .. -t calculator:1.0 or ./scripts/check.sh

- to run: podman run calculator:1.0\]

- Input/output transfer: \[Files enter the container by being initially copied into it during the build stage. This means that any files that should be used in the program should be factored into the build process as well.\]

- Mixed-run interpretation: \[Initially I had an error involving the batch\_runner.py program when running the Dockerfile, “batch\_runner.py: error: the following arguments are required: input, output”, which signifies that the input command wasn’t correct, I later found that I was putting the input and output arguments in the wrong place, and found that putting them in the CMD line in the Dockerfile rather than the actual command to run the docker image made it work as I wanted. “Processed 4 records: 4 succeeded, 0 failed.”\]

- Python version and Docker environment: \[python 3.12.3, podman 4.9.3\]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: \[hash: evidence/dockercicommit.txt

- URL: [https://github.com/louistur/calculatorpy/actions/runs/48296784928/job/148278210179](https://github.com/louistur/calculatorpy/actions/runs/48296784928/job/148278210179)

- saved file in evidence: evidence/dockerci.txt\]

- Test gate, image build and smoke-test outcomes: \[The smoke test will be run when the CI occurs, and will run a small batch of questions and answers to ensure that the calculation logic is working correctly. The image is automatically built from the check.sh file as specified and then ran into this smoke test, which checks for any wrong logic.\]

- Smoke fixture and expected-output check: \[/test\_smoke\_check.py, should output successful test when the check.sh file is run\]

- Failure handling: \[failed tests stop the build process because of the ci file, which would automatically stop the test if the build doesn’t return a passing value.\]

## 6. Reproduction notes

- Checkout tested during development: \[cw-v1.0\]

- Documented setup and commands tried: \[README.md\]

- Outcome and any limitations: \[The output container sometimes errors out when attempting to run.\]

The final fresh checkout must test the declared release commit. Record its outcome in `SUBMISSION.txt` after the documentation is committed, CI passes and the final commit is tagged. Do not create another commit just to insert that commit's own hash or CI-run URL into this file.

