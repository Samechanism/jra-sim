# 1/n の総和を計算
def harmonic_sum(n):
    total = 0.0
    for i in range(1, n + 1):
        total += 1 / i
    total = round(total, 4)  # 小数点以下4桁に丸める
    return total

if __name__ == "__main__":
    n = int(input("入力は？："))
    result = harmonic_sum(n)
    print(f"1から{n}までの総和は: {result}")


## latex
## $$\sum_{i=1}^{n} \frac{1}{i}$$