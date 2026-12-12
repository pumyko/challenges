import struct
import zlib

src = "fragment.bin"
dst = "restored.png"

data = bytearray(open(src, "rb").read())

data[:8] = b"\x89PNG\r\n\x1a\n"

open(dst, "wb").write(data)

print("[+] PNG header restored")

offset = 8

while offset + 12 <= len(data):
    length = struct.unpack(">I", data[offset:offset+4])[0]
    chunk_type = data[offset+4:offset+8]
    chunk_data = data[offset+8:offset+8+length]
    crc = struct.unpack(
        ">I", data[offset+8+length:offset+12+length]
    )[0]

    calculated = zlib.crc32(chunk_type + chunk_data) & 0xffffffff
    print(chunk_type.decode(), "CRC:", crc == calculated)

    if chunk_type == b"zTXt":
        key, rest = chunk_data.split(b"\x00", 1)
        method = rest[0]

        if method == 0:
            message = zlib.decompress(rest[1:]).decode()
            print("[+] Hidden message:", message)

    offset += length + 12

    if chunk_type == b"IEND":
        break