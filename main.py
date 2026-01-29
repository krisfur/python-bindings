import ctypes
import math
from multiprocessing import Pool
import os
import time


def square_root_python(numbers):
    # Use multiprocessing to parallelize the square root computation
    with Pool() as pool:
        result = pool.map(math.sqrt, numbers)
    return result


def square_root_go(numbers, lib):
    """Call Go shared library via ctypes."""
    n = len(numbers)
    # Create C arrays
    c_double_array = ctypes.c_double * n
    input_array = c_double_array(*numbers)
    output_array = c_double_array()

    # Call the Go function
    lib.square_root_go(input_array, ctypes.c_int(n), output_array)

    return list(output_array)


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

    # Go version
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        lib_path = os.path.join(script_dir, "go_bindings.so")
        go_lib = ctypes.CDLL(lib_path)
        print("\n=== Go (ctypes) ===")
        start = time.time()
        _ = square_root_go(numbers, go_lib)
        end = time.time()
        print(f"Time: {(end - start) * 1000:.2f}ms")
    except OSError as e:
        print(f"\n=== Go (ctypes) ===")
        print(f"Not available: {e}")
        print("Build with: go build -C go_src -buildmode=c-shared -o ../go_bindings.so")


if __name__ == "__main__":
    main()