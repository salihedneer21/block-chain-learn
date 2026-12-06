# Phase 02 — Networking & Peer-to-Peer Systems

> **Days 4–8** · Prereqs: Phase 01

## Why this matters

A blockchain is a P2P network before it is anything else. How fast blocks propagate sets the
orphan rate, which limits block size and block time. Privacy leaks at the network layer.
Many real attacks (eclipse, BGP hijacks, DoS) never touch cryptography at all.

## Outcomes

- Explain any connection packet by packet: DNS, TCP, TLS, HTTP, QUIC.
- Write robust socket code: framing, partial reads, timeouts, many peers.
- Design and measure gossip networks and DHTs. Reason about Sybil and eclipse attacks.

## Topics

1. **Models & layers:** OSI vs TCP/IP; encapsulation; MTU/MSS, fragmentation
2. **Link & network layer:** Ethernet/MAC, ARP; IPv4/IPv6, CIDR/subnetting, routing basics;
   **NAT** (full-cone, restricted, port-restricted, symmetric) and why it breaks inbound P2P;
   **BGP** and autonomous systems (why it matters that a few ASes host many Bitcoin nodes)
3. **Transport:** TCP (3-way handshake, sequence numbers, retransmission, flow control,
   congestion control: slow start, CUBIC/BBR; head-of-line blocking, Nagle, TIME_WAIT); UDP;
   **QUIC** (streams over UDP, TLS 1.3 built in, 0-RTT; Solana's TPU uses it)
4. **Application layer:** DNS (records, resolvers; Bitcoin bootstraps from **DNS seeds**),
   TLS 1.3 handshake and certificates, HTTP/1.1 vs 2 vs 3, WebSockets, **JSON-RPC 2.0** (Bitcoin
   Core, Ethereum and Solana nodes all speak it), gRPC/protobuf
5. **Socket programming:** Berkeley sockets (`socket/bind/listen/accept/connect/send/recv`),
   blocking vs non-blocking, `select/poll/epoll/kqueue`, event loops (asyncio, tokio),
   **framing** (length-prefix vs delimiter), partial reads, backpressure, timeouts
6. **P2P architectures:** client-server vs P2P; unstructured (flooding/gossip) vs structured
   (DHT); bootstrap and discovery (hardcoded seeds, DNS seeds, `addr` peer exchange); peer
   diversity (Bitcoin's addrman buckets, netgroups, ASmap); inbound vs outbound,
   block-relay-only links; NAT traversal (UPnP, NAT-PMP, STUN, hole punching, relays)
7. **Gossip:** flooding with dedup (the `inv → getdata` pattern), push/pull/push-pull epidemic
   models, fanout and TTL, propagation delay vs bandwidth, set reconciliation (Erlay, minisketch)
8. **DHTs:** consistent hashing, Chord, **Kademlia** (XOR metric, k-buckets, `FIND_NODE`,
   iterative lookups with α parallelism). Used by Ethereum discv5, IPFS and libp2p
9. **libp2p:** transports, multiaddrs, peer IDs, Noise handshakes, **gossipsub** (mesh + gossip).
   Used by Ethereum's consensus layer, Polkadot and Filecoin
10. **Anonymity networks:** Tor (onion routing, circuits, v3 onion services), I2P (garlic
    routing; Monero supports it), mixnets, **Dandelion++** (stem and fluff phases)
11. **Network attacks:** Sybil; **eclipse** (Heilman et al. 2015); BGP hijacking and partitioning
    (Apostolaki et al. 2017); DoS and misbehavior scoring; finding a transaction's origin IP;
    time-dilation attacks on Lightning
12. **Tooling:** Wireshark/tcpdump (BPF filters), `nc`, `lsof`/`netstat`, `dig`, `mtr`, `curl`,
    `iperf3`; Linux `tc netem` (inside Docker) to add latency and loss

## Key terms

OSI model · encapsulation · MTU · IP · CIDR · NAT · BGP · autonomous system · TCP handshake ·
congestion control · head-of-line blocking · UDP · QUIC · DNS seed · TLS · JSON-RPC · socket ·
event loop · framing · backpressure · peer discovery · gossip · flooding · inv/getdata · fanout ·
DHT · Kademlia · XOR distance · k-bucket · libp2p · gossipsub · hole punching · Tor · I2P ·
Dandelion++ · Sybil attack · eclipse attack · partition attack

## Projects

### ★ P02.1 Packet safari
- Capture and annotate a DNS lookup, a TCP handshake, a TLS 1.3 handshake and an HTTP/2 request
- **Ship:** `artifacts/02-packet-safari.md` with screenshots and your field-by-field annotations, plus the `.pcapng`

### ★ P02.2 `framed-chat`: a Bitcoin-framed protocol (Python asyncio)
- Header uses **Bitcoin's exact envelope**: `magic(4) | command(12, NUL-padded) | length(4 LE) | checksum(4 = SHA-256d(payload)[:4])`
- Messages: `version`/`verack` handshake, `ping`/`pong` with nonce, `text`
- Handle partial reads, bad magic/checksum, oversized payloads, idle timeouts, 100+ clients
- **Accept:** a fuzz test that sends random garbage never crashes the server. Phase 05 reuses this code to talk to real Bitcoin nodes

### ★ P02.3 `gossip-sim`: propagation lab
- 50–200 nodes, random graph with 8 outbound peers each; `inv/getdata` dedup flooding
- Measure time to reach 50/90/100% of nodes and the messages sent; compare push vs push-pull; inject per-link latency
- Add attacker nodes: withholding, then a full **eclipse** of one victim. Show the victim's view diverging
- **Ship:** plots plus a short write-up in `artifacts/`

### ★ P02.4 `kademlia-lite`: a DHT over UDP
- 160-bit IDs, XOR distance, k-buckets (k=8), `PING / STORE / FIND_NODE / FIND_VALUE`, iterative lookups (α=3)
- **Accept:** with 100+ nodes, lookups take about `log₂(n)` hops (measure it); data survives 20% of nodes leaving

### ☆ P02.5 UDP hole punching through a rendezvous server (test across two real networks, e.g. a phone hotspot)
### ☆ P02.6 Run a Tor onion service and reach it with `torsocks`/`nc` (you'll run bitcoind over Tor in Phase 04)

## Read / watch

- Kurose & Ross, *Computer Networking: A Top-Down Approach*, ch. 1–3 (selected)
- *Beej's Guide to Network Programming*
- *High Performance Browser Networking* (Grigorik, free at hpbn.co): latency, TCP, UDP, TLS, HTTP/2, QUIC
- Maymounkov & Mazières, *Kademlia* (2002)
- Heilman et al., *Eclipse Attacks on Bitcoin's Peer-to-Peer Network* (2015)
- Apostolaki et al., *Hijacking Bitcoin: Routing Attacks on Cryptocurrencies* (2017)
- Fanti et al., *Dandelion++* (2018)
- libp2p docs: concepts + the gossipsub spec

## Checkpoint

1. Describe `curl https://example.com` packet by packet: DNS, TCP, TLS, HTTP.
2. Why does TCP head-of-line blocking hurt a busy validator, and how does QUIC avoid it?
3. Why do two peers behind symmetric NATs struggle to hole-punch?
4. Why does XOR distance give `O(log n)` lookups in Kademlia?
5. Compare `inv/getdata` with pushing full blocks: what's saved and what latency is added?
6. Describe an eclipse attack and three defenses Bitcoin Core uses.
7. How does Dandelion++ hide a transaction's origin? What does it cost?

## Day plan

| Day | Focus | Ship |
|---|---|---|
| D4 | Layers, IP, TCP/UDP, DNS, TLS | P02.1 |
| D5 | Sockets, async I/O, framing | P02.2 |
| D6 | P2P architectures, gossip | P02.3 |
| D7 | DHTs, Kademlia, libp2p | P02.4 |
| D8 | QUIC, anonymity networks, attacks | stretch work, checkpoint |
