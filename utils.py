'''
练习 1：写 utils.py
在仓库根目录新建 utils.py，写一个函数 human_size(n_bytes)，把字节数转成好读的字符串。要求：

按 1024 进位，单位依次是 B、KB、MB、GB；
保留 1 位小数，B 这一级不需要小数。

'''

def human_size(n_bytes):
    """Convert a byte count to a human-readable string."""
    units = ["B", "KB", "MB", "GB", "TB"]
    size = n_bytes
    for unit in units:
        if size < 1024:
            if unit == "B":
                return f'{size} {unit}'    # B 不带小数
            return f'{size:.1f} {unit}'         # 其他单位保留 1 位小数
        size = size / 1024              # 还不够小：除以 1024，进入下一个单位
    return f'{size:1f} {unit}'                 # 循环走完了，比 1024 TB 还大


if __name__ == "__main__":
    print(human_size(0))
    print(human_size(1023))
    print(human_size(1024))
    print(human_size(8589708))
    print(human_size(3076956501))

