'''
练习 1：写 utils.py
在仓库根目录新建 utils.py，写一个函数 human_size(n_bytes)，把字节数转成好读的字符串。要求：

按 1024 进位，单位依次是 B、KB、MB、GB；
保留 1 位小数，B 这一级不需要小数。

'''

def human_size(n_bytes):
    if n_bytes < 1024:
        return f"{n_bytes} B"
    elif n_bytes < 1024 ** 2:
        return f"{n_bytes / 1024:.1f} KB"
    elif n_bytes < 1024 ** 3:
        return f"{n_bytes / (1024 ** 2):.1f} MB"
    else:
        return f"{n_bytes / (1024 ** 3):.1f} GB"

if __name__ == "__main__":
    print(human_size(0))
    print(human_size(1023))
    print(human_size(1024))
    print(human_size(8589708))
    print(human_size(3076956501))

