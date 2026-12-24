#!/usr/bin/env python3
import os
import sys
import urllib.request

RELEASES_BASE = "https://raw.githubusercontent.com/Mrxe11/fub/main"
DEST = os.path.join(os.path.expanduser("~"), "sourcefinal_run")


def main():
    print("• جار جلب آخر نسخة ...")
    try:
        data = urllib.request.urlopen(f"{RELEASES_BASE}/sourcefinal", timeout=60).read()
    except Exception as e:
        print(f"فشل الجلب: {e}")
        sys.exit(1)

    if len(data) < 2_000_000 or not data.startswith(b"\x7fELF"):
        print("الملف المنزّل غير مكتمل، حاول مرة أخرى بعد قليل")
        sys.exit(1)

    os.makedirs(DEST, exist_ok=True)
    binary = os.path.join(DEST, "sourcefinal")
    tmp = binary + ".new"
    with open(tmp, "wb") as f:
        f.write(data)
    os.chmod(tmp, 0o755)
    os.replace(tmp, binary)

    print("• تم الجلب، جار التشغيل ...")
    os.chdir(DEST)
    os.execv(binary, [binary])


if __name__ == "__main__":
    main()
