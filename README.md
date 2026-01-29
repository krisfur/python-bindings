# Python bindings examples

Simple repo serving as a basic template showing how to quickly bind other programming languages to python.

## Overview

This project demonstrates parallel square root computation using four different approaches:
- **Python**: Using multiprocessing
- **C++**: Using pybind11 with std::async
- **Rust**: Using PyO3 with rayon
- **Go**: Using cgo with ctypes

Sample outcome on my local device:
```
=== Python (multiprocessing) ===
Time: 27.34ms

=== C++ (pybind11) ===
Time: 1.14ms

=== Rust (PyO3) ===
Time: 1.27ms

=== Go (ctypes) ===
Time: 2.74ms
```

## Prerequisites

- Python 3.8+
- uv (Python package manager)
- C++ compiler (for C++ bindings)
- Rust and Cargo (for Rust bindings)
- Go (for Go bindings)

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

## Running

```bash
uv run python main.py
```

This will compare the performance of all four implementations.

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

> This project uses `uv` for package management as seen in `pyproject.toml`.
The C++, Rust, and Go implementations are compiled extensions that must be built before use. The build artifacts (`.so` files on Unix, `.dylib` on macOS) are gitignored and must be rebuilt after cloning.
