# Host-Only VM Golden-Image & Ephemeral Container Isolation Lab

Reproducible host-isolation guardrails for security analysis VMs and zero-privilege containers.

- `pf/macos_lab_isolation.pf.conf`: macOS `pf` anchor blocking VM bridge egress to RFC1918 home/office LANs.
- `scripts/verify_golden_image.py`: SHA-256 VM snapshot manifest generator and drift verifier.
- `scripts/detonate_ephemeral_container.sh`: Read-only, capability-dropped, network-isolated Docker execution wrapper.
