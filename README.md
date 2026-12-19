# The Maze Runner: Search the Safe Havens

## Overview

The Maze Runner is a Python implementation of Markov Decision Processes (MDPs) and value iteration. It models Thomas navigating table-based and grid-world environments with terminal rewards, movement noise, discounts, and living rewards.

The project includes:

- Q-value calculation
- Batch value iteration
- Optimal action policy selection
- Multiple grid layouts
- A cave MDP worked example
- Random and manual agents
- Text-based values, policies, and episode visualization
- Parameter experiments for the ridge/safe-haven scenario

## Tech Stack

- **Language:** Python 3
- **Libraries:** Python standard library only
- **Interface:** Command-line interface
- **Testing:** Built-in example checks in `examples.py`

## Prerequisites

- Python 3.8 or newer
- Git, if cloning the repository
- A terminal or command prompt

No third-party Python packages are required.

## Installation

1. Clone the repository:

   ```bash
   git clone <repository-url>
   cd Search-The-Safe-Heavens/safe_haven
   ```

2. Verify Python is available:

   ```bash
   python --version
   ```

3. Optionally create and activate a virtual environment:

   **Windows**

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   **macOS/Linux**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

No dependency installation is needed.

## Configuration

The main configurable values can be supplied through command-line arguments in `run.py`:

| Option | Description | Default |
| --- | --- | --- |
| `-a`, `--agent` | Agent type: `value`, `random`, or `manual` | `value` |
| `-g`, `--grid` | Grid layout or `run` for the cave MDP | `camp` |
| `-d`, `--discount` | Discount factor (`gamma`) | `0.9` |
| `-n`, `--noise` | Probability that the runner slips | `0.2` |
| `-r`, `--living-reward` | Reward for every move | `0.0` |
| `-i`, `--iterations` | Number of value iteration rounds | `100` |
| `-k`, `--episodes` | Number of policy episodes to run | `0` |
| `--seed` | Random seed | `0` |
| `-q`, `--qvalues` | Display Q-values | Disabled |
| `--answer 3X` | Load parameters from `analysis.py`, such as `3a` through `3e` | None |
| `--watch N` | Print the final `N` episodes step by step | `0` |

Available grid layouts are `camp`, `ridge`, and `glade`. Use `python run.py --list` to print the available environments.

The parameter experiments for the ridge grid are defined in `analysis.py`:

- `question3a()` - reach the canyon quickly
- `question3b()` - reach the close Berg by the risky route
- `question3c()` - reach the far Safe Haven by the safe route
- `question3d()` - reach the far Safe Haven by the risky route
- `question3e()` - remain in the Scorch without reaching a terminal state

## Usage

View all command-line options:

```bash
python run.py -h
```

Run value iteration on the camp grid:

```bash
python run.py -a value -g camp -i 100
```

Run 5 iterations and display Q-values:

```bash
python run.py -a value -g camp -i 5 -q
```

Use a negative living reward:

```bash
python run.py -a value -g camp -r -0.4
```

Follow the computed policy for 10 episodes:

```bash
python run.py -a value -g camp -k 10 --watch 1
```

Play the grid world manually with `n`, `e`, `s`, and `w`:

```bash
python run.py -a manual -g camp
```

Run the cave MDP example:

```bash
python run.py -a value -g run -i 3
```

Run a ridge parameter experiment:

```bash
python run.py -a value -g ridge --answer 3c
```

Run a random agent for 100 episodes:

```bash
python run.py -a random -g camp
```

## Running Tests

Run all built-in example checks:

```bash
python examples.py
```

Run only the Q-value checks:

```bash
python examples.py qvalues
```

Run only the value-iteration checks:

```bash
python examples.py value
```

The example script compares the implementation's results with known hand-calculated results and reports missing implementations, exceptions, or mismatches.

## Contributing

Contributions are welcome. Please use a focused, respectful workflow:

1. Fork the repository.
2. Create a feature branch:

   ```bash
   git checkout -b feature/your-change
   ```

3. Make a focused change and follow the existing code style.
4. Update or add example checks when behavior changes.
5. Run the example suite before submitting:

   ```bash
   python examples.py
   ```

6. Commit the change with a clear message and open a pull request describing the purpose and validation.
