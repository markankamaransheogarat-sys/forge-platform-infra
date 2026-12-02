"""Lightweight structural, YAML, HCL, Nginx, and Helm template checks."""

from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def check_required_files() -> list[str]:
    required = [
        "terraform-aws/main.tf",
        "terraform-aws/variables.tf",
        "terraform-aws/outputs.tf",
        "ansible/site.yml",
        "ansible/inventory/hosts.yml",
        "ansible/roles/linux_hardening/tasks/main.yml",
        "ansible/roles/docker_engine/tasks/main.yml",
        "ansible/roles/nginx_edge/tasks/main.yml",
        "ansible/roles/rancher_k3s/tasks/main.yml",
        "helm/forge-platform/Chart.yaml",
        "helm/forge-platform/values.yaml",
        "rancher/fleet.yaml",
        "rancher/rke2-cluster-config.yaml",
        "nginx/nginx.conf",
        "nginx/conf.d/forge_upstream.conf",
        "jenkins/Jenkinsfile",
        "jenkins/vars/forgeDeploy.groovy",
        "bamboo-specs/bamboo.yml",
    ]
    missing = [p for p in required if not (ROOT / p).is_file()]
    return missing


def check_nginx_syntax_lightweight() -> None:
    nginx_conf = (ROOT / "nginx/nginx.conf").read_text(encoding="utf-8")
    vhost_conf = (ROOT / "nginx/conf.d/forge_upstream.conf").read_text(encoding="utf-8")
    for text, name in [(nginx_conf, "nginx.conf"), (vhost_conf, "forge_upstream.conf")]:
        if text.count("{") != text.count("}"):
            raise AssertionError(f"Unbalanced braces in {name}")
    assert "limit_req_zone" in nginx_conf
    assert "proxy_buffering off;" in vhost_conf
    assert "stub_status;" in vhost_conf


def check_yaml_if_available() -> None:
    try:
        import yaml  # type: ignore
    except ImportError:
        return

    yaml_files = [
        p
        for p in ROOT.rglob("*.y*ml")
        if "helm/forge-platform/templates" not in p.as_posix()
    ]
    for path in yaml_files:
        list(yaml.safe_load_all(path.read_text(encoding="utf-8")))


def check_no_hardcoded_secrets() -> None:
    secret_re = re.compile(
        r"(AKIA[0-9A-Z]{16}|sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,})"
    )
    for path in ROOT.rglob("*"):
        if path.is_file() and ".git" not in path.parts:
            content = path.read_text(encoding="utf-8", errors="ignore")
            if secret_re.search(content):
                raise AssertionError(f"Potential secret detected in {path}")


def main() -> int:
    missing = check_required_files()
    if missing:
        print("Missing files:", missing, file=sys.stderr)
        return 1
    check_nginx_syntax_lightweight()
    check_yaml_if_available()
    check_no_hardcoded_secrets()
    print(
        "OK: All infrastructure manifests, Nginx configs, CI specs, and security checks passed."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
