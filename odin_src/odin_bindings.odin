package odin_bindings

import "base:runtime"
import "core:math"
import "core:thread"

Thread_Data :: struct {
    numbers: [^]f64,
    result:  [^]f64,
    start:   int,
    end:     int,
}

worker :: proc(raw_data: rawptr) {
    data := cast(^Thread_Data)raw_data
    for i in data.start ..< data.end {
        data.result[i] = math.sqrt_f64(data.numbers[i])
    }
}

@(export)
square_root_odin :: proc "c" (numbers: [^]f64, length: i32, result: [^]f64) {
    // Set up Odin runtime context for C interop
    context = runtime.default_context()

    n := int(length)
    num_threads := 4
    if n < num_threads {
        num_threads = n
    }
    if num_threads == 0 {
        return
    }

    chunk_size := n / num_threads

    thread_data: [64]Thread_Data
    threads: [64]^thread.Thread
    actual_threads := 0

    for i in 0 ..< num_threads {
        start := i * chunk_size
        end := n if i == num_threads - 1 else (i + 1) * chunk_size

        thread_data[i] = Thread_Data{
            numbers = numbers,
            result  = result,
            start   = start,
            end     = end,
        }

        t := thread.create_and_start_with_data(&thread_data[i], worker)
        if t != nil {
            threads[actual_threads] = t
            actual_threads += 1
        } else {
            // Fallback: do work directly if thread creation fails
            for j in start ..< end {
                result[j] = math.sqrt_f64(numbers[j])
            }
        }
    }

    // Join all threads
    for i in 0 ..< actual_threads {
        thread.join(threads[i])
        thread.destroy(threads[i])
    }
}
