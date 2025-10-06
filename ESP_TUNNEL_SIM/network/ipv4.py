import struct

def build_ipv4_header(src_ip, dst_ip, payload_len, proto=50):
    # proto=50 for ESP
    version_ihl = (4 << 4) + 5
    total_length = 20 + payload_len
    header = struct.pack('!BBHHHBBH4s4s',
        version_ihl, 0, total_length, 0, 0, 64, proto, 0,
        inet_aton(src_ip), inet_aton(dst_ip))
    checksum = ipv4_checksum(header)
    header = header[:10] + struct.pack('!H', checksum) + header[12:]
    return header

def ipv4_checksum(header):
    if len(header) % 2:
        header += b'\0'
    s = sum(struct.unpack('!%dH' % (len(header) // 2), header))
    s = (s >> 16) + (s & 0xffff)
    s += s >> 16
    return ~s & 0xffff

def inet_aton(ip):
    return struct.pack('!BBBB', *[int(x) for x in ip.split('.')])
