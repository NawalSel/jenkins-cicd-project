
pipeline {
    agent any

    stages {
        stage('Build') {
            steps {
                echo 'Starting the build process'
                bat 'python --version'
                bat 'python -m pip install -r requirements.txt'
                bat 'python app.py'
            }
        }

        stage('Test') {
            steps {
                echo 'Running unit tests'
                bat 'python -m pytest -v'
            }
        }
    }

    post {
        success {
            echo 'CI Pipeline completed successfully!'
        }
        failure {
            echo 'CI Pipeline failed!'
        }
    }
}
