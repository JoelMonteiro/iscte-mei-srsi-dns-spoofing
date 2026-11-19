import random
import socket
import struct
import sys
import time

RESOLVER_IP = "172.28.0.20"
RESOLVER_PORT = 53


def build_dns_query(domain: str) -> tuple[int, bytes]:
    """Construct a standard DNS A-record query packet with a random 16-bit TXID."""
    txid = random.randint(0, 65535)
    # Header: TXID, Flags (0x0100 = Standard Query, Recursion Desired), QDCOUNT=1
    header = struct.pack("!HHHHHH", txid, 0x0100, 1, 0, 0, 0)
    qname = b"".join(bytes([len(label)]) + label.encode("ascii") for label in domain.split(".")) + b"\x00"
    question = qname + struct.pack("!HH", 1, 1)  # QTYPE=A (1), QCLASS=IN (1)
    return txid, header + question


def run_benchmark(num_queries: int, domain: str) -> None:
    """Send legitimate DNS queries to the resolver and measure response times."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(2.0)

    latencies_ms = []
    print(f"[Client] Sending {num_queries} legitimate DNS query(ies) for '{domain}' to {RESOLVER_IP}...")

    for i in range(num_queries):
        txid, packet = build_dns_query(domain)
        t_start = time.perf_counter()
        sock.sendto(packet, (RESOLVER_IP, RESOLVER_PORT))

        try:
            data, _ = sock.recvfrom(512)
            rtt_ms = (time.perf_counter() - t_start) * 1000.0
            resp_txid = struct.unpack("!H", data[:2])[0]
            latencies_ms.append(rtt_ms)
            print(f"  Query {i + 1:02d} | TXID: {txid:#06x} | Matched: {resp_txid == txid} | RTT: {rtt_ms:.2f} ms")
        except socket.timeout:
            print(f"  Query {i + 1:02d} | TXID: {txid:#06x} | Timeout")

    if latencies_ms:
        avg_rtt = sum(latencies_ms) / len(latencies_ms)
        print(f"\n[Summary] Completed: {len(latencies_ms)}/{num_queries} | Avg RTT: {avg_rtt:.2f} ms")


if __name__ == "__main__":
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    target_domain = sys.argv[2] if len(sys.argv) > 2 else "www.exemplo.pt"
    run_benchmark(count, target_domain)