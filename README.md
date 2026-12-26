<div align="center">

<img width="1344" height="756" alt="c24fbc33-7f83-4508-a42c-47d67e161ffa" src="https://github.com/user-attachments/assets/6f18b7e0-afc3-4505-baef-c1e4f87396a2" />
   

# Dice-Roller

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Status-Active-success)](#features)
[![License](https://img.shields.io/badge/License-MIT-yellow)](#license)

CLI 6-sided dice roller in Python with face counts, roll percentages, input validation, and target-roll mode.

</div>

## Features

- **Fixed-count rolling:** Roll a 6-sided die any number of times (or enter `0` to skip straight to target mode)
- **Frequency & percentage breakdown:** Displays exact counts and percentages for every face (`1`–`6`)
- **Target-roll mode:** Keep rolling until you hit a specific number (`1`–`6`) and track how many attempts it takes
- **Input validation:** Safely handles non-integer inputs and out-of-range numbers without crashing
- **Modular structure:** Organized into helper functions (`roll_counts`, `print_summary`, `roll_until_target`) with a `if __name__ == "__main__":` guard

## Quick Start

1. Clone the repository:
   ```bash
   git clone [https://github.com/twadhwacodes/Dice-Roller.git](https://github.com/twadhwacodes/Dice-Roller.git)
   cd Dice-Roller
