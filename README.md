# Self-Healing Infrastructure using Prometheus, Alertmanager, Ansible & Docker

## Project Overview

This project demonstrates a self-healing infrastructure system that automatically detects NGINX application failures and recovers the service without manual intervention.

Prometheus monitors application availability using Blackbox Exporter. When NGINX becomes unavailable, Alertmanager sends an alert to a Flask webhook. The webhook triggers an Ansible playbook that automatically restarts the failed Docker container.

## Architecture

```text
             NGINX Container
                    |
                    v
             Blackbox Exporter
                    |
                    v
               Prometheus
                    |
                    v
              Alertmanager
                    |
                    v
              Flask Webhook
                    |
                    v
                 Ansible
                    |
                    v
            Restart NGINX
                    |
                    v
             Service Restored
```

## Technologies Used

- Docker and Docker Compose
- Prometheus
- Alertmanager
- Blackbox Exporter
- Node Exporter
- Ansible
- Python and Flask
- NGINX
- Linux (Ubuntu / WSL)

## Project Features

- Automated application health monitoring
- Failure detection using Blackbox Exporter
- Prometheus alert rules
- Alert notifications through Alertmanager
- Flask webhook integration
- Automated recovery using Ansible
- Docker container restart without manual intervention

## Project Setup

Clone the repository:

```bash
git clone https://github.com/apurva-patidar/self-healing-infrastructure.git
cd self-healing-infrastructure
```

Start all services:

```bash
docker compose up -d
```

Check running containers:

```bash
docker compose ps
```

## Access Services

| Service | URL |
|---|---|
| NGINX | http://localhost:8085 |
| Prometheus | http://localhost:9090 |
| Alertmanager | http://localhost:9093 |
| Blackbox Exporter | http://localhost:9115 |
| Node Exporter | http://localhost:9100/metrics |

## Failure Simulation and Recovery

Stop the NGINX container:

```bash
docker stop self-healing-nginx
```

Prometheus detects the failure through Blackbox Exporter.

Alertmanager sends the notification to the Flask webhook, which executes the Ansible recovery playbook.

Verify automatic recovery:

```bash
docker ps --filter name=self-healing-nginx
```

The NGINX container should automatically return to the running state.

## Screenshots

### NGINX Application
![NGINX Running](screenshots/nginx-running.png)

### Prometheus Monitoring
![Prometheus Monitoring](screenshots/prometheus-monitoring.png)

### Alertmanager Dashboard
![Alertmanager](screenshots/alertmanager.png)

### Ansible Automatic Recovery
![Ansible Recovery](screenshots/ansible-recovery.png)

## Learning Outcomes

- Understanding infrastructure monitoring
- Configuring Prometheus alert rules
- Integrating Alertmanager with webhooks
- Automating infrastructure recovery using Ansible
- Managing multi-container applications using Docker Compose

## Author

**Apurva Patidar**

GitHub: https://github.com/apurva-patidar

LinkedIn: https://www.linkedin.com/in/apurvapatidar/
