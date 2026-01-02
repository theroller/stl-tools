# STL Tools

A command-line toolkit for manipulating STL files, designed for 3D printing workflows. Quickly fix unit mismatches, scale models, rotate geometry, and batch process files - all from your terminal.

## What is stl-tools?

If you've ever downloaded an STL file that imports 10x too large in Fusion 360, or needed to quickly rotate a model before slicing, this toolkit is for you. It handles common STL preprocessing tasks so you can spend less time fixing imports and more time designing.

**Common use cases:**
- Fix unit mismatches (cm vs mm) from downloaded models
- Scale parts for fit testing or size adjustments
- Rotate models to optimal print orientation
- Batch process multiple files at once

## Available Commands

### `stl scale`
Scale an STL file by a given factor.
```bash
# Scale to 90% of original size
stl scale model.stl --factor 0.9

# Scale to 10% (fix 10x too large imports)
stl scale model.stl --factor 0.1

# Specify custom output name
stl scale model.stl -f 0.5 -o half_size.stl
```

**Options:**
- `--factor, -f`: Scale factor (default: 0.90)
- `--output, -o`: Output filename (default: `input_scaled_X.stl`)

---

### `stl convert`
Convert STL files between different units (cm, mm, inches).
```bash
# Fix Fusion 360 import issue (cm → mm)
stl convert model.stl --from-unit cm --to-unit mm

# Convert inches to millimeters
stl convert imperial_model.stl --from-unit in --to-unit mm

# Short form
stl convert model.stl --from cm --to mm -o fixed.stl
```

**Supported units:**
- `mm` - millimeters
- `cm` - centimeters  
- `in` - inches

**Options:**
- `--from-unit`: Source unit (default: cm)
- `--to-unit`: Target unit (default: mm)
- `--output, -o`: Output filename (default: `input_mm.stl`)

---

### `stl rotate`
Rotate an STL file around a specified axis.
```bash
# Rotate 90° around Z-axis (default)
stl rotate model.stl --degrees 90

# Rotate around X-axis
stl rotate model.stl --axis x --degrees 45

# Rotate 180° for upside-down print
stl rotate model.stl -d 180 -o flipped.stl
```

**Options:**
- `--axis`: Rotation axis - `x`, `y`, or `z` (default: z)
- `--degrees, -d`: Rotation angle in degrees (default: 90)
- `--output, -o`: Output filename (default: `input_rotated_X.stl`)

---

### `stl batch-scale`
Scale multiple STL files at once using glob patterns.
```bash
# Scale all STL files in current directory
stl batch-scale "*.stl" --factor 0.1

# Scale specific pattern
stl batch-scale "part_*.stl" -f 0.9

# Default pattern (all .stl files)
stl batch-scale
```

**Options:**
- `pattern`: File glob pattern (default: `*.stl`)
- `--factor, -f`: Scale factor (default: 0.90)

---

## Installation

### Install as Global Tool

Install once, use anywhere on your system:
```bash
cd /path/to/stl-tools
uv tool install .
```

Verify installation:
```bash
stl --help
which stl  # Should show ~/.local/bin/stl or similar
```

**Update after making changes:**
```bash
uv tool install --force .
```

**Uninstall:**
```bash
uv tool uninstall stl-tools
```

---

## Development

### Project Structure
```
stl-tools/
├── pyproject.toml       # Package configuration
├── README.md
└── stl_tools/           # Main package (underscore!)
    ├── __init__.py
    └── cli.py           # CLI commands
```

**Important:** The package directory must be `stl_tools/` (underscore), not `stl-tools/` (hyphen). Python doesn't allow hyphens in module names.

---

### Development Workflows

There are three main ways to develop with `stl-tools`, each with different trade-offs:

#### **Option 1: `uv run` (Recommended for Active Development)**

Run commands directly from source without installation. Changes are live immediately.
```bash
cd ~/scripts/stl-tools

# Run directly from source
uv run stl --help
uv run stl scale part.stl -f 0.1

# Edit cli.py
vim stl_tools/cli.py

# Changes apply immediately - no reinstall needed!
uv run stl --help
```

**Create a shell alias for convenience:**
```bash
# Add to ~/.zshrc or ~/.bashrc
alias stl='uv run --project ~/scripts/stl-tools stl'

# Now use 'stl' normally, always runs latest code
stl scale model.stl -f 0.9
```

**Pros:**
- ✅ Zero installation - just run
- ✅ Changes apply immediately
- ✅ Simple workflow
- ✅ Works from any directory (with alias)

**Cons:**
- ❌ Slightly slower startup (~100ms overhead)
- ❌ Requires being in project directory (without alias)

**Best for:** Day-to-day development when you're frequently editing code.

---

#### **Option 2: Editable Install (Like `npm link`)**

Install the package in development mode - similar to Node.js `npm link`.
```bash
cd ~/scripts/stl-tools

# Create virtual environment
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install in editable mode
uv pip install -e .

# Now 'stl' command uses your source code directly
stl --help

# Edit code
vim stl_tools/cli.py

# Changes are live immediately!
stl scale part.stl -f 0.1
```

**Activate the venv in new shells:**
```bash
cd ~/scripts/stl-tools
source .venv/bin/activate
```

**Or create a shell alias:**
```bash
# Add to ~/.zshrc or ~/.bashrc
alias stl-dev='source ~/scripts/stl-tools/.venv/bin/activate && stl'
```

**Pros:**
- ✅ Changes apply immediately
- ✅ Fast execution (no startup overhead)
- ✅ Works like `npm link`

**Cons:**
- ❌ Requires activating venv
- ❌ More setup steps

**Best for:** When you want fast execution during development and don't mind managing a venv.

---

#### **Option 3: Tool Install (Production Mode)**

Install as a global tool - requires reinstalling after each change.
```bash
cd ~/scripts/stl-tools

# Install as global tool
uv tool install .

# Command now available globally
cd ~/Downloads
stl scale part.stl

# After editing code, reinstall
cd ~/scripts/stl-tools
uv tool install --force .
```

**Pros:**
- ✅ Clean, isolated installation
- ✅ Works from anywhere
- ✅ No venv to manage

**Cons:**
- ❌ Must reinstall after every code change
- ❌ Slower development iteration

**Best for:** When you're done developing and want a stable installation, or for distributing to others.

---

### Comparison Table

| Method | Install Command | Changes Apply | Speed | Use Case |
|--------|----------------|---------------|-------|----------|
| `uv run` | None needed | Immediately | Slightly slower | Active development |
| Editable install | `uv pip install -e .` | Immediately | Fast | Development with venv |
| Tool install | `uv tool install .` | After reinstall | Fast | Production use |

---

### Recommended Development Setup

**For daily development, use `uv run` with an alias:**
```bash
# 1. Add to ~/.zshrc or ~/.bashrc
echo 'alias stl="uv run --project ~/scripts/stl-tools stl"' >> ~/.zshrc
source ~/.zshrc

# 2. Use normally from anywhere
cd ~/Downloads
stl scale model.stl -f 0.1

# 3. Edit code when needed
cd ~/scripts/stl-tools
vim stl_tools/cli.py

# 4. Test immediately
stl --help  # Uses latest code automatically
```

**When ready to "ship" a stable version:**
```bash
# Install as proper global tool
cd ~/scripts/stl-tools
uv tool install --force .

# Remove development alias if desired
# Now 'stl' uses the installed version
```

---

### Adding New Commands

Edit `stl_tools/cli.py` and add a new command:
```python
@cli.command()
@click.argument('input_file', type=click.Path(exists=True))
@click.option('--your-option', default='value', help='Description')
def your_command(input_file, your_option):
    """Your command description"""
    # Your implementation here
    click.echo(f"Processing {input_file}...")
```

**Test immediately (with `uv run` or editable install):**
```bash
stl your-command model.stl --your-option test
```

**Or reinstall (with tool install):**
```bash
uv tool install --force .
stl your-command --help
```

---

### Dependencies

Add new dependencies to `pyproject.toml`:
```toml
[project]
dependencies = [
    "trimesh>=4.0.0",
    "click>=8.1.0",
    "numpy>=1.24.0",  # Add new dependency
]
```

**Update installed dependencies:**
```bash
# If using uv run
uv sync  # Updates dependencies automatically

# If using editable install
uv pip install -e .  # Reinstalls with new deps

# If using tool install
uv tool install --force .  # Reinstalls with new deps
```

---

### Troubleshooting

**Command not found after `uv tool install`:**
```bash
# Check if tool is installed
uv tool list

# Find the executable location
which stl

# Add uv's bin directory to PATH
export PATH="$HOME/.local/bin:$PATH"
# Add to ~/.zshrc or ~/.bashrc to make permanent
```

**Changes not applying:**
- **Using `uv run`**: Should work immediately - check you're in the right directory
- **Using editable install**: Make sure venv is activated
- **Using tool install**: Did you forget to run `uv tool install --force .`?

**Import errors:**
```bash
# Make sure __init__.py exists
touch stl_tools/__init__.py

# Verify package structure
tree -L 2
# Should show stl_tools/ directory with __init__.py and cli.py
```

---

## Common Workflows

### Fix Fusion 360 Import (10x too large)
```bash
# Single file
stl convert downloaded_model.stl --from-unit cm --to-unit mm

# Batch fix all downloads
cd ~/Downloads
stl batch-scale "*.stl" --factor 0.1
```

### Prepare Model for Printing
```bash
# 1. Fix units
stl convert model.stl --from cm --to mm -o fixed.stl

# 2. Rotate to print orientation
stl rotate fixed.stl --axis x --degrees 90 -o printable.stl

# 3. Scale for fit testing
stl scale printable.stl --factor 0.5 -o test_fit.stl
```

### Process Multiple Files
```bash
# Scale all parts in a project
cd ~/3d-prints/project/
stl batch-scale "part_*.stl" --factor 0.95

# Convert all models to mm
for file in *.stl; do
    stl convert "$file" --from cm --to mm
done
```

---

## Shell Aliases (Optional)

Add common operations to your `~/.zshrc` or `~/.bashrc`:
```bash
# Quick unit fixes
alias fix-fusion='stl convert --from-unit cm --to-unit mm'
alias scale10='stl scale --factor 0.1'
alias scale90='stl scale --factor 0.9'
alias rotate90='stl rotate --degrees 90'

# Batch operations
fixall() {
    for f in *.stl; do
        stl convert "$f" --from-unit cm --to-unit mm
    done
}
```

**Usage:**
```bash
fix-fusion model.stl     # Quick cm→mm conversion
scale10 part.stl         # Quick 10% scale
fixall                   # Fix all STLs in folder
```

---

## Package vs Tool: Understanding the Difference

**Package name** (in `pyproject.toml`): `stl-tools` (hyphen)
- Used for distribution: `uv tool install stl-tools`
- Display name in tool lists
- PyPI package name (if published)

**Package directory**: `stl_tools/` (underscore)
- Python module name: `import stl_tools`
- Must be valid Python identifier (no hyphens!)
- Contains actual code

**Entry point** (in `pyproject.toml`):
```toml
[project.scripts]
stl = "stl_tools.cli:cli"
#       ^^^^^^^^^ module name (underscore)
```

This is a Python convention - hyphens for package names, underscores for module names.

---

## License

MIT

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes using `uv run` for development
4. Test thoroughly: `uv run stl your-new-command --help`
5. Submit a pull request

---

## Node.js Developers: Quick Reference

Coming from Node.js? Here's the translation:

| Node.js | Python (uv) | What it does |
|---------|-------------|--------------|
| `npm link` | `uv pip install -e .` or `uv run` | Development mode |
| `npm install -g` | `uv tool install .` | Install globally |
| `npm unlink` | `uv tool uninstall stl-tools` | Remove global install |
| `npm update -g` | `uv tool install --force .` | Update after changes |
| `npx` | `uvx stl-tools` | Run without installing |
| `package.json` → `bin` | `pyproject.toml` → `[project.scripts]` | CLI entry points |

**Key difference:** uv creates isolated environments per tool (like having separate `node_modules/` for each global package), preventing dependency conflicts.
