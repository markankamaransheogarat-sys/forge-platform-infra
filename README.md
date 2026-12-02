# Forge Platform Infra (`forge-platform-infra`)

**Production Infrastructure-as-Code, Kubernetes / Rancher Fleet GitOps, Ansible Configuration Management, Nginx Edge Routing, AWS Terraform, and Jenkins/Bamboo CI/CD.**

Deploys and operates a full multi-service platform (`beam-pulse`, `aegis-llm-gateway`, `optiforge`, PostgreSQL 16, and MySQL 8.0) across AWS EKS and on-prem K3s / Rancher RKE2 clusters.

---

## Stack Coverage

| Layer | Implementation | Path |
|---|---|---|
| **AWS Cloud (Terraform)** | VPC (public/private subnets, IGW, NAT), least-privilege SGs, IAM IRSA roles, KMS/AES256 S3 backups with Glacier lifecycle, private RDS (PostgreSQL 16 + MySQL 8.0), EKS cluster | [`terraform-aws/`](terraform-aws/main.tf) |
| **Linux & Config Mgmt (Ansible)** | `linux_hardening` (sysctl, ulimit, SSH hardening), `docker_engine` (BuildKit, log rotation, live-restore), `nginx_edge` (`nginx -t` pre-reload guard), `rancher_k3s` bootstrap | [`ansible/`](ansible/site.yml) |
| **Kubernetes & Helm** | Deployments (`beam-pulse`, `aegis-gateway`), StatefulSets (`forge-postgres`, `forge-mysql` with binlog/InnoDB tuning), Nginx Ingress (SSE `proxy-buffering: off`), HPA, PDB, NetworkPolicy | [`helm/forge-platform/`](helm/forge-platform/Chart.yaml) |
| **Cluster Mgmt (Rancher)** | Multi-cluster GitOps via Rancher Fleet (`staging-k3s` & `prod-eks-rancher`) + CIS-hardened RKE2 control-plane config with etcd snapshots | [`rancher/`](rancher/fleet.yaml) |
| **Web Server (Nginx)** | JSON analytics access logs, `limit_req_zone` / `limit_conn_zone`, SSE zero-buffering proxy, WebSocket upgrade, `stub_status` exporter endpoint | [`nginx/`](nginx/nginx.conf) |
| **CI/CD (Jenkins & Bamboo)** | Declarative `Jenkinsfile` (parallel lint/checks, Trivy scan, Helm staging/prod gate), Groovy Shared Library (`forgeDeploy`), Atlassian Bamboo YAML Specs, GitHub Actions CI | [`jenkins/`](jenkins/Jenkinsfile) · [`bamboo-specs/`](bamboo-specs/bamboo.yml) |

---

## Validation

```bash
python3 tests/validate_infra.py
terraform -chdir=terraform-aws fmt -check -recursive
ansible-playbook --syntax-check -i ansible/inventory/hosts.yml ansible/site.yml
helm lint helm/forge-platform
```
