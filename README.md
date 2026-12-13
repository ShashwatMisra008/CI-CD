# Billing & Senior Discount Calculator (CI/CD Pipeline)

A Python project with unit testing, an interactive Streamlit web UI, and automated GitHub Actions CI/CD on pushes and pull requests to `main`.

## Features

* **Core Billing & Discount Logic (`app.py`)**
  * Calculates total bills from unit price and quantity (`calculate_bill`)
  * Checks customer eligibility based on age (`check_customer`, eligible at age `18` and above)
  * Computes percentage discounts (`discounted_price`) and applies a **20% senior citizen discount** for customers older than `60` (`calculate_final_price`)
  * Validates inputs and raises `ValueError` for negative prices, quantities, or ages, and out-of-range discounts
* **Interactive Visual UI (`ui.py`)**
  * Streamlit interface for entering unit price, quantity, and customer age and viewing eligibility, total bill, discount savings, and final payable amount
* **Automated Testing & CI (`test_app.py`, `.github/workflows/tests.yml`)**
  * `pytest` unit tests covering billing, eligibility boundaries, senior discount rules, and invalid/negative inputs
  * GitHub Actions workflow (`Run Tests`) triggered automatically on `push` and `pull_request` events targeting `main`

## Project Structure

```text
.
├── .github/
│   └── workflows/
│       └── tests.yml     # GitHub Actions CI workflow running pytest
├── .gitignore            # Ignores Python and pytest cache directories
├── app.py                # Core billing, eligibility, and discount functions
├── requirements.txt      # Project dependencies
├── test_app.py           # Unit tests for app.py
└── ui.py                 # Streamlit web UI
```

## Setup & Installation

1. Clone the repository:

   ```bash
   git clone [https://github.com/ShashwatMisra008/CI-CD.git](https://github.com/ShashwatMisra008/CI-CD.git)
   cd CI-CD
   ```

2. Install dependencies:

   ```bash
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```

## Usage

### Run the Streamlit Visual App

```bash
python -m streamlit run ui.py
```

Open the local URL printed in your terminal (typically `http://localhost:8501`), enter the unit price, quantity, and age, and select **Calculate**.

### Run Unit Tests Locally

```bash
python -m pytest
```

## Continuous Integration (GitHub Actions)

Every push or pull request to the `main` branch runs `.github/workflows/tests.yml` on `ubuntu-latest`, sets up Python `3.12`, installs dependencies from `requirements.txt` (along with `pytest`), and executes `python -m pytest`.
