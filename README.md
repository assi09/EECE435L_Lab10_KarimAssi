# EECE435L Lab 10 — Jenkins CI/CD

The Python application, unit tests, and `Jenkinsfile_Karim_Assi` implement the graded Jenkins pipeline. The handout's example application returns `Hello, World!` while its sample test expects a personalized greeting; this project uses the personalized form consistently.

## Jenkins setup

The required job name is `Python-CI-CD`. Configure a **Pipeline** job with **Pipeline script from SCM**, **Git**, repository URL `https://github.com/assi09/EECE435L_Lab10_KarimAssi.git`, branch `*/main`, and **Script Path** `Jenkinsfile_Karim_Assi`. For a private repository, add a Jenkins Git credential with read access. Install the Git, Pipeline, SSH Agent, and JUnit plugins. The `Dockerfile.jenkins` builds a local Jenkins controller with supported Java, Python, Git, and those plugins.

Build the Jenkins runtime and start it on port 8080:

```sh
docker build -f Dockerfile.jenkins -t lab10-jenkins .
docker volume create lab10-jenkins-home
docker run -d --name lab10-jenkins -p 8080:8080 -p 50000:50000 \
  -v lab10-jenkins-home:/var/jenkins_home lab10-jenkins
docker exec lab10-jenkins cat /var/jenkins_home/secrets/initialAdminPassword
```

Open `http://localhost:8080`, unlock Jenkins using the displayed password, and complete the initial setup. Create and run the job. The stages are Setup, Lint, Test, Coverage, Security Scan, and Deploy. Deploy copies the application into Jenkins' persistent home and smoke tests it; build artifacts are archived before workspace cleanup.

The verified Jenkins run is build #2, which finished `SUCCESS`. Its full output is in `evidence/jenkins_build_2_console.txt`, and `Lab10_Report_Karim_Assi.docx` explains the pipeline changes and results.

## Local verification

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m flake8 app.py tests
.venv/bin/python -m pytest -v tests
.venv/bin/python -m coverage run --source=app -m pytest tests
.venv/bin/python -m coverage report --fail-under=90
.venv/bin/python -m bandit -r app.py
DEPLOY_ROOT="$PWD/deployment" sh scripts/deploy.sh
```
