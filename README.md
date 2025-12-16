# Christmas Tree Animation

A festive, animated Christmas tree for your terminal, written in Python.

![Screenshot of the christmas tree animation](https://raw.githubusercontent.com/sreenathv/myProjects/main/christmastree/christmastree.png)

## Features

- Animated, colorful Christmas tree.
- Twinkling stars and rising balloons.
- A countdown to Christmas day!

## Prerequisites

- Python 3.8+
- [pipx](https://pypa.github.io/pipx/)

You can install `pipx` using pip:
```bash
pip install pipx
pipx ensurepath
```
*(You may need to restart your terminal after running `pipx ensurepath`)*

## Installation

The recommended way to install is using `pipx`.

1.  Clone this repository and navigate into the project's root directory (where `pyproject.toml` is located).
    ```bash
    git clone <repository_url>
    cd christmastree-project-root
    ```
2.  Install using `pipx`:
    ```bash
    # This installs the application in an isolated environment
    # and makes the command available system-wide.
    pipx install .
    ```

### Alternative for Developers

If you intend to modify the source code, you can install the project in "editable" mode using `pip`.

1.  Navigate to the project's root directory.
2.  Install with `pip`:
    ```bash
    pip install -e .
    ```

## Usage

Once installed (with either `pipx` or `pip`), you can run the animation with a single command:

```bash
christmastree
```

Press `q` or `Ctrl+C` to exit the animation at any time.
