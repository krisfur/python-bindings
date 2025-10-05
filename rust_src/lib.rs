use pyo3::prelude::*;
use rayon::prelude::*;

#[pyfunction]
fn square_root_rust(numbers: Vec<f64>) -> PyResult<Vec<f64>> {
    // Use rayon for parallel iteration
    let result: Vec<f64> = numbers
        .par_iter()
        .map(|&x| x.sqrt())
        .collect();

    Ok(result)
}

#[pymodule]
fn rust_bindings(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(square_root_rust, m)?)?;
    Ok(())
}