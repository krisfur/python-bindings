package main

import "C"
import (
	"math"
	"runtime"
	"sync"
	"unsafe"
)

//export square_root_go
func square_root_go(numbers *C.double, length C.int, result *C.double) {
	n := int(length)

	// Convert C arrays to Go slices (without copying)
	numbersSlice := unsafe.Slice((*float64)(unsafe.Pointer(numbers)), n)
	resultSlice := unsafe.Slice((*float64)(unsafe.Pointer(result)), n)

	// Determine number of workers
	numWorkers := runtime.NumCPU()
	if numWorkers == 0 {
		numWorkers = 4
	}

	// Calculate chunk size
	chunkSize := n / numWorkers
	if chunkSize == 0 {
		chunkSize = 1
		numWorkers = n
	}

	var wg sync.WaitGroup

	for w := 0; w < numWorkers; w++ {
		start := w * chunkSize
		end := start + chunkSize
		if w == numWorkers-1 {
			end = n
		}

		wg.Add(1)
		go func(start, end int) {
			defer wg.Done()
			for i := start; i < end; i++ {
				resultSlice[i] = math.Sqrt(numbersSlice[i])
			}
		}(start, end)
	}

	wg.Wait()
}

//export free_memory
func free_memory(ptr *C.double) {
	// No-op since we're using caller-allocated memory
}

func main() {}
