"""Compute SHA-256 checksums for every file in a UAV mission folder."""

import csv
import hashlib
import time
import logging
from pathlib import Path


DATA_DIR = Path("~/Documents/布滴budi/政治局/GEM留学项目/NGEN28/UAV/100_0006").expanduser()
OUT_CSV = Path("data/manifest.csv")
LOG_FILE = Path("data/hash_files.log")


def sha256_of(path, chunk_size=1024 * 1024):   # 默认每次读 1 MB
    h = hashlib.sha256() 
    with open(path, "rb") as f:  # read binary, 二进制.  with...as f 是上下文管理器，文件读完会自动关闭
        while True:
            chunk = f.read(chunk_size)
            if not chunk:    # 文件读取完毕后返回空字节，False，此时终止
                break
            h.update(chunk)     # 每读取一块就添加至哈希对象
    return h.hexdigest()       # 返回易读的64位16进制字符


def build_manifest(folder, out_csv):
    """
    Hash every file in folder and write the results to out_csv.
    Returns (n_ok, n_failed, total_bytes)
    """
    n_ok = 0
    n_failed = 0
    total_bytes = 0
    with open(out_csv, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["filename", "size_bytes", "sha256"]) 
        for p in sorted(folder.iterdir()):
            if not p.is_file():
                continue
            try:
                size = p.stat().st_size
                digest = sha256_of(p)
            except OSError as e:
                logging.error("Failed to process %s: %s: %s", p.name, type(e).__name__, e)
                n_failed += 1
                continue
            writer.writerow([p.name, size, digest]) 
            n_ok += 1
            total_bytes += size
    return n_ok, n_failed, total_bytes


if __name__ == "__main__":
    OUT_CSV.parent.mkdir(exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        filename=LOG_FILE
    ) 
    logging.info("Start hashing %s", DATA_DIR)

    start = time.perf_counter()
    n_ok, n_failed, total_bytes = build_manifest(DATA_DIR, OUT_CSV)
    elapsed = time.perf_counter() - start

    logging.info("Done: %d ok, %d failed", n_ok, n_failed) 
    mb = total_bytes / 1024**2
    print(f"Done: {n_ok} ok, {n_failed} failed, {elapsed:.2f}s, {mb / elapsed:.1f} MB/s") 





