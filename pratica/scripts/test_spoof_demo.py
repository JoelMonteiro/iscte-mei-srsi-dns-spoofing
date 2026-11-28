import socket
import struct
import unittest
from spoof_demo import AUTH, RESOLVER, NAME, FAKE, checksum, forge_reply


def query_frame(name=NAME, source=RESOLVER, flags=0x0100, fragment=0):
    dns = struct.pack("!6H", 12345, flags, 1, 0, 0, 0)
    dns += name + struct.pack("!HH", 1, 1)
    udp = struct.pack("!4H", 45678, 53, 8 + len(dns), 0) + dns
    ip = struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20 + len(udp), 0,
                     fragment, 64, 17, 0, socket.inet_aton(source), socket.inet_aton(AUTH))
    return bytes(12) + b"\x08\x00" + ip + udp


class ReplyTests(unittest.TestCase):
    def test_reply_matches_transaction_and_reverses_endpoints(self):
        reply = forge_reply(query_frame())
        self.assertEqual(reply[12:20], socket.inet_aton(AUTH) + socket.inet_aton(RESOLVER))
        self.assertEqual(struct.unpack("!4H", reply[20:28]), (53, 45678, len(reply) - 20, 0))
        self.assertEqual(struct.unpack("!6H", reply[28:40]), (12345, 0x8580, 1, 1, 0, 0))
        self.assertEqual(reply[40:40 + len(NAME)], NAME)
        self.assertEqual(reply[-4:], socket.inet_aton(FAKE))
        self.assertEqual(checksum(reply[:20]), 0)
        self.assertEqual(struct.unpack("!H", reply[2:4])[0], len(reply))

    def test_rejects_other_hosts_domains_responses_and_fragments(self):
        for frame in (query_frame(source="172.28.0.10"),
                      query_frame(name=b"\x03bad\x07exemplo\x02pt\x00"),
                      query_frame(flags=0x8100), query_frame(fragment=0x2000)):
            self.assertIsNone(forge_reply(frame))

    def test_rejects_every_truncated_prefix(self):
        frame = query_frame()
        for size in range(len(frame)):
            self.assertIsNone(forge_reply(frame[:size]))

    def test_preserves_randomized_source_port(self):
        for port in (1024, 53535, 65535):
            frame = bytearray(query_frame())
            frame[34:36] = struct.pack("!H", port)
            self.assertEqual(struct.unpack("!H", forge_reply(frame)[22:24])[0], port)


if __name__ == "__main__":
    unittest.main()
