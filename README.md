# Python bindings examples

Simple repo serving as a basic template showing how to quickly bind other programming languages to python.

## Overview

This project demonstrates square root computation using six different approaches:
- **Python**: Using multiprocessing
- **C++**: Using pybind11 with std::async
- **Rust**: Using PyO3 with rayon
- **Go**: Using cgo with ctypes
- **Zig**: Using native C ABI with ctypes
- **Odin**: Using native C ABI with ctypes

Sample outcome on my local device:

```
=== Python (multiprocessing) ===
Time: 672.24ms

=== C++ (pybind11) ===
Time: 202.61ms

=== Rust (PyO3) ===
Time: 202.04ms

=== Go (ctypes) ===
Time: 71.94ms

=== Zig (ctypes) ===
Time: 4.41ms

=== Odin (ctypes) ===
Time: 17.91ms
```

> Why are ctypes faster? they are given an array.array instead of parsing a python list, which is a zero copy buffer! This is an interesting result showing that how you feed data to a piece of code can be as important as the performance of the code itself.

## Prerequisites

- Python 3.8+
- uv (Python package manager)
- C++ compiler (for C++ bindings)
- Rust and Cargo (for Rust bindings)
- Go (for Go bindings)
- Zig (for Zig bindings)
- Odin (for Odin bindings)

## Setup

### 1. Install dependencies

```bash
uv sync
```

### 2. Build C++ bindings (pybind11)

```bash
uv run python setup.py build_ext --inplace
```

### 3. Build Rust bindings (PyO3)

```bash
uv run maturin develop --release
```

### 4. Build Go bindings (ctypes)

```bash
go build -C go_src -buildmode=c-shared -o ../go_bindings.so
```

### 5. Build Zig bindings (ctypes)

```bash
zig build-lib -O ReleaseFast zig_src/zig_bindings.zig -dynamic -femit-bin=zig_bindings.so
```

### 6. Build Odin bindings (ctypes)

```bash
odin build odin_src -build-mode:shared -out:odin_bindings.so -o:speed
```

## Running

```bash
uv run python main.py
```

This will compare the performance of all six implementations.

## Project Structure

```
python-bindings/
├── main.py              # Main benchmark script
├── cpp_src/
│   └── cpp_bindings.cpp # C++ implementation
├── rust_src/
│   └── lib.rs           # Rust implementation
├── go_src/
│   ├── go_bindings.go   # Go implementation
│   └── go.mod           # Go module file
├── zig_src/
│   └── zig_bindings.zig # Zig implementation
├── odin_src/
│   └── odin_bindings.odin # Odin implementation
├── setup.py             # C++ build configuration
├── Cargo.toml           # Rust build configuration
└── pyproject.toml       # Python project configuration
```

## Technologies
### C++ (pybind11)
- Modern C++ bindings for Python
- Uses std::async for parallel execution
- Thread pool based on hardware concurrency

### Rust (PyO3)
- Safe Rust bindings for Python
- Uses rayon for data parallelism
- Compiled with release optimizations

### Go (cgo + ctypes)
- Go compiled as a C shared library using cgo
- Python loads the .so file via ctypes
- Uses goroutines with sync.WaitGroup for parallelism

### Zig (ctypes)
- Zig compiled as a C shared library using native C ABI export
- Python loads the .so file via ctypes
- Uses std.Thread for parallel execution

### Odin (ctypes)
- Odin compiled as a C shared library
- Python loads the .so file via ctypes
- Uses core:thread with manual context setup for C interop

> This project uses `uv` for package management as seen in `pyproject.toml`.
The C++, Rust, Go, Zig, and Odin implementations are compiled extensions that must be built before use. The build artifacts (`.so` files on Unix, `.dylib` on macOS) are gitignored and must be rebuilt after cloning.
