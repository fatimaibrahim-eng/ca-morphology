# CA Morphology – Game of Life as a Morphological Operator

**Prepared by:** Fatima Ibrahim Elyassir (ID: 3166287)  
**Instructor:** Ms. Nada Salaheddin Elgheriyani

[Read the full report](CA_Morphology_Report_Final.pdf)

## Project Overview

This project demonstrates how Cellular Automata (CA) can be used to model and simulate morphological operations in digital image processing.

The main focus is on implementing three morphological operations:
- Erosion
- Dilation
- Opening

The project also simulates Conway's Game of Life over 30 generations to demonstrate how cellular automata rules can be applied to binary images.

The model is implemented using Python, NumPy, Matplotlib, and SciPy.

## Project Objectives

The main objectives of this project are:

- Implement erosion, dilation, and opening using Cellular Automata rules.
- Simulate Conway's Game of Life and observe how cells evolve over generations.
- Compare the results with the SciPy image processing library.
- Verify the correctness of the implemented operations.
- Study the effects of structuring elements, iterations, and initial cell density.

## Technologies Used

- **Python 3:** Main programming language.
- **NumPy:** Array operations and grid manipulation.
- **Matplotlib:** Image visualization, graphs, and animations.
- **SciPy:** Reference implementation for verification.

## Project Methodology

The project follows six main stages:

1. **Image Input:** Load the input image.
2. **Pre-processing:** Convert the image into a binary grid.
3. **Morphology:** Apply erosion, dilation, and opening using CA rules.
4. **Game of Life Simulation:** Simulate cellular changes over 30 generations.
5. **Verification and Validation:** Compare the results with SciPy and known Game of Life patterns.
6. **Results and Visualization:** Generate images, graphs, and animations.

## Morphological Operations

### 1. Erosion

Erosion reduces the size of foreground objects by removing pixels that do not satisfy the neighbourhood condition.

### 2. Dilation

Dilation increases the size of foreground objects by adding pixels around existing foreground regions.

### 3. Opening

Opening is performed by applying erosion followed by dilation.

It helps remove small noise and thin connections while preserving most of the main object shapes.

### Transition Rules (3×3 square)

| Operation | Rule (Birth/Survival) |
|---|---|
| Erosion | B/S8 |
| Dilation | B12345678/S012345678 |
| Opening | Erosion, then dilation |

## Cellular Automata – Conway's Game of Life

The project also implements Conway's Game of Life using the following rules:

- **Birth (B3):** A dead cell becomes alive when it has exactly three live neighbours.
- **Survival (S23):** A live cell remains alive when it has two or three live neighbours.
- Otherwise, the cell becomes dead.

The simulation runs for 30 generations.

## Experimental Setup

The main experiments use the following parameters:

| Parameter | Value |
|---|---|
| Grid Size | 48 × 64 |
| Structuring Elements | Square 3×3 and Cross 3×3 |
| Opening Iterations | 1, 2, and 3 |
| Initial Cell Density | 0.1, 0.3, and 0.5 |
| Number of Generations | 30 |
| Random Runs | 20 per density |

## Results and Analysis

For the baseline experiment, the input image contains 1096 foreground pixels.

The results are:

| Operation | White Pixels |
|---|---:|
| Input Image | 1096 |
| Erosion | 796 |
| Dilation | 1450 |
| Opening | 1060 |
| SciPy Opening | 1060 |

The results show that:

- Erosion reduces the size of objects.
- Dilation expands the foreground regions.
- Opening removes the isolated noise and thin bridge.
- The CA opening produces exactly the same result as the SciPy reference.

The comparison metrics are:

- **IoU = 1.000**
- **Dice = 1.000**

These results indicate an exact match between the implemented opening operation and the SciPy reference in the tested cases.

![Morphology results and Conway generations](outputs/results.png)

### Effect of Shape and Iterations (white pixels after opening)

| Iterations | Square | Cross |
|---:|---:|---:|
| 1 | 1060 | 1059 |
| 2 | 1060 | 1043 |
| 3 | 1060 | 1019 |

### Game of Life: Live Cells at Generation 30

| Initial Density | Live Cells (mean of 20 runs, 95% CI) |
|---:|---|
| 0.1 | 4.3% ± 0.7 |
| 0.3 | 14.2% ± 0.9 |
| 0.5 | 13.4% ± 1.0 |

![Live cells over generations](outputs/population.png)

![Conway simulation](outputs/life.gif)

## Verification and Validation

Several tests were performed to check the correctness of the model:

- Comparison of erosion, dilation, and opening with SciPy.
- Testing different structuring elements.
- Testing the opening operation more than once.
- Comparing Conway's rules with an independent cell-by-cell implementation.
- Testing known Game of Life patterns:
  - Block
  - Blinker
  - Glider
- Testing empty and full grids.

All verification and validation tests passed.

## Project Structure

```text
CA-Morphology/
│
├── ca_project.py
├── report_data.py
├── CA_Morphology_Report_Final.pdf
├── README.md
│
└── outputs/
    ├── input.png
    ├── erosion.png
    ├── dilation.png
    ├── opening.png
    ├── reference.png
    ├── gen0.png
    ├── gen5.png
    ├── gen15.png
    ├── gen30.png
    ├── results.png
    ├── population.png
    ├── life.gif
    ├── model.png
    ├── bars.png
    ├── sens.png
    └── stats.json
```

## Installation

First, make sure Python 3 is installed.

Install the required libraries using:

```bash
pip install numpy matplotlib scipy
```

## How to Run the Project

Run the project using the built-in test image:

```bash
python ca_project.py
```

To process your own image:

```bash
python ca_project.py --image photo.png
```

To run without displaying the plots:

```bash
python ca_project.py --image photo.png --no-show
```

The program automatically creates an `outputs` folder containing the processed images, simulation results, graphs, statistics, and animation.

To create the extra report figures and checks, run this after `ca_project.py`:

```bash
python report_data.py
```

## Limitations

- The project works with binary images only.
- A fixed threshold of 0.5 is used.
- The experiments use synthetic test data.
- Real-world ground truth evaluation is not included.
- Program execution speed was not measured.

## Future Improvements

Possible future improvements include:

- Adding the Closing morphological operation.
- Testing the model on real-world images.
- Adding more structuring elements.
- Measuring execution time for larger images.

## Conclusion

This project demonstrates that morphological operations such as erosion, dilation, and opening can be successfully represented using synchronous Cellular Automata rules.

The implemented operations produced results matching the SciPy reference in the tested cases.

Conway's Game of Life was also simulated to demonstrate the behaviour of cellular automata over multiple generations.

Overall, the project connects Modeling and Simulation with practical Digital Image Processing concepts.

---

**Project:** CA Morphology – Game of Life as a Morphological Operator

**Courses:** Modeling & Simulation and Image Processing

**Semester:** Fall 2026–2027