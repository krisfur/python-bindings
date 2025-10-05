#include <pybind11/pybind11.h>
#include <pybind11/stl.h>
#include <vector>
#include <cmath>
#include <thread>
#include <future>

namespace py = pybind11;

std::vector<double> square_root_cpp(const std::vector<double>& numbers) {
    std::vector<double> result(numbers.size());

    // Get number of threads
    unsigned int num_threads = std::thread::hardware_concurrency();
    if (num_threads == 0) num_threads = 4;

    // Calculate chunk size
    size_t chunk_size = numbers.size() / num_threads;

    // Create futures for parallel execution
    std::vector<std::future<void>> futures;

    for (unsigned int t = 0; t < num_threads; ++t) {
        size_t start = t * chunk_size;
        size_t end = (t == num_threads - 1) ? numbers.size() : (t + 1) * chunk_size;

        futures.push_back(std::async(std::launch::async, [&numbers, &result, start, end]() {
            for (size_t i = start; i < end; ++i) {
                result[i] = std::sqrt(numbers[i]);
            }
        }));
    }

    // Wait for all threads to complete
    for (auto& future : futures) {
        future.wait();
    }

    return result;
}

PYBIND11_MODULE(cpp_bindings, m) {
    m.doc() = "C++ parallelized square root computation";
    m.def("square_root_cpp", &square_root_cpp, "Calculate square roots in parallel using C++");
}