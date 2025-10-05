import math
from multiprocessing import Pool
import time


def square_root_python(numbers):
    # Use multiprocessing to parallelize the square root computation
    with Pool() as pool:
        result = pool.map(math.sqrt, numbers)
    return result

def main():
    print("Time to do some calculations on a list!")
    numbers = []
    for i in range(10000):
        numbers.append(float(i))

    # Python version
    print("\n=== Python (multiprocessing) ===")
    start = time.time()
    _ = square_root_python(numbers)
    end = time.time()
    print(f"Time: {(end - start) * 1000:.2f}ms")

    # C++ version
    try:
        from cpp_bindings import square_root_cpp
        print("\n=== C++ (pybind11) ===")
        start = time.time()
        _ = square_root_cpp(numbers)
        end = time.time()
        print(f"Time: {(end - start) * 1000:.2f}ms")
    except ImportError as e:
        print(f"\n=== C++ (pybind11) ===")
        print(f"Not available: {e}")
        print("Build with: python setup.py build_ext --inplace")

    # Rust version
    try:
        from rust_bindings import square_root_rust
        print("\n=== Rust (PyO3) ===")
        start = time.time()
        _ = square_root_rust(numbers)
        end = time.time()
        print(f"Time: {(end - start) * 1000:.2f}ms")
    except ImportError as e:
        print(f"\n=== Rust (PyO3) ===")
        print(f"Not available: {e}")
        print("Build with: maturin develop --release")


if __name__ == "__main__":
    main()