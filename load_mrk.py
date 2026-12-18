"""Load a DJI Timestamp.MRK file into the SQLite database."""

import sqlite3
from pathlib import Path

MRK_FILE = Path("~/Documents/布滴budi/政治局/GEM留学项目/NGEN28/UAV/100_0006/100_0006_Timestamp.MRK").expanduser()
DB_FILE = Path("data/uavqc.db")


def parse_mrk_line(line):
    """Parse one MRK line into (seq, gps_week, gps_sow, lat, lon, ellh, q)."""
    fields = line.rstrip("\r\n").split("\t")
    seq = int(fields[0])
    gps_sow = float(fields[1])
    gps_week = int(fields[2].strip(" []"))
    lat = float(fields[6].split(",")[0])
    lon = float(fields[7].split(",")[0])
    ellh = float(fields[8].split(",")[0])
    q = int(fields[10].split(",")[0])
    return (seq, gps_week, gps_sow, lat, lon, ellh, q)


def load_mrk(mrk_file, db_file):
    """Rebuild the mrk table from mrk_file. Return (rows in file, rows in table)."""
    with open(mrk_file, encoding="utf-8") as f:
        rows = [parse_mrk_line(line) for line in f if line.strip()]

    # 如果 data/ 目录还不存在，先自动创建，否则 sqlite3.connect 会报错
    Path(db_file).parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(db_file)
    try:
        conn.execute("DROP TABLE IF EXISTS mrk")
        conn.execute("""
            CREATE TABLE mrk (
                seq      INTEGER PRIMARY KEY,
                gps_week INTEGER NOT NULL,
                gps_sow  REAL    NOT NULL,
                lat      REAL    NOT NULL,
                lon      REAL    NOT NULL,
                ellh     REAL    NOT NULL,
                q        INTEGER NOT NULL
            )
        """)
        conn.executemany("INSERT INTO mrk VALUES (?, ?, ?, ?, ?, ?, ?)", rows)
        conn.commit()
        n_table = conn.execute("SELECT COUNT(*) FROM mrk").fetchone()[0]
    finally:
        conn.close()

    return len(rows), n_table


if __name__ == "__main__":
    # 先单独测试解析函数：这是 MRK 文件的第一行
    first = ("1\t383922.063409\t[2391]\t    40,N\t   -13,E\t   190,V\t"
             "55.66982955,Lat\t13.11213522,Lon\t111.884,Ellh\t"
             "0.009107, 0.011537, 0.020948\t50,Q\n")
    assert parse_mrk_line(first) == (1, 2391, 383922.063409,
                                     55.66982955, 13.11213522, 111.884, 50)

    n_file, n_table = load_mrk(MRK_FILE, DB_FILE)
    print(f"MRK loaded: {n_file} rows in file, {n_table} rows in table.")
    assert n_file == n_table, "Row count mismatch between file and table"
