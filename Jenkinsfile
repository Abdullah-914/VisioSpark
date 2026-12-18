pipeline {
  agent any
  environment { TAG = "${BUILD_NUMBER}" }
  triggers { pollSCM('H/2 * * * *') }
  stages {
    stage('Syntax Test') {
      steps { sh 'docker run --rm -v $WORKSPACE/backend:/app -w /app node:20-alpine node --check server.js' }
    }
    stage('Build Images') {
      steps {
        sh 'docker build -t visio-backend:$TAG backend'
        sh 'docker build -t visio-frontend:$TAG frontend'
      }
    }
    stage('Trivy Scan') {
      steps {
        sh 'trivy image --scanners vuln --severity HIGH,CRITICAL --no-progress --exit-code 0 -o trivy-backend.txt visio-backend:$TAG'
        sh 'trivy image --scanners vuln --severity HIGH,CRITICAL --no-progress --exit-code 0 -o trivy-frontend.txt visio-frontend:$TAG'
        sh 'grep -h "Total" trivy-backend.txt trivy-frontend.txt || true'
      }
    }
    stage('Load to Minikube') {
      steps {
        sh 'minikube image load visio-backend:$TAG'
        sh 'minikube image load visio-frontend:$TAG'
      }
    }
    stage('Deploy') {
      steps {
        sh 'kubectl apply -f k8s/'
        sh 'kubectl set image deployment/backend backend=visio-backend:$TAG'
        sh 'kubectl set image deployment/frontend frontend=visio-frontend:$TAG'
        sh 'kubectl rollout status deployment/backend --timeout=120s'
        sh 'kubectl rollout status deployment/frontend --timeout=120s'
      }
    }
    stage('Selenium Test') {
      steps {
        sh 'BASE_URL=http://$(minikube ip):30080 python3 tests/selenium_test.py'
      }
    }
    stage('Verify') {
      steps { sh 'kubectl get pods,svc' }
    }
  }
  post {
    always { archiveArtifacts artifacts: 'trivy-*.txt', allowEmptyArchive: true }
  }
}
