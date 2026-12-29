# VPS Operations & Self-Hosted Mail

Use this for one or a few Linux servers run by a small team, and for a domain's own mail server. Containers and CI are in `container-pipeline-hardening.md`; releases and restore drills in `release-dr-observability.md`; routing and VPN in `../../maxilun-network/SKILL.md`.

---

## 1. Look Before Changing

Confirm which machine you are on and whether it is production. Record OS and version, running services, listening ports, firewall rules, disk and inode use, certificates, and the last backup. Copy each file before editing it.

Commands differ between distributions and releases; check the installed version.

## 2. Do Not Lock Yourself Out

1. Keep the current SSH session open.
2. Allow the SSH port in the firewall **before** enabling it.
3. Validate with `sshd -t`, then reload.
4. Open a second session with the new settings.
5. Only then close the first, and only then disable password or root login.

Know the provider's console access before touching firewall or network settings.

## 3. Running a Service

- A dedicated non-root user, an explicit working directory, a restart policy with a delay, and secrets in a file readable by that user only.
- Validate, then reload: `nginx -t`, `caddy validate`, `systemd-analyze verify`.
- Behind a proxy, set forwarded headers, body size, timeouts, and WebSocket or streaming support. Trust forwarded headers only from the proxy.
- Bind databases, admin panels, and model servers to loopback or a private network. Docker's published ports can bypass `ufw`; publish on `127.0.0.1`.
- Watch disk, inodes, memory, certificate expiry, log rotation, and backup age. Each alert has an owner and an action.
- Keep a backup off the host. It counts after a restore has been tested.

Upgrading the distribution, rebooting a shared host, moving volumes, or deleting data needs separate approval.

## 4. Mail: Decide First

Running mail is continuing work: reputation, abuse, updates, and blocked delivery. For a few mailboxes, compare a hosted service honestly.

Before installing, confirm: a static IP, control of its reverse DNS, outbound port 25 allowed by the provider, the IP's reputation on public blocklists, and enough memory for the chosen stack. If port 25 or reverse DNS is unavailable, stop or use a relay.

Use one maintained stack (mailcow, docker-mailserver, or Postfix with Dovecot) and its own documentation. Do not put a second stack on the same ports.

## 5. Mail DNS

| Record | Rule |
|---|---|
| A / AAAA | Mail hostname to the server. Add AAAA only if IPv6 also has reverse DNS |
| PTR | IP to the same hostname, and that hostname back to the IP. Set by the IP's owner |
| MX | Points to a hostname, never to an IP or a CNAME |
| SPF | Exactly one TXT record per domain, at most 10 DNS lookups, listing every legitimate sender |
| DKIM | One selector per sending system; keep the old key published while rotating |
| DMARC | Start at `p=none` with reports. Tighten after every real sender passes with alignment |

Inventory existing senders first: website forms, invoicing, newsletters, and school or office applications. Missing one means its mail is rejected later.

## 6. Mail Security

- Not an open relay: refuse to send for unauthenticated outsiders. Test this from outside the network.
- Users submit on 465 or 587 with TLS and authentication; port 25 is for servers.
- Rate-limit each account, so one stolen password cannot ruin the IP's reputation.
- Filter spam and malware, set quotas, and protect webmail and the admin panel.
- Back up mailboxes, configuration, and DKIM keys, encrypted, and test the restore.

## 7. Diagnosis & Proof

Follow one message: client log, queue, remote server's answer, then received headers (`spf=`, `dkim=`, `dmarc=`). "250 OK" means the other server accepted it, not that it reached the inbox.

Verify DNS from an outside resolver, TLS on each port, relay refusal, login, and one message in each direction. Sending a test message needs an agreed recipient. Report the hosts and records actually changed, how to revert them, and what remains untested.
