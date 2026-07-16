# Oneshot Timer

![Timer Action](timer.jpg)

A highly portable and completely customizable Python countdown timer designed for Linux desktops. 

**Key Features:**
- **Frameless & Always-On-Top**: Designed as a sleek, borderless widget that floats above your other windows so you never lose track of time.
- **Highly Customizable**: Modify colors, sizes, and layout profiles directly from the command line.
- **Extensible**: Execute custom Python scripts or bash commands the exact moment the timer reaches zero.
- **Zero Jitter**: Built with a monospace font display and elegant time scaling to ensure your widget never jumps or shifts around on the screen.

## Installation

### From Source (Local)
To run or install this package from the source directory, you can use pip:
```bash
# Install in editable mode so changes to source are immediately reflected
pip install -e .
```

### Building a Wheel / Egg for PyPI
If you want to package this utility into a modern wheel (`.whl`) or source distribution (`.tar.gz`) to publish to your team's internal PyPI repository:

1. Ensure the `build` package is installed:
   ```bash
   pip install build
   ```
2. Run the build command from the root of the project (where `pyproject.toml` is located):
   ```bash
   python -m build
   ```
3. This will create a `dist/` directory containing the `.whl` and `.tar.gz` files. You can upload these to your PyPI repo using tools like `twine`:
   ```bash
   pip install twine
   twine upload --repository-url https://your-internal-pypi-repo.com/ dist/*
   ```

## Usage

Once installed (either locally or via pip from your repo), the application is available globally as `oneshot-timer`. You can launch it from anywhere!

```bash
oneshot-timer -t 330 -e 60 --size standard --pos-name bottom-right
```

### Command Line Options

**Time Settings**
- `-t, --time`: Total countdown time in seconds (default: 300)
- `-e, --extend`: Amount of seconds to extend the timer by when clicking the button (default: 60). *Note: The extend amount is dynamically capped so it cannot exceed the total countdown time.*

**Appearance & Size**
- `--size`: Size profile of the window: `nano`, `tiny`, `small`, `standard`, `large`, `jumbo` (default: `standard`)
- `--bg-color`: Background color (hex string or named color, default: `#1e1e2e`)
- `--text-color`: Text color (hex string or named color, default: `#d97706` (burnt orange))
- `--border-color`: Border color (hex string or named color, default: `#3f3f46`)
- `--border-width`: Border width in pixels (default: 1)

**Positioning**
- `--pos-name`: Position preset: `top-left`, `top-center`, `top-right`, `center-left`, `center`, `center-right`, `bottom-left`, `bottom-center`, `bottom-right`.
- `--pos-x`: X coordinate to spawn at on the screen (requires `--pos-y`)
- `--pos-y`: Y coordinate to spawn at on the screen (requires `--pos-x`)

**Other**
- `--tooltip`: Text message to display when hovering your mouse over the widget.

## Acknowledgements

This project was built using the incredibly powerful [PyQt6](https://pypi.org/project/PyQt6/) framework, which provides the seamless cross-platform GUI components and frameless window management that make this utility possible.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
