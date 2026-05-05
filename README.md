# Elite Grade Analytics

> A desktop-based academic performance tracker built with Python — calculate GPA, analyze subject-wise marks, and generate official transcripts instantly.

---

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Running the App](#running-the-app)
- [How It Works](#how-it-works)
  - [Grade & GPA Scale](#grade--gpa-scale)
  - [GPA Calculation](#gpa-calculation)
  - [Percentage Calculation](#percentage-calculation)
- [Project Structure](#project-structure)
- [Output Files](#output-files)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

**Elite Grade Analytics** is a lightweight, fully offline desktop application designed for students and educators. It accepts subject names, marks, and credit hours as input, then automatically computes your cumulative GPA, overall percentage, and produces a formatted academic transcript — all from a clean, intuitive GUI.

Whether you're tracking a single semester or maintaining ongoing records, Elite Grade Analytics has you covered with persistent CSV export and real-time bar chart visualization.

---

## Features

| Feature | Description |
|---|---|
| **GPA Calculator** | Weighted GPA based on credit hours per subject |
| **Performance Graph** | Bar chart visualization of marks across subjects |
| **Transcript Generator** | Formatted, scrollable transcript window |
| **CSV Export** | Appends results to `student_results.csv` for record-keeping |
| **Dynamic Subjects** | Add as many subjects as needed at runtime |
| **Input Validation** | Rejects invalid marks, empty fields, and negative credit hours |

---

## Tech Stack

- **Language:** Python 3.x
- **GUI Framework:** [Tkinter](https://docs.python.org/3/library/tkinter.html) (standard library)
- **Charting:** [Matplotlib](https://matplotlib.org/)
- **Data Export:** [CSV](https://docs.python.org/3/library/csv.html) (standard library)

---

## Getting Started

### Prerequisites

Make sure you have **Python 3.7+** installed. You can check with:

```bash
python --version
```

You will also need `matplotlib`. All other dependencies are part of Python's standard library.

### Installation

1. **Clone the repository**

```bash
git clone https://github.com/mahadsulaimankhan/elite-grade-analytics.git
cd elite-grade-analytics
```

2. **Install required packages**

```bash
pip install matplotlib
```

> **Tip:** It is recommended to use a virtual environment:
> ```bash
> python -m venv venv
> source venv/bin/activate        # macOS/Linux
> venv\Scripts\activate           # Windows
> pip install matplotlib
> ```

### Running the App

```bash
python grade_analytics.py
```

The GUI window will open immediately. Three subject slots are pre-loaded by default.

---

## How It Works

### Grade & GPA Scale

| Marks Range | Grade | GPA Points |
|---|---|---|
| 90 - 100 | A+ | 4.0 |
| 80 - 89 | A | 4.0 |
| 75 - 79 | B+ | 3.5 |
| 70 - 74 | B | 3.0 |
| 65 - 69 | C+ | 2.5 |
| 60 - 64 | C | 2.0 |
| 50 - 59 | D | 1.0 |
| Below 50 | F | 0.0 |

### GPA Calculation

GPA is calculated using the **weighted average** method based on credit hours:

```
GPA = Sum(GPA Points x Credit Hours) / Sum(Credit Hours)
```

**Example:**

| Subject | Marks | Grade | GPA | Credit Hours | Quality Points |
|---|---|---|---|---|---|
| Mathematics | 85 | A | 4.0 | 3 | 12.0 |
| Physics | 72 | B | 3.0 | 2 | 6.0 |
| English | 65 | C+ | 2.5 | 1 | 2.5 |
| **Total** | | | | **6** | **20.5** |

```
Final GPA = 20.5 / 6 = 3.42
```

### Percentage Calculation

```
Percentage = (Sum of All Marks / (Number of Subjects x 100)) x 100
```

---

## Project Structure

```
elite-grade-analytics/
|
|-- grade_analytics.py       # Main application file
|-- student_results.csv      # Auto-generated results log (created on first run)
|-- README.md                # Project documentation
```

---

## Output Files

### `student_results.csv`

All results are **appended** (not overwritten) to this file after each calculation, making it suitable for multi-semester tracking.

**Format:**

```
Subject, Marks, Credit Hours, Grade, GPA
Mathematics, 85.0, 3.0, A, 4.0
Physics, 72.0, 2.0, B, 3.0
English, 65.0, 1.0, C+, 2.5

Final GPA, 3.42
Percentage, 74.0
```

### Transcript Window

A dedicated popup window displays a formatted, scrollable academic transcript with all subjects, grades, credit hours, and final GPA.

### Performance Graph

A matplotlib bar chart opens automatically showing marks per subject for a quick visual overview of academic performance.

---

## Contributing

Contributions are welcome! Here's how to get started:

1. Fork the repository
2. Create a new branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m "Add: your feature description"`
4. Push to your branch: `git push origin feature/your-feature-name`
5. Open a Pull Request

Please ensure your code follows the existing style and includes comments where appropriate.

**Potential enhancements:**
- Student name and ID fields
- Semester selector and multi-semester GPA tracking
- PDF transcript export
- Dark mode UI theme
- Grade prediction / target GPA calculator

---

## License

This project is licensed under the **MIT License** — feel free to use, modify, and distribute it with attribution.

---

<div align="center">
  Developed by <strong>Sohail Khan</strong>
</div>
