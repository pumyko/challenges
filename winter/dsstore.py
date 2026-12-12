import base64
from ds_store import DSStore

with DSStore.open(".DS_Store", "r") as d:
    for entry in d:
        try:
            decoded = base64.urlsafe_b64decode(
                entry.filename + "=" * (-len(entry.filename) % 4)
            ).decode("utf-8")

            if "winter" in decoded or decoded.isprintable():
                print(decoded)
        except Exception:
            pass


flag = "winter{ds_st0r3_l34ks_d3l3t3d_n4m3s} "