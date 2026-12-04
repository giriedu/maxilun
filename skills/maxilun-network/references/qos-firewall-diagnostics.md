# QoS Bufferbloat Control, RouterOS v7 Cake, nftables & Diagnostic Ladders

Advanced network engineering standards for deterministic traffic prioritization without FastTrack bypass bugs, atomic Linux firewalling, BGP/OSPF prefix hygiene, and packet-level root-cause isolation.

---

## 1. MikroTik RouterOS v7 Queue Tree vs FastTrack Conflict

**Critical Trap**: Enabling RouterOS `action=fasttrack-connection` in `/ip/firewall/filter` bypasses Simple Queues and Queue Tree Mangle rules for fasttracked flows (`cpu` stays low, but QoS/bandwidth caps silently stop working!).

1. **Exempt QoS Traffic or Drop FastTrack on Shaped Interfaces**:
   - Either add explicit `connection-mark=no-mark` / non-shaped subnet matchers on the FastTrack rule, or disable FastTrack entirely on WAN routers enforcing strict per-subscriber Cake/FQ-CoDel/PCQ fairness.
2. **RouterOS v7 Cake / FQ-CoDel Bufferbloat Shaping**:
   ```routeros
   /queue type add name=cake-wan kind=cake cake-diffserv=diffserv4 cake-nat=yes cake-ack-filter=yes
   /queue simple add name=wan-shaper target=ether1-wan max-limit=180M/90M queue=cake-wan/cake-wan
   ```
   Always shape ~`5–8%` below measured ISP sync rate (`max-limit`) so queues stay inside router RAM rather than bloated ONT/modem buffers.

---

## 2. Linux `nftables` Atomic Stateful Firewall Baseline

Manage IPv4/IPv6 in one atomic `inet` family table so rule updates swap cleanly via `nft -f` with zero race gaps:

```nft
flush ruleset
table inet edge_filter {
  chain input {
    type filter hook input priority filter; policy drop;
    iif "lo" accept
    ct state established,related accept
    ct state invalid drop
    ip protocol icmp limit rate 10/second accept
    ip6 nexthdr icmpv6 limit rate 10/second accept
    tcp dport { 22, 443 } ct state new limit rate 30/minute accept
  }
  chain forward {
    type filter hook forward priority filter; policy drop;
    ct state established,related accept
    ct state invalid drop
  }
}
```

---

## 3. Routing Protocol Safety (OSPF/BGP) & BFD Fast Failover

- Reject bogon/RFC1918 leaks and excessively specific prefixes (`> /24` IPv4, `> /48` IPv6) on external BGP peers using explicit prefix-lists and RPKI ROA validation.
- Enable BFD (`min-tx=200ms min-rx=200ms multiplier=3`) alongside OSPF/BGP on multi-WAN links rather than waiting 30–40s for default dead timers.

---

## 4. Packet-Level Fault Diagnostic Ladder

Verify link health layer-by-layer before rewriting firewall rules:
1. **L1/L2 Physical & MTU**: Check NIC CRC drops / duplex (`ethtool -S`), VLAN tag membership (`/interface/bridge/vlan/print`), and Path MTU blackholes (`ping -M do -s 1472` -> adjust MSS clamp `1380–1420` on PPPoE/WireGuard).
2. **L3 Routing & Asymmetric Paths**: Run `ip route get <dst>` / `mtr -ezbw -c 30 <dst>` looking strictly at endpoint loss (ignoring transient intermediate hop ICMP rate-limiting).
3. **Conntrack & NAT State**: Inspect `/ip/firewall/connection` or `conntrack -S` for table exhaustion or stale UDP translations across failover cutovers.

