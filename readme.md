---

## What Each Pipeline Stage Does

| Stage     | Description |
|-----------|-------------|
| **Checkout** | Retrieves the source code from the Git repository and lists the project files. |
| **Build** | Creates a Python virtual environment and installs dependencies from `requirements.txt`. |
| **Test** | Runs the unit tests using `pytest` and publishes the results in Jenkins as JUnit. |
| **Deploy** | Simulates a deployment by printing the message: `Deployment successful`. |

---

## ▶️ How to Run the Project Locally

```bash
# Create and activate a virtual environment (Mac/Linux)
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest -q

# Run the application
python app.py