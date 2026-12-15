# DevOps Practice App

A tiny Python web app that we will use to practise the tools from the company stack. It uses only Python's standard library, so there are no packages to install for the first step.

## Stage 1: run it locally

From this folder, run:

```powershell
python app.py
```

Open <http://localhost:8000> in a browser. The app also has a health endpoint at <http://localhost:8000/health>.

Stop the server with `Ctrl+C` in the terminal.

## Stage 2: run it in Docker

Build and start the container with Docker Desktop running:

```powershell
docker build -t devops-practice:local .
docker run --name devops-practice -d -p 127.0.0.1:8001:8000 devops-practice:local
```

Open <http://localhost:8001>. Check status and logs with `docker ps`, `docker inspect --format='{{.State.Health.Status}}' devops-practice`, and `docker logs devops-practice`.

The app port is bound to this computer only. `compose.yaml` describes the same service so it can be managed with Docker Compose in the next exercise.

## Stage 3: first GitLab CI pipeline

The `.gitlab-ci.yml` file defines one automated check. A GitLab Runner runs the commands in this job; our practice runner uses the Python installation on this Windows computer to check that `app.py` has valid syntax.

`stages` names the pipeline phases. `python_syntax` is the job name, and `script` lists the commands the runner executes. This first pipeline checks syntax; it does not deploy anything. A shell runner runs commands directly on its host, so it does not use a Docker `image` setting.

## Planned stages

1. Run and understand the app locally.
2. Package it with Docker and Docker Compose.
3. Add a GitLab CI pipeline to check and build it.
4. Use Ansible playbooks to configure a disposable local Linux target and deploy the app.
5. Put Nginx in front of the app.
6. Run playbooks through Semaphore.
7. Add basic monitoring and practise troubleshooting.

All deployment practice should use local or disposable resources. Do not point the exercises at company or client servers.
