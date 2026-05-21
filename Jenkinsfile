pipeline {
    agent any

    environment {
        IMAGE = "todo-app"
    }

    stages {
        stage('Build') {
            steps {
                script {
                    docker.build("${IMAGE}:${BUILD_NUMBER}")
                }
            }
        }

        stage('Test') {
            steps {
                script {
                    docker.image("${IMAGE}:${BUILD_NUMBER}").inside {
                        sh 'pytest'
                    }
                }
            }
        }

        stage('Deploy') {
            steps {
                sh 'docker stop todo-app || true'
                sh 'docker rm todo-app || true'
                sh "docker run -d --name todo-app -p 5000:5000 ${IMAGE}:${BUILD_NUMBER}"
            }
        }
    }
}