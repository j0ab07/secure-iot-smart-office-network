# Secure IoT Smart Office Network (Cisco Packet Tracer)

Case study of a simulated smart office: an IoT home-office zone, a branch office and an HQ site, joined over a simulated ISP. I assessed the risks first, then configured controls for each one and captured evidence from the running simulation.

Individual coursework for a final-year Security Architectures module at the University of Derby (2026). The scenario was set by the module. The site names are real campuses, but the network is fictional.

![Topology](screenshots/01_topology.png)

## Risks and controls

| Risk (likelihood x severity) | Control | Evidence |
|---|---|---|
| T1 Device hijacking (20) | ASA access lists, WPA2-PSK (AES), port security | [branch ACL](screenshots/08_acl_branch.png), [HQ ACL](screenshots/09_acl_hq.png) |
| T3 Command interception (12) | IPsec tunnel between routers, HTTPS to the IoT server | [IKE](screenshots/10a_vpn_isakmp.png), [IPsec](screenshots/10b_vpn_ipsec.png), [policy](screenshots/10c_vpn_policy.png), [login page](screenshots/15_tls_regserver.png) |
| T5 Eavesdropping (12) | IPsec, WPA2 (AES), HTTPS | [packet trace, port 443](screenshots/06_pdu_trace.png) |
| T4 Physical access (10) | Port security: 2 MACs per port, restrict mode | [baseline](screenshots/12a_port_security_clean.png), [25 violations](screenshots/12b_port_security_violations.png) |
| T2 Unpatched firmware (9) | IOS IPS, ASA protocol inspection | [IPS](screenshots/13_ips.png), [inspection](screenshots/11_inspection.png) |

`risk-analysis/risk_matrix.py` draws the risk matrix:

![Risk matrix](risk-analysis/risk_matrix.png)

```bash
cd risk-analysis
pip install -r requirements.txt
python risk_matrix.py
```

## What the evidence shows

- The IPsec tunnel is up (`QM_IDLE`, `ACTIVE`), with 17 packets encapsulated and 17 decapsulated using AES-256 with SHA-1 HMAC.
- Port security recorded 25 violations on a test port without shutting it down.
- The branch tablet lists 10 home-office and 3 branch devices over HTTPS ([list](screenshots/05_branch_remote_device_list.png)) and opens their controls ([controls](screenshots/07_actions_part1.png)).
- The backup server reaches the IoT server: 3 of 4 pings answered, the first timed out ([ping](screenshots/16_dmz_reach.png)).

## Limitations, and what I would change

- **The outside access lists are too open.** After the anti-spoofing, Telnet and SSH denies, they end in `permit tcp any any` and `permit udp any any`. An ASA already allows return traffic for inside connections, so these lines should be removed and replaced with named services only.
- **The VPN protects only 172.16.1.0/24 to 172.16.40.0/24.** IoT control traffic goes to the registration server over HTTPS, not through the tunnel.
- SHA-1 and Diffie-Hellman group 5 are dated. Use SHA-256 or better and group 14 or higher on real equipment.
- IOS IPS had one active signature, so it shows the configuration, not real detection coverage.
- Wi-Fi uses one shared key per site. 802.1X would give each device its own identity.
- Everything here is a simulation. Nothing was tested on physical devices.

## Not included

The Wi-Fi settings screenshots are left out because they show the Wi-Fi key. The `.pkt` file is left out because the lab's Wi-Fi and VPN keys are part of its saved configuration. If you rebuild the lab, choose your own keys and device passwords.

This README was written with AI assistance from my original report and screenshots.
