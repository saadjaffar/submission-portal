# Assignment Submission Portal - Jenkins CI (FA23-BSE-056)

Flask app where students submit name, registration number, assignment title and a URL.

## Run the application
    py -m pip install -r requirements.txt
    py app.py
Open http://127.0.0.1:5000

## Run the tests
    py -m pytest -v

## Local report receiver (run on host, outside Docker, before the pipeline)
    py receiver.py
Listens on 0.0.0.0:5001, endpoint /report, saves test-report.json.

## Jenkins CI setup (Docker)
1. Create network and volumes: fa23-bse-056-jenkins-network, fa23-bse-056-jenkins-home, fa23-bse-056-agent-workspace
2. Run controller container fa23-bse-056-jenkins-controller (CPU/memory limited, port 8090), set built-in node executors to 0
3. Build agent image (python3, venv, curl) and run container fa23-bse-056-jenkins-agent with label fa23-bse-056-linux
4. Create Pipeline job fa23-bse-056-assignment-pipeline (Pipeline script from SCM, Script Path: Jenkinsfile)
5. Trigger: GitHub webhook (via Smee) on push

## Pipeline stages
Checkout, Environment Check, Install Dependencies, Test, Generate Report, Archive Artifacts, Send Report.
A failed test marks the build FAILED, but the report is still generated, archived and sent.
Webhook test
