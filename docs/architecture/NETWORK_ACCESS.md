# Network, DNS, TLS and student access

## Preferred boundary
- Four student VMs + teacher VM on isolated training networks.
- Secure client access (Ambient IT VPN or bastion, managed tunnel or equivalent); distinct learner accounts and sudo inside assigned VM only.
- DNS and outbound HTTPS/Git/registries/packages are required.
- Kubernetes API `6443` kept internal/tunneled; avoid direct public exposure.
- App UI via `kubectl port-forward`, SSH tunnel or controlled ingress; a public domain is **not required for every exercise**.
- Confirm access from typical corporate student workstations before the session.

## Ports and purpose
- SSH 22 only through approved secure access.
- HTTPS outbound 443 for registry/git/package/image download.
- DNS 53 via approved resolver.
- Cluster internal service/pod networking: test CIDR collision and connectivity.
- Argo CD, Prometheus, Grafana: teach using port-forward or tunnel unless public ingress is required for a justified learning objective.

## Harbor / private registry [OPTIONAL]
- Official syllabus mentions public vs private image registries, but **does not require Harbor** nor `imagePullSecrets` by name.
- Do not depend on production Harbor, external HAProxy or production DNS/TLS.
- `imagePullSecrets` handles pull credentials; TLS provides trusted secure transport. One does not replace the other.
- If choosing a registry demo, use a separate HTTPS test registry with trusted certificate and least-privilege test account, then validate from container runtime—not just a browser.
- Default fil-rouge uses public images and no user-accessible production secrets.

## Verification before class
1. SSH from student-like workstation through approved route.
2. sudo on assigned VM without access to neighbor or production.
3. DNS resolution and HTTPS download.
4. Pull OCI image.
5. Cluster network and `kubectl port-forward` demo.
6. Snapshot/restore without losing machine access.
7. No blocked corporate proxy or certificate trust mismatch.

The 2026-11-23 response "no restrictions expected" is **not a network test PASS**.
