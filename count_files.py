"""Count files by extension in a UAV mission folder."""

from pathlib import Path
from utils import human_size

DATA_DIR = Path("~/Documents/布滴budi/政治局/GEM留学项目/NGEN28/UAV/100_0006").expanduser()

def count_by_extension(folder):
    """Return {extension: [file_count, total_bytes] for files in folders.}"""
    stats = {}
    for p in folder.iterdir():
        if not p.is_file():
            continue
        ext = p.suffix.lower()
        size = p.stat().st_size

        if ext not in stats:
            stats[ext] = [0, 0]
        stats[ext][0] += 1
        stats[ext][1] += size

    return stats

if __name__ == "__main__":
    stats = count_by_extension(DATA_DIR)

    rows = sorted(stats.items(), key=lambda item: item[1][1], reverse=True)

    for ext, (count, total) in rows:
        print(f'{ext:<6}{count:>5}  {human_size(total):>10}')

    total_files = sum(count for count, _ in stats.values())
    total_bytes = sum(total for _, total in stats.values())
    print("-" * 23)
    print(f"{'Total':<6}{total_files:>5}  {human_size(total_bytes):>10}")


