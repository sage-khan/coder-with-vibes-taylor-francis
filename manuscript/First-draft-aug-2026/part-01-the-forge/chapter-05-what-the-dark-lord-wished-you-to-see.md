# Chapter 5: You Saw Only What the Dark Lord Wished You to See

**Gist:**
- *HTTP, DNS, and ports are the minimum real mental model behind every website, API call, and remote connection you'll ever make.*
- *The OSI model's seven layers, and TCP versus UDP underneath them, are the map that turns "the network" from one vague word into seven specific, debuggable pieces.*
- *Key-based SSH, not passwords, is the correct default, and this chapter has you disable password login on a real box by hand.*
- *The same reach that makes remote access indispensable is what makes an over-permissioned key or agent dangerous, a tension Chapter 28 returns to at company scale.*

> "Perilous to us all are the devices of an art deeper than we possess ourselves." - Gandalf, J.R.R. Tolkien's The Two Towers

A Palantír, not the software company, but the one in Tolkien's world, lets you see and speak across enormous distances, and it is genuinely useful right up until the moment it's used by, or against, someone who doesn't fully understand what they're holding. Saruman uses one to coordinate (or in some cases control) at a distance and ends up compromised by something on the other end of the connection that he badly underestimated. That is a remarkably accurate description of what remote access to a machine actually is: enormously useful, and dangerous in direct proportion to how little you understand about what's actually happening on the wire.

### Talking to Distant Machines

Underneath every website, API call, and remote server connection you'll ever make is the same basic shape. Your machine, the client, sends a request to another machine, the server, over a network, and gets a response back. HTTP is the protocol most of that conversation happens in, a plain-text-ish exchange of a request (a method like GET or POST, a path, some headers) and a response (a status code, headers, a body). DNS is the phone book that turns a domain name you can remember into the numeric IP address the network actually routes traffic to. And a port is simply a number, appended to that address, that tells the receiving machine which specific service on it should handle the incoming connection, port 80 for plain HTTP, port 443 for HTTPS, port 22, which matters most for this chapter, for SSH.

HTTP, DNS, and a port number are three specific pieces of a much larger, deliberately layered picture, and it's worth seeing the whole stack once rather than only ever meeting individual pieces of it by name as they happen to come up. The OSI model splits "the network" into seven distinct layers, each one solving a genuinely different problem and handing its result up (or down) to the layer next to it, and knowing which layer a given tool or term actually lives at is what turns "the network is broken" from one vague sentence into a specific, checkable question.

**TABLE 5.1: The OSI Model**

| Layer | Function |
|---|---|
| 7. Application | What your actual program is saying (HTTP, DNS, SSH) |
| 6. Presentation | Formats, encrypts, or compresses the data so both ends agree on its shape (TLS, character encoding) |
| 5. Session | Opens, manages, and closes a conversation between two machines (session handling inside TLS and SSH) |
| 4. Transport | Gets data from one process to another, reliably or not; port numbers live here (TCP, UDP) |
| 3. Network | Routes a packet from one network to another; addressing (IP v4 and v6) |
| 2. Data Link | Moves a single frame across one physical link; hardware addressing (Ethernet, Wi-Fi 802.11, MAC address) |
| 1. Physical | The actual electrical, optical, or radio signal on the wire or in the air (Cat6 cable, fiber, radio) |

![](../figures/chapter-05/osi-model-stack.drawio.png)

**Figure 5-1: The OSI Model**

Layer 4, Transport, deserves a second look on its own, because the choice buried inside it, TCP or UDP, is one an AI agent will make silently and it genuinely changes how an application behaves under real network conditions. TCP is connection-oriented: it opens a handshake before sending anything, guarantees every piece of data arrives, arrives in order, and gets retransmitted automatically if it doesn't, at the cost of real overhead and latency, exactly the tradeoff that's correct for HTTP, SSH, and anything else where losing or reordering data silently would be worse than being a little slower. UDP is connectionless: no handshake, no delivery guarantee, no ordering guarantee, and dramatically less overhead as a direct result, which is exactly right for DNS lookups, video and voice calls, and online games, anywhere a dropped packet is better handled by the application itself (skip the frame, ask again) than by the network layer stalling everything to retransmit it. Neither protocol is simply better; they're the same speed-versus-reliability tradeoff this book keeps returning to, just implemented in the transport layer instead of a database or a caching strategy.

A short table of the ports you'll actually run into repeatedly is worth keeping close, the same way this chapter already named 80, 443, and 22 individually:

**TABLE 5.2: Common Ports and Protocols**

| Port / protocol | Purpose |
|---|---|
| 20/21, FTP | File transfer (largely legacy; SFTP over SSH is the modern default) |
| 22, SSH | Encrypted remote shell access, this chapter's own subject |
| 25, SMTP | Sending email between mail servers |
| 53, DNS | Domain name resolution |
| 80, HTTP | Unencrypted web traffic |
| 443, HTTPS | Encrypted web traffic (HTTP over TLS) |
| 3306, MySQL | Default MySQL/MariaDB database port |
| 5432, PostgreSQL | Default Postgres database port |
| 6379, Redis | Default Redis port |
| 27017, MongoDB | Default MongoDB port |

None of these need to be memorized so much as recognized on sight, the same driver-level fluency this book has argued for since Chapter 1: seeing `:5432` in a connection string and knowing, instantly, "that's talking to a Postgres database" without having to look it up is exactly the kind of small, compounding competence that makes a system stop feeling like a black box.

The "numeric IP address" DNS resolves to comes in one of two genuinely different shapes, and it's worth knowing both rather than treating "IP address" as a single, uniform concept. IPv4 addresses are the familiar four dotted numbers (`192.168.1.1`), drawn from a space of roughly 4.3 billion possible addresses that has been effectively exhausted for new public allocations for years now, which is a large part of why so much infrastructure sits behind NAT (network address translation) rather than every device having its own public address. IPv6 addresses are eight groups of hexadecimal digits separated by colons (`2001:0db8::1`), a space large enough that exhaustion isn't a realistic concern, and most current infrastructure runs both simultaneously, dual-stack, rather than having fully replaced one with the other. When a connection genuinely isn't working, the diagnostic sequence worth having memorized, rather than guessed at command by command, is to work outward from your own machine: `ping` confirms basic reachability, `traceroute` shows every network hop in between and where one might actually be failing, `ss -tulnp` shows exactly what's listening on which port on your own machine, and `dig` confirms whether DNS itself resolved correctly in the first place, a genuinely common root cause that gets misdiagnosed as "the server must be down" far more often than it should.

> **PIT STOP:** run `dig` against a domain you use every day and read the answer section out loud to yourself: which record type came back, what address it points at, and what the TTL is. Then run it again against `1.1.1.1` explicitly and check whether you get the same answer. If the two disagree, you have just watched caching happen.

SSH, the secure shell, is how you get an actual terminal session on a machine that isn't the one in front of you, encrypted end to end so that whoever might be watching the network in between sees nothing usable. Do this properly from the start, because the sloppy version of SSH is a genuinely common way real systems get compromised. Password authentication over SSH is the sloppy version: it works, and it is also guessable, phishable, and brute-forceable at scale by bots that never sleep. Key-based authentication is the correct version. You generate a key pair, a private key that never leaves your machine and a public key that gets placed on the server, and the server can verify you're really you by checking that you hold the matching private key, without a password ever crossing the network at all. Generate one with `ssh-keygen`, copy the public half to a server with `ssh-copy-id user@host`, and then disable password authentication on the server entirely once you've confirmed key-based login actually works, because a password option that still exists is a password option that will eventually get used, or attacked.

The practical version of this chapter is standing up a remote box you actually control and connecting to it the right way: provision a small virtual machine from any provider, generate a key pair if you haven't already, get your public key onto the server, confirm you can log in with the key and not a password, and then disable password authentication in `/etc/ssh/sshd_config` and restart the SSH service. Do this once, by hand, and the version of this same task an AI agent does for you in a later chapter stops being a black box, because you already know exactly what "configure SSH access" is supposed to mean underneath the sentence.

> "They see only their own shadows, or the shadows of one another, which the fire throws on the opposite wall of the cave." - Plato, The Republic, Book VII, the Allegory of the Cave

A VPN extends the same trust problem to an entire network rather than a single machine, and it's worth being precise about what problem each option actually solves.

**TABLE 5.3: VPN and Mesh Networking Tools**

| Tool | Fit |
|---|---|
| OpenVPN | The standard, traditional open-source VPN: routes your traffic through an encrypted tunnel to a central server. Good for accessing a private network as though you were physically on it, though the central server is a single point of both trust and potential bottleneck |
| WireGuard | A newer, deliberately minimal protocol, a fraction of OpenVPN's code, doing the same fundamental job with less overhead and a much smaller attack surface. The right default for anyone standing up a VPN from scratch today |
| Tailscale | Builds on WireGuard to create a mesh, direct encrypted connections between your own devices and servers, coordinated by Tailscale but not funneled through it. Good for a small team or solo developer who wants their own devices to talk to each other securely, laptop, VPS, home machine, without hand-configuring a traditional VPN server |

For most of what this book's reader will actually need, "let my own devices talk to each other securely without exposing anything to the open internet," Tailscale is the fastest path from zero to working. Practical use for a small team - install Tailscale on your VPS and on your laptop, and the two show up in the same private network automatically, at which point you can SSH into your server using its Tailscale address rather than its public IP, closing off SSH from the open internet entirely while keeping it fully reachable to devices you've explicitly authorized.

Getting from a working server to something the public can actually visit involves a few more concrete steps worth naming plainly rather than treating as magic. Hosting means renting the actual server (or serverless capacity) your application runs on, which is exactly what the VPS you have been SSH-ing into for the last few pages already is. A domain name is purchased from a registrar (Namecheap, Cloudflare Registrar, and Porkbun are all standard choices), a yearly rental on a human-readable name rather than a purchase of it outright. Once purchased, you point that domain at your server by editing its DNS records at the registrar, typically an A record mapping the domain directly to your server's IP address, or a CNAME record pointing it at another domain name instead. Propagation, the delay before that change is visible everywhere on the internet, can take anywhere from minutes to about 48 hours, because DNS resolvers around the world cache old answers for a while rather than checking on every single request. Once DNS points correctly, a reverse proxy (nginx or Caddy are standard choices) running on your server accepts incoming traffic on ports 80 and 443 and forwards it to whatever internal port your actual application listens on, and this is also where a properly configured firewall (`ufw` on most distributions is the friendliest starting point) should explicitly allow only the ports you actually intend to expose, 80, 443, and your Tailscale or restricted SSH port, and deny everything else by default rather than the other way around. Basic DDoS protection at this scale usually means putting a service like Cloudflare in front of your domain, absorbing and filtering malicious traffic before it ever reaches your own small server, since a solo developer's VPS has no realistic way to absorb a serious volumetric attack on its own.

Everything in this chapter, DNS, firewalls, reverse proxies, a VPN mesh, SSH itself, is the actual substance of a discipline that has its own name once a team is running enough of it to need one: NetOps, short for network operations, the ongoing work of keeping a network's connectivity, routing, and access reliable and secure rather than treating it as something configured once at launch and never touched again. A NetOps team's job, at scale, is exactly what you just did by hand at the scale of one server: making sure the right traffic reaches the right place, the wrong traffic gets refused at the door, and a change to any of it is deliberate and auditable rather than a one-off fix nobody remembers making. Knowing the name doesn't change what you actually do differently as a solo developer, but it's worth recognizing on sight in a job posting or a team's org chart, because it tells you exactly which of this chapter's concerns that team owns.

Here is the double edged sword this chapter is named for, stated plainly rather than left implicit. The same remote access and visibility that make SSH indispensable are exactly what make a compromised key, an over-permissioned server, or an AI agent given more remote access than a task actually required so dangerous. A palantír in the wrong hands, or the right hands used carelessly, is a liability precisely because of how much it can see and reach. Chapter 28 picks this same tension back up at the scale of an entire infrastructure bill and an entire company's dependency on someone else's servers; for now, the version that matters is smaller and more immediate: never give a key, a credential, or an agent more reach than the specific task in front of it actually requires.

---

## DRILL

**Objective:** Stand up a remote Linux server and connect to it using key-based SSH authentication only, with password login disabled.

**Manual Drive:** Provision a small VPS from any provider. Generate an SSH key pair with `ssh-keygen`. Copy your public key to the server with `ssh-copy-id`, confirm you can log in without a password prompt, then edit `/etc/ssh/sshd_config` to set `PasswordAuthentication no`, restart the SSH service, and confirm password login is now genuinely refused.

**Verification:** Attempt to log in with a password (from a second terminal, before you disable anything, and again after) and confirm the behavior actually changed. Check the server's auth log to see what a successful key-based login looks like in the log entry.

**Auto Cruise:** Ask an AI agent to write the exact `sshd_config` changes and the commands to apply them safely, including a rollback step in case you get locked out. Compare its answer against what you did by hand, and specifically check whether it remembered to keep your existing session open until the new configuration was verified, a step it's easy to forget and expensive to forget on a remote box.

**Stretch:** Set up an SSH config file (`~/.ssh/config`) with a named host entry so that connecting to your server becomes a short alias instead of a full command with flags, and explain in one sentence why this becomes valuable the moment you're managing more than one remote box.

**Second drill, VPN and public exposure:** install Tailscale (or WireGuard directly, for the harder version) on both your VPS and your own laptop, confirm the two can reach each other over the resulting private network, then edit your VPS's firewall to close SSH off from the open internet entirely, allowing it only over the Tailscale interface. Verify, from a network that isn't on your Tailscale mesh, that SSH is now genuinely unreachable on the public IP. If you have a spare domain or a free subdomain available, point it at your server's public IP, install a reverse proxy, and serve a trivial static page over HTTPS, confirming DNS propagation and certificate issuance both actually completed rather than assuming they did.


---

## NOTES

1. Tolkien, J. R. R. (1954). *The Two Towers*. George Allen & Unwin. The line is Gandalf's, on the palantír of Orthanc.
2. Plato. *Republic*, Book VII, the Allegory of the Cave, 514a-520a. Quoted here in the Benjamin Jowett translation (1871), now in the public domain.
3. Internet Assigned Numbers Authority (2011). IANA allocated its final five blocks of IPv4 address space to the Regional Internet Registries on 3 February 2011; the RIRs have exhausted their own free pools at different dates since, iana.org (accessed 2026-08-07 15:20).
4. DNS propagation delay is a function of the time-to-live value set on the record itself and of resolver caching behavior, not a fixed interval. The commonly quoted 48-hour figure is a conservative outer bound rather than a specification; see Mockapetris, P. (1987), RFC 1034, "Domain Names: Concepts and Facilities," IETF, rfc-editor.org (accessed 2026-08-07 15:20).
