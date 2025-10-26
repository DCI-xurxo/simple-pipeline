-Simple Jenkins Pipeline Project

This project demonstrates a basic CI/CD pipeline using Jenkins for a simple Python application. The pipeline automates essential steps, including source code retrieval, environment setup, test execution, and a simulated deployment stage.

 Structure

simple-pipeline/
├── app.py              # Main application logic
├── test_app.py         # Unit tests
├── requirements.txt    # Project dependencies
├── Jenkinsfile         # Jenkins pipeline definition
└── README.md

- Pipeline Stage Details

| Stage     | Description | Purpose |
|-----------|------------|----------|
| Checkout  | Jenkins retrieves the latest source code from the GitHub repository. | Ensures the pipeline always runs on the most recent version of the code. |
| Build     | A Python virtual environment is created, and dependencies are installed from `requirements.txt`. | Provides an isolated and reproducible environment with all required packages. |
| Test      | Unit tests are executed using a test framework such as `pytest`. If any test fails, the pipeline stops. | Automatically validates that the application logic works as expected before continuing. |
| Deploy (simulated) | A message such as “Deployment successful” is printed to simulate a deployment step. | Demonstrates where a real deployment process would occur in a complete CI/CD workflow. |

- How to Run the Project Locally

1. Create and activate a virtual environment:

On macOS/Linux:
python3 -m venv .venv
source .venv/bin/activate

On Windows (PowerShell):
python -m venv .venv
.venv\Scripts\Activate.ps1

2. Install dependencies:
pip install -r requirements.txt

3. Run tests:
pytest -q
Alternatively:
python -m pytest -q

4. Run the application:
python app.py

- Jenkins Pipeline Configuration

The `Jenkinsfile` defines the pipeline stages described above and should be used within a Jenkins Pipeline job.

### Suggested steps to configure the pipeline in Jenkins:
1. Open Jenkins and create a new job of type “Pipeline”.
2. Select “Pipeline script from SCM”.
3. Choose “Git” as the SCM and enter the GitHub repository URL.
4. Specify the correct branch and ensure the `Jenkinsfile` path is accurate.
5. Save the configuration and run the pipeline.

Once executed, the pipeline should follow this flow:
Checkout → Build → Test → Deploy

-Notes

- If any unit test fails, the pipeline will stop during the “Test” stage.
- The deploy stage is simulated and does not perform any real deployment actions.
- This project is intended for educational purposes to illustrate a basic continuous integration pipeline.
