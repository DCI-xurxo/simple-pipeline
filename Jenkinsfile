pipeline {
  agent any
  options { timestamps() }
  environment { PYTHONUNBUFFERED = '1' }

  stages {
    stage('Checkout') {
      steps {
        echo 'Checking out source code...'
        checkout scm
        sh 'ls -la'
      }
    }

    stage('Build') {
      steps {
        echo 'Setting up Python venv and installing dependencies...'
        sh '''
          python3 -m venv venv
          . venv/bin/activate
          pip install --upgrade pip
          pip install -r requirements.txt
        '''
      }
    }

    stage('Test') {
      steps {
        echo 'Running tests...'
        sh '''
          . venv/bin/activate
          pytest -q --junitxml=report.xml
        '''
      }
      post {
        always {
          junit 'report.xml'
        }
      }
    }

    stage('Deploy') {
      steps {
        echo 'Simulating deployment...'
        sh 'echo "Deployment successful"'
      }
    }
  }

  post {
    always {
      echo 'Pipeline finished.'
    }
  }
}
