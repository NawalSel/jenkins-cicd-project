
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
pipeline {
    agent any

    environment {
        PYTHON = 'C:\\Users\\mnb10\\AppData\\Local\\Programs\\Python\\Python315\\python.exe'
    }

    stages {
        stage('Build') {
            steps {
                echo 'Starting the build process'
                bat '"%PYTHON%" --version'
                bat '"%PYTHON%" -m pip install -r requirements.txt'
                bat '"%PYTHON%" app.py'
            }
        }

        stage('Test') {
            steps {
                echo 'Running unit tests'
                bat '"%PYTHON%" -m pytest -v'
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

        success {
            echo 'CI Pipeline completed successfully!'
        }
        failure {
            echo 'CI Pipeline failed!'
        }
    }
}
