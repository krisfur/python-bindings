const std = @import("std");

export fn square_root_zig(numbers: [*]const f64, length: c_int, result: [*]f64) void {
    const n: usize = @intCast(length);

    const num_threads = std.Thread.getCpuCount() catch 4;
    const chunk_size = n / num_threads;

    var threads: [64]std.Thread = undefined;
    var actual_threads: usize = 0;

    var i: usize = 0;
    while (i < num_threads) : (i += 1) {
        const start = i * chunk_size;
        const end = if (i == num_threads - 1) n else (i + 1) * chunk_size;

        threads[i] = std.Thread.spawn(.{}, worker, .{ numbers, result, start, end }) catch {
            // Fallback: do work in main thread if spawn fails
            worker(numbers, result, start, end);
            continue;
        };
        actual_threads += 1;
    }

    // Join all threads
    for (threads[0..actual_threads]) |t| {
        t.join();
    }
}

fn worker(numbers: [*]const f64, result: [*]f64, start: usize, end: usize) void {
    for (start..end) |idx| {
        result[idx] = @sqrt(numbers[idx]);
    }
}
