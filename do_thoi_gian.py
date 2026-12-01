import timeit
import platform
from chon_qua import choose_count_v1, choose_count_v2

test_cases = [16, 18, 20, 22]

print("Phiên bản Python:", platform.python_version())
print("Máy đo:", platform.platform())
print()

for n in test_cases:
    k = n // 2

    # Đo thời gian giải pháp 1
    time_v1 = timeit.timeit(
        lambda: (choose_count_v1.cache_clear(), choose_count_v1(n, k)),
        number=100
    ) / 100

    # Đo thời gian giải pháp 2
    time_v2 = timeit.timeit(
        lambda: choose_count_v2(n, k),
        number=100
    ) / 100

    # Đếm số lời gọi của giải pháp 1
    choose_count_v1.cache_clear()
    choose_count_v1(n, k)

    info = choose_count_v1.cache_info()
    calls_v1 = info.hits + info.misses

    print(f"n = {n}, k = {k}")
    print(f"Giải pháp 1: {time_v1:.8f} giây")
    print(f"Giải pháp 2: {time_v2:.8f} giây")
    print(f"Số lời gọi GP1: {calls_v1}")
    print()
