"""A tiny GeoIP file written here, in MaxMind DB's own format, so the placing tests read a real file and download none:
moved from plugin-platform-firewall-windows 0.9.0's tests/test_world.py with the tab."""
from __future__ import annotations

import ipaddress
import struct
from datetime import datetime, timezone

BUILT_NOVEMBER = int(datetime(2026, 11, 1, 7, 41, tzinfo=timezone.utc).timestamp())
BUILT_OCTOBER = int(datetime(2026, 10, 1, 7, 41, tzinfo=timezone.utc).timestamp())

# -- a tiny GeoIP file in the MaxMind DB format (2.0), as liminal-libs tests/test_geo.py writes one -------------------------
def control(kind: int, size: int) -> bytes:
    """A value's control byte: its type in the top 3 bits (0 for an extended type, whose number - 7 is the next byte),
    its size in the low 5 (29, 30 and 31: the size is in one, two or three more bytes)."""
    first, extended = (kind << 5, b"") if kind <= 7 else (0, bytes([kind - 7]))
    if size < 29:
        return bytes([first | size]) + extended
    if size < 285:
        return bytes([first | 29]) + extended + bytes([size - 29])
    if size < 65821:
        return bytes([first | 30]) + extended + (size - 285).to_bytes(2, "big")
    return bytes([first | 31]) + extended + (size - 65821).to_bytes(3, "big")

def encode(value) -> bytes:
    """One value of the data section: a typed unsigned integer (kind, n), a map, an array, a string, a double, an
    unsigned integer or a boolean."""
    if isinstance(value, tuple):
        kind, n = value
        width = (n.bit_length() + 7) // 8
        return control(kind, width) + n.to_bytes(width, "big")
    if isinstance(value, bool):
        return control(14, int(value))
    if isinstance(value, int):
        return encode((6, value))
    if isinstance(value, float):
        return control(3, 8) + struct.pack(">d", value)
    if isinstance(value, str):
        data = value.encode("utf-8")
        return control(2, len(data)) + data
    if isinstance(value, dict):
        return control(7, len(value)) + b"".join(encode(str(k)) + encode(v) for k, v in value.items())
    if isinstance(value, list):
        return control(11, len(value)) + b"".join(encode(v) for v in value)
    raise TypeError(value)

def mmdb(networks, built: int = BUILT_NOVEMBER) -> bytes:
    """A MaxMind DB file of `networks` ([(an IPv4 network, its record)]) of DB-IP's kind: a binary tree over the
    addresses' bits with 24-bit records (IPv4 under ::/96 in an IPv6 tree), 16 zero bytes, the records, then the
    metadata after its marker."""
    data, offsets, root = b"", {}, [None, None]
    for cidr, record in networks:
        net = ipaddress.ip_network(cidr)
        value, length = int(net.network_address), net.prefixlen + 96
        blob = encode(record)
        if blob not in offsets:
            offsets[blob], data = len(data), data + blob
        node = root
        for i in range(length):
            bit = (value >> (127 - i)) & 1
            if i == length - 1:
                node[bit] = ("data", offsets[blob])
            else:
                if not isinstance(node[bit], list):
                    node[bit] = [node[bit], node[bit]]
                node = node[bit]
    nodes, queue, number = [], [root], {}
    while queue:  # numbered breadth first: the root is node 0
        node = queue.pop(0)
        number[id(node)] = len(nodes)
        nodes.append(node)
        queue += [child for child in node if isinstance(child, list)]
    count = len(nodes)

    def record(child) -> int:  # a node's number; node_count for nothing; past it, 16 + the record's place in the data
        if child is None:
            return count
        return number[id(child)] if isinstance(child, list) else count + 16 + child[1]

    tree = b"".join(record(left).to_bytes(3, "big") + record(right).to_bytes(3, "big") for left, right in nodes)
    metadata = {"binary_format_major_version": (5, 2), "binary_format_minor_version": (5, 0), "build_epoch": (9, built),
                "database_type": "DBIP-City-Lite", "description": {"en": "written by test_world.py"},
                "ip_version": (5, 6), "languages": ["en"], "node_count": (6, count), "record_size": (5, 24)}
    return tree + bytes(16) + data + b"\xab\xcd\xefMaxMind.com" + encode(metadata)

def city(iso: str, country: str, name: str, lat: float, lon: float) -> dict:
    """A record as DB-IP's IP to City Lite holds one (its MMDB format page's paths)."""
    return {"city": {"names": {"en": name}}, "continent": {"code": "EU", "geoname_id": 1, "names": {"en": "a continent"}},
            "country": {"geoname_id": 2, "is_in_european_union": False, "iso_code": iso, "names": {"en": country}},
            "location": {"latitude": lat, "longitude": lon}, "subdivisions": [{"names": {"en": "a province"}}]}

PLACES = [("81.2.69.0/24", city("GB", "United Kingdom", "London", 51.5142, -0.0931)),
          ("175.16.199.0/24", city("CN", "China", "Changchun", 43.88, 125.3228)),
          ("8.8.8.0/24", city("US", "United States", "Mountain View", 37.386, -122.0838))]
