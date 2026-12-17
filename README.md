# DevOps learning roadmap

This repository is the practical lab for learning DevOps from the foundations up. The goal is not to rush through tools; it is to be able to explain what each layer does, operate it, diagnose failures, and make changes safely.

## The practice app

The project is a tiny addition calculator served by Python's standard library. Open the page, enter two numbers, and press **Add**; for example, `1 + 1 = 2`. It has a colorful page, needs no Python packages, and includes a `/health` endpoint for deployment and monitoring exercises.

## Run it locally

```powershell
python app.py
```

Open <http://localhost:8000>. Try the calculator, then check <http://localhost:8000/health>. Stop the server with `Ctrl+C`.

## Lab stack

We will use the calculator as the workload, then practise with:

- Git and GitLab for version control and collaboration
- Linux command line, processes, permissions, services, and logs
- HTTP, DNS, ports, routing, and basic network troubleshooting
- Docker and Docker Compose for packaging and local environments
- GitLab CI for repeatable checks and image builds
- Ansible for configuration and deployment
- Semaphore for operating Ansible jobs through a UI
- Nginx as a reverse proxy
- Monitoring, alerting concepts, and incident troubleshooting

We will add Terraform and a cloud platform only after the local foundations are reliable. That keeps early practice safe and makes the infrastructure concepts understandable before adding cloud cost and complexity.

## How to use this roadmap

Each phase has a practical result and a readiness gate. Work through the labs yourself, keep notes on commands and mistakes, and repeat a lab from a clean state before calling it complete. Move on when you can explain the result and diagnose the likely failure modes without following a recipe line by line.

All deployment exercises must use this local project, a disposable VM/container, or explicitly approved sandbox infrastructure. Do not target company or client systems.

## Phase 0 — Orientation and safe workflow

**Learn:** what DevOps is responsible for across the software delivery lifecycle; environments; source control; change review; secrets; backups; least privilege; and how to distinguish development, test, and production.

**Practise:** inspect this repository, explain what each existing file does, make a small change on a branch, review the diff, and commit it. Learn to check status, history, and undo an uncommitted change safely.

**Ready when:** you can describe the path from a code change to a running service, identify where configuration and credentials belong, and recover a mistaken local edit using Git.

## Phase 1 — Linux and command-line foundations

**Learn:** filesystem paths, users and groups, permissions, processes, signals, environment variables, pipes and redirection, package management, services, and system logs. Practise in a disposable Linux VM or container; the host is Windows.

**Practise:** navigate and inspect files; create a non-root user; run the app as a process; find its PID; stop and restart it; inspect output and logs; and diagnose a permission or port conflict.

**Ready when:** you can find a running process, explain which user runs it, locate its logs, and resolve a deliberately introduced permission or process problem.

## Phase 2 — Git, shell, YAML, and repeatability

**Learn:** branches, commits, diffs, merges, conflict resolution, shell basics, exit codes, quoting, and YAML structure. Understand that automation should be repeatable and report failure with a nonzero exit code.

**Practise:** change the app and its configuration in small commits; create and resolve a merge conflict; write a small shell script to start/check the app; and inspect the YAML in the CI and Compose files.

**Ready when:** you can read a diff before committing, recover from a simple conflict, and explain why a script or pipeline step succeeded or failed.

## Phase 3 — HTTP and networking

**Learn:** client/server requests, HTTP methods and status codes, DNS, IP addresses, localhost, ports, listening sockets, firewalls, and the difference between a process port and a published container port.

**Practise:** use a browser and command-line HTTP client to check `/` and `/health`; inspect which address and port the app listens on; cause and diagnose a port collision; and follow a request from host port 8001 to container port 8000.

**Ready when:** given a failed URL, you can check name resolution, reachability, listening process, port mapping, application response, and logs in a sensible order.

## Phase 4 — Run and operate the app locally

**Learn:** application startup, request handling, health checks, logs, graceful shutdown, and configuration. Read `app.py` and trace a request through it.

**Practise:** run `python app.py`; use the calculator; check the health endpoint; observe request logs; stop the server; and diagnose a syntax error and a port already in use.

**Ready when:** you can start, verify, stop, and troubleshoot the service, and explain what its health endpoint does and does not prove.

## Phase 5 — Docker and Compose

**Learn:** images, containers, layers, build context, Dockerfile instructions, tags, registries, volumes, networks, port publishing, non-root execution, health checks, and container logs. Understand the difference between building an image and running a container.

**Practise:** build and run this app using the current Dockerfile; inspect its user, ports, health, and logs; stop and remove it; then run it with Compose. Introduce a bad build or wrong port mapping and diagnose it.

**Ready when:** starting from a clean state, you can build, run, inspect, and clean up the service, explain host-to-container port mapping, and distinguish an unhealthy app from a stopped container.

## Phase 6 — Testing and GitLab CI

**Learn:** pipeline, stage, job, runner, artifacts, variables, and exit status. A pipeline runs on a runner; it is not magic and it does not deploy unless configured to do so.

**Practise:** keep the existing syntax check, add meaningful automated tests for the app, and configure CI to run them. Then add an image build and inspect the job output. Keep secrets out of the repository and use protected/masked CI variables only when a later lab needs credentials.

**Ready when:** you can explain where a job runs, reproduce its commands locally, make a failing change that CI catches, and trace a failed pipeline to the relevant log line.

## Phase 7 — NGINX and service architecture

**Learn:** reverse proxying, upstreams, request headers, TLS concepts, timeouts, and how a proxy changes the request path. Understand that TLS certificates and public exposure are separate concerns from running NGINX locally.

**Practise:** put NGINX in front of the app using Compose; route normal and health requests; inspect both services' logs; and diagnose an incorrect upstream name, port, or route.

**Ready when:** you can trace a request through NGINX to the app and distinguish proxy errors from application errors.

## Phase 8 — Ansible configuration and deployment

**Learn:** inventory, ad-hoc commands, playbooks, modules, variables, templates, handlers, privilege escalation, idempotence, and check mode. Understand why repeatable desired state is safer than a list of manual server changes.

**Practise:** use a disposable Linux target; create an inventory and playbook to install/configure the required runtime or container engine, deploy the app, and verify health. Run the playbook twice and compare results; use check mode where supported.

**Ready when:** the playbook converges on a clean target, a second run makes no unnecessary changes, and you can explain how inventory, variables, and privilege escalation affect the result.

## Phase 9 — Semaphore operations

**Learn:** how Semaphore stores projects, inventories, credentials, and job templates, and how its job history helps operations. Keep credentials scoped and avoid putting secrets in playbooks or Git.

**Practise:** run the known-good Ansible deployment through Semaphore against the disposable target; inspect output; make a controlled failure and identify it; then restore a successful run.

**Ready when:** you can explain which repository revision, inventory, credentials, and template a run used and safely rerun or troubleshoot the job.

## Phase 10 — Observability and incident practice

**Learn:** logs, metrics, traces, service-level indicators, alert thresholds, symptom versus cause, and incident notes. Start with the signals already available before adding monitoring products.

**Practise:** define a small service checklist; monitor health and response; inspect application, proxy, container, and deployment logs; inject failures such as stopping the app or breaking an upstream; record detection, diagnosis, recovery, and prevention.

**Ready when:** you can use evidence from multiple layers to isolate a fault, restore service, and write a concise incident summary with a follow-up action.

## Phase 11 — Security and reliability foundations

**Learn:** least privilege, patching, dependency and image updates, secret handling, input validation, backups, recovery objectives, resource limits, and supply-chain basics.

**Practise:** review the Docker image and CI configuration for unnecessary privileges or leaked secrets; run the app as a non-root user; document an update process; and rehearse restoring the app from source and configuration.

**Ready when:** you can identify the main risks in this lab, explain the protections in place, and recover the service from a clean environment without relying on undocumented state.

## Phase 12 — Infrastructure as code and cloud (later)

After the earlier readiness gates, add Terraform and one cloud provider through a disposable, budget-limited sandbox. Learn plans, state, providers, variables, outputs, remote state, access controls, and teardown. Keep cloud credentials outside Git, set budget alerts, and destroy lab resources after each exercise.

**Ready when:** you can review a plan before applying it, explain where state is stored and protected, recreate a small environment, and tear it down while confirming resources are gone.

## Definition of solid practical knowledge

The roadmap is complete when you can take a small change from Git through automated checks to a repeatable deployment; explain each component and its failure modes; diagnose an outage from observable evidence; protect credentials and limit access; and recreate or remove the lab reliably. Keep a short runbook and troubleshooting notes as evidence of what you learned.

## Current project files

- `app.py` — tiny Python HTTP service and addition calculator, with home and health endpoints
- `Dockerfile` — container image definition
- `compose.yaml` — local multi-service orchestration starting point
- `.gitlab-ci.yml` — initial syntax-check pipeline

## Learning resources

Use one main resource per phase, then practise the same concepts in this repository. Official documentation is the reference; courses can give you structure and guided labs. Resource pricing and access can change, so check the linked provider page before paying.

| Roadmap phase | Start here (free) | Optional structured or paid resource |
|---|---|---|
| 0. Orientation and workflow | [Pro Git book](https://git-scm.com/book/en/v2) — read the early chapters on repositories, recording changes, branches, and remotes. | [GitLab University](https://university.gitlab.com/pages/getting-started) — free, self-paced GitLab learning paths. |
| 1. Linux and command line | [Linux Foundation: Introduction to Linux](https://training.linuxfoundation.org/courses/introduction-to-linux/) — free foundation course. Use a disposable Linux VM/container for the command practice. | KodeKloud subscription includes guided courses and hands-on labs; see [current plans](https://kodekloud.com/pricing). |
| 2. Git, shell, YAML | [Pro Git](https://git-scm.com/book/en/v2) and the [GitLab CI YAML reference](https://docs.gitlab.com/ci/yaml/). Practise by changing this repository. | GitLab University has free, self-paced Git and CI fundamentals learning paths. |
| 3. HTTP and networking | [MDN: An overview of HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Overview) and [Cloudflare Learning Center: What is DNS?](https://www.cloudflare.com/learning/dns/what-is-dns/). Apply each idea with the app's health endpoint and local ports. | KodeKloud subscription has guided DevOps courses and labs; review the catalogue and plans before subscribing. |
| 4. Run the app locally | The `app.py` source in this repository, plus the Python [http.server documentation](https://docs.python.org/3/library/http.server.html). | No paid course needed for this phase; the aim is to understand this small service by reading and operating it. |
| 5. Docker and Compose | [Docker Get Started](https://docs.docker.com/get-started/) and [Docker Compose quickstart](https://docs.docker.com/compose/gettingstarted/). | KodeKloud offers Docker courses with guided labs through its subscription plans. Docker also provides [Play with Docker](https://www.docker.com/play-with-docker/) for browser-based practice. |
| 6. GitLab CI | [GitLab CI/CD documentation](https://docs.gitlab.com/ci/) and [GitLab University CI Fundamentals](https://university.gitlab.com/pages/getting-started) (free, self-paced). | [GitLab instructor-led CI/CD training](https://university.gitlab.com/courses/gitlab-cicd) is a paid option. Certification exams are separate; take one only if it supports a concrete career goal. |
| 7. NGINX | [NGINX Beginner's Guide](https://nginx.org/en/docs/beginners_guide.html), including its reverse proxy section. | KodeKloud's wider DevOps subscription may cover NGINX in context; check the current course catalogue before purchasing. |
| 8. Ansible | [Ansible getting started guide](https://docs.ansible.com/projects/ansible-core/devel/getting_started/get_started_ansible.html) and the [Ansible playbook guide](https://docs.ansible.com/projects/ansible/latest/playbook_guide/index.html). | KodeKloud offers guided Ansible courses and labs in its subscription; use the official docs as the reference while doing the project deployment lab. |
| 9. Semaphore | [Semaphore UI documentation](https://semaphoreui.com/docs) and [getting started](https://semaphoreui.com/docs/getting-started). | No separate paid course is necessary for this tool; learn it by running the Ansible playbook you already understand. |
| 10. Observability and incidents | [Google SRE book: Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) — a free, useful introduction to monitoring signals and alerting. | A broad paid subscription is optional; prioritize practising fault injection, diagnosis, and incident notes in our local lab. |
| 11. Security and reliability | [OWASP Top 10](https://owasp.org/www-project-top-ten/) for application risks, alongside the security sections of Docker, GitLab, and Ansible documentation. | Choose focused training only after identifying a gap; avoid buying a certification course before the core labs are complete. |
| 12. Terraform and cloud (later) | [HashiCorp Terraform tutorials](https://developer.hashicorp.com/terraform/tutorials) — guided command-line exercises. Start with local concepts before creating cloud resources. | KodeKloud offers Terraform/cloud learning paths. Any cloud exercises need a budget limit, billing alert, and teardown check. |

### Paid learning recommendation

We can complete the first foundations with free official material and our own project labs. If you want more structure and a lot of guided practice, a short KodeKloud subscription is the closest match to this hands-on roadmap; subscribe only when you are ready to use its labs regularly, and review the live plan and cancellation terms first. GitLab's instructor-led course is a more focused paid option for the CI phase. Neither a subscription nor a certificate replaces building, breaking, and recovering the project yourself.
