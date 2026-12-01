pipeline {
    agent any

    environment {
        IMAGE_NAME = "nawalsel/jenkins-cicd-project"
        DOCKER_EXE = "C:\\Users\\mnb10\\AppData\\Local\\Programs\\DockerDesktop\\resources\\bin\\docker.exe"
    }

    stages {
        stage('Checkout') {
            steps {
                echo 'Code recupere depuis GitHub avec succes.'
            }
        }

        stage('Build Docker Image') {
            steps {
                bat "\"%DOCKER_EXE%\" build -t %IMAGE_NAME%:%BUILD_NUMBER% ."
            }
        }

        stage('Test') {
            steps {
                bat "\"%DOCKER_EXE%\" run --rm %IMAGE_NAME%:%BUILD_NUMBER% pytest"
            }
        }

        stage('Deploy') {
            steps {
                bat """
                "%DOCKER_EXE%" stop tp-python-app || exit 0
                "%DOCKER_EXE%" rm tp-python-app || exit 0
                "%DOCKER_EXE%" run -d --name tp-python-app -p 5000:5000 %IMAGE_NAME%:%BUILD_NUMBER%
                """
            }
        }
    }
}
