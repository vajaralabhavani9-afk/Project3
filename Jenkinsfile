pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Validate') {
            steps {
                sh 'python3 validate.py'
            }
        }

        stage('Build') {
            steps {
                echo "🚀 Build running..."
            }
        }
    }
}
