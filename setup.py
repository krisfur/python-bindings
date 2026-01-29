from setuptools import setup, Extension
from pybind11.setup_helpers import Pybind11Extension, build_ext

ext_modules = [
    Pybind11Extension(
        "cpp_bindings",
        ["cpp_src/cpp_bindings.cpp"],
        extra_compile_args=["-O3", "-std=c++17"],
    ),
]

setup(
    name="cpp_bindings",
    ext_modules=ext_modules,
    cmdclass={"build_ext": build_ext},
)