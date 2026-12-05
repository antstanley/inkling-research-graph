"""Encode explorer labels and sorted citation edges for the offline viewer."""

import json
import re
import struct


def note_label(text):
    title = re.search(r'^title: (.+)$', text, re.M)
    if not title:
        return None
    label = title[1].strip('"')
    if re.search(r'^review_scope: ["\']?Partial\b', text, re.M | re.I):
        label += ' · partial review'
    return label


def append_unsigned(buffer, value):
    while value >= 128:
        buffer.append((value & 127) | 128)
        value >>= 7
    buffer.append(value)


def serialize_graph(nodes, edges):
    labels = json.dumps(nodes, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    payload = bytearray(struct.pack("<I", len(labels)))
    payload.extend(labels)
    previous_source = previous_target = 0
    for source, target, kind in sorted(edges):
        source_delta = source - previous_source
        target_delta = target if source_delta else target - previous_target
        append_unsigned(payload, source_delta)
        append_unsigned(payload, target_delta * 2 + kind)
        previous_source, previous_target = source, target
    return payload
