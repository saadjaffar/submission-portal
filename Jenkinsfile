pipeline {
  agent { label 'fa23-bse-056-linux' }

  options { skipDefaultCheckout(true) }

  environment {
    RECEIVER_URL = 'http://host.docker.internal:5001/report'
  }

  stages {
    stage('Checkout') {
      steps {
        checkout scm
        sh 'git log -1 --oneline'
      }
    }

    stage('Environment Check') {
      steps {
        echo "Job name    : ${env.JOB_NAME}"
        echo "Build number: ${env.BUILD_NUMBER}"
        echo "Agent name  : ${env.NODE_NAME}"
        sh 'hostname; whoami; pwd; python3 --version'
      }
    }

    stage('Install Dependencies') {
      steps {
        sh '''
          python3 -m venv .venv
          . .venv/bin/activate
          pip install --upgrade pip
          pip install -r requirements.txt pytest
        '''
      }
    }

    stage('Test') {
      steps {
        catchError(buildResult: 'FAILURE', stageResult: 'FAILURE') {
          sh '''
            . .venv/bin/activate
            rm -rf reports
            mkdir -p reports
            python -m pytest -v --junitxml=reports/junit.xml
          '''
        }
      }
    }

    stage('Generate Report') {
      steps {
        sh '. .venv/bin/activate && python scripts/jenkins_report.py'
      }
    }

    stage('Archive Artifacts') {
      steps {
        archiveArtifacts artifacts: 'reports/**', fingerprint: true, allowEmptyArchive: true
      }
    }

    stage('Send Report') {
      steps {
        sh 'curl -sS --fail -X POST -H "Content-Type: application/json" --data @reports/report.json "$RECEIVER_URL"'
      }
    }
  }

  post {
    always {
      echo "Final build result: ${currentBuild.currentResult}"
    }
  }
}