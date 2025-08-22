# Percentile Calculator (Linear Interpolation)

This Python script calculates **custom percentiles** of a dataset using  
**linear interpolation between closest ranks**.

---

## Features

- Accepts a list of numbers as input.  
- Supports multiple percentile queries (e.g., 10th, 25th, 50th, 90th, etc.).  
- Uses **linear interpolation** to compute values between closest ranks.  
- Prints the sorted dataset for reference.  

---

## Formula Used

The script applies the **linear interpolation method**:

**Rank** = (p / 100) × (n - 1)  

Where:  
- `p` → desired percentile  
- `n` → number of data points  

Then:

**Percentile Value** = (1 - w) × x_lower + w × x_upper  

Where:  
- `x_lower` → value at the lower rank  
- `x_upper` → value at the upper rank  
- `w` → fractional part of the rank  

---

## How to Run

Save the file as `percentile_calculator_linear_interpolation.py` and run:  

```bash
python percentile_calculator_linear_interpolation.py

