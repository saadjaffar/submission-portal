pipeline {
    agent any
    options { disableConcurrentBuilds() }
    triggers { githubPush() }
    environment {
        IMAGE     = 'fa23-bse-056-portal'
        IMAGE_TAG = "${BUILD_NUMBER}"
        HUB_REPO  = 'saadi092/submission-portal'
    }
    stages {
        stage('Docker Info') {
            steps {
                sh 'docker version'
                sh 'docker compose version'
            }
        }
        stage('Build') {
            steps {
                sh 'rm -rf reports && mkdir reports'
                sh 'docker build -t $IMAGE:$IMAGE_TAG .'
            }
        }
        stage('Test with Docker') {
            steps {
                sh 'docker run --name docker-test-$BUILD_NUMBER $IMAGE:$IMAGE_TAG python -m pytest -v --junitxml=/tmp/results.xml'
            }
            post {
                always {
                    sh 'docker cp docker-test-$BUILD_NUMBER:/tmp/results.xml reports/docker.xml || true'
                    sh 'docker rm -f docker-test-$BUILD_NUMBER || true'
                }
            }
        }
        stage('Test with Compose') {
            steps {
                sh 'docker compose run -T --name compose-test-$BUILD_NUMBER test python -m pytest -v --junitxml=/tmp/results.xml'
            }
            post {
                always {
                    sh 'docker cp compose-test-$BUILD_NUMBER:/tmp/results.xml reports/compose.xml || true'
                    sh 'docker rm -f compose-test-$BUILD_NUMBER || true'
                }
            }
        }
        stage('Deploy') {
            steps {
                sh 'docker compose up -d --no-build portal'
            }
        }
        stage('Push Image') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub', usernameVariable: 'DH_USER', passwordVariable: 'DH_TOKEN')]) {
                    sh 'echo "$DH_TOKEN" | docker login -u "$DH_USER" --password-stdin'
                    sh 'docker tag $IMAGE:$IMAGE_TAG $HUB_REPO:$GIT_COMMIT'
                                        retry(3) {
                        sh 'docker push $HUB_REPO:$GIT_COMMIT'
                    }
                    sh 'docker logout'
                }
            }
        }
        stage('Health Check') {
            steps {
                sh 'docker compose up -d --no-build --wait --wait-timeout 60 portal'
                sh '''docker compose exec -T portal python -c "import urllib.request; print('HTTP', urllib.request.urlopen('http://localhost:5000').status)"'''
            }
        }
    }
    post {
        always {
            junit allowEmptyResults: true, testResults: 'reports/*.xml'
        }
    }
}