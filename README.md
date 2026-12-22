# Assignment Submission Portal - Docker + Jenkins CI (FA23-BSE-056)

Docker Hub: https://hub.docker.com/r/saadi092/submission-portal

## Method 1: Dockerfile
    docker build -t fa23-bse-056-portal .
    docker run -d --name portal -p 5000:5000 -v portal-data:/data fa23-bse-056-portal
    docker run --rm fa23-bse-056-portal python -m pytest -v
    docker rm -f portal

## Method 2: Docker Compose
Remove the Method 1 container first (both use port 5000).

    docker compose up -d --build
    docker compose run --rm test
    docker compose down

Open http://localhost:5000

`docker compose down` keeps the `portal-data` volume.
`docker compose down -v` deletes it with all submissions.

## Jenkins
    docker build -t fa23-bse-056-jenkins jenkins
    docker run -d --name jenkins-lab -p 8090:8080 -v jenkins-lab-home:/var/jenkins_home -v /var/run/docker.sock:/var/run/docker.sock fa23-bse-056-jenkins
    ngrok http --url=pseudoaquatic-flexile-tayna.ngrok-free.dev 8090

- Job: Pipeline script from SCM, script path `Jenkinsfile`
- GitHub webhook: `<ngrok-url>/github-webhook/`
- Docker Hub token is stored in Jenkins credentials (ID `dockerhub`)

## Pipeline stages
Docker Info, Build, Test with Docker, Test with Compose, Deploy, Push Image, Health Check.
A failing test fails the build and skips Deploy. Test containers are removed after every run.