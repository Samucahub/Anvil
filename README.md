# Anvil

[![Python](https://img.shields.io/badge/Python-3.11+-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

**Anvil** is a cross-platform tool to automate the creation of binaries and scripts from Python projects.
It can build standalone executables, inspect projects, manage assets, and in the future, reconstruct executables into readable source code (reverse build).

---

## 🔨 Overview

Anvil is designed to be:

* **Cross-platform**: Windows, Linux (including Arch), macOS.
* **Predictable**: clear error messages, no unhandled tracebacks.
* **Modular**: separate build, inspect, and reverse build workflows.
* **Extensible**: easy to add support for new formats, build profiles, and assets.

It works as both a **developer CLI** and a tool for **CI/CD pipelines**.

---

## 📦 Current Features

### 1️⃣ Python Project Build

* Creates standalone binaries using **PyInstaller**.
* Supports build profiles:

  * `debug`: full logs, no strip.
  * `release`: optimized binary.
  * `slim`: optimized, smaller binary.
* Detects dynamic imports and generates hidden imports automatically.
* Packages **declared assets** via `anvil.toml`.
* Isolated in a **virtual environment**, compatible with PEP 668 on Linux.
* Works on Windows, Linux, and macOS.

---

### 2️⃣ Inspect Projects (`anvil inspect`)

* Lists:

  * Entry point
  * Detected imports
  * Declared dependencies
  * Hidden imports required
  * Declared assets
* Does **not build**; only analyzes the project.
* Helps detect issues before building.

---

### 3️⃣ Experimental Reverse Build (`anvil reverse`)

* Accepts **Windows `.exe` PyInstaller executables**.
* Detects PyInstaller signature and prepares for future extraction.
* Clearly warns about reconstruction fidelity:

  ```
  [anvil] reverse build (experimental)
  [anvil] best-effort reconstruction
  [anvil] source fidelity is NOT guaranteed
  ```
* Unsupported formats abort with a message.
* Extraction and decompilation not implemented yet.
* Future support: ELF (Linux), Mach-O (macOS).

---

## ⚙️ Installation

### Requirements

* **Python 3.11+**
* pip or pipx
* Windows: Python installed with pip available.
* Linux: Python 3, pip, pipx recommended.
* macOS: Python 3 installed via Homebrew or system Python.

---

### Via pipx (recommended)

```bash
pipx install -e .
pipx ensurepath  # add to PATH
```

### Via virtualenv (development)

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate     # Windows
pip install -e .
```

---

## 🗂️ Python Project Structure

Example project:

```
project/
├── main.py
├── requirements.txt
├── config.yaml
├── anvil.toml      # declared assets
└── dist/           # build output
```

### `anvil.toml` for Assets

```toml
[assets]
files = [
  "config.yaml",
  "templates/",
  "certs/ca.pem"
]
```

> Assets are optional but recommended for configuration, templates, or certificates.

---

## 🚀 CLI Usage

### 1️⃣ Build Project

```bash
# Default build (release)
anvil build .

# Legacy build (compatibility)
anvil -b .

# Build with specific profile
anvil build . --profile debug
anvil build . --profile slim
```

Expected output:

```
[anvil] target: linux
[anvil] language: python
[anvil] entrypoint: main.py
[anvil] profile: release
[anvil] creating isolated build environment
[anvil] installing pyinstaller
[anvil] installing dependencies from requirements.txt
[anvil] detected imports:
  - requests
  - json
[anvil] hidden imports required:
  - None
[anvil] building executable
[anvil] output ready at: dist/anvil
```

---

### 2️⃣ Inspect Project

```bash
anvil inspect .
```

Sample output:

```
[anvil] inspection report
[anvil] root: /home/user/project
[anvil] entrypoint: main.py
[anvil] detected imports:
  - requests
  - json
[anvil] declared dependencies:
  - requests
[anvil] hidden imports required:
  - None
[anvil] bundled assets:
  - config.yaml
[anvil] inspection complete
```

---

### 3️⃣ Experimental Reverse Build

```bash
anvil reverse app.exe
```

Expected output:

```
[anvil] reverse build (experimental)
[anvil] best-effort reconstruction
[anvil] source fidelity is NOT guaranteed
[anvil] detected PyInstaller executable
[anvil] extraction phase: pending
```

If the file is not a PyInstaller `.exe`:

```
[anvil] unsupported format (only .exe for now)
```

> Currently, only Windows `.exe` executables are supported.
> Linux (ELF) and macOS (Mach-O) support will be added in the future.

---

## 💡 Best Practices

* Only pass `.exe` files to `reverse`; directories are not supported.
* Always inspect before building (`anvil inspect .`) to catch potential issues.
* Use assets to include configurations and templates in your binary.
* Choose build profile according to needs:

  * `debug`: verbose logs
  * `release`: optimized binary
  * `slim`: smaller optimized binary

---

## 🔧 Internal Structure

* **CLI**: `cli.py` → dispatches to `build`, `inspect`, `reverse`.
* **Build Python**: `python_builder.py` → creates venv, installs deps, executes PyInstaller.
* **Inspector**: `inspect.py` → analyzes imports, declared deps, hidden imports, assets.
* **Reverse**: `reverse.py` → detects PyInstaller executables, prepares for future extraction.
* **Helpers**:

  * `venv.py` → create and manage virtual environments.
  * `requirements_parse.py` → parses `requirements.txt`.
  * `python_imports.py` → extracts static imports.
  * `anvil_config.py` → loads `anvil.toml` for assets.

---

## ✅ Current Status

* Cross-platform build is functional.
* Project inspection works.
* Assets are integrated.
* Build profiles supported.
* Reverse build detects PyInstaller `.exe` executables.
* CLI is robust and user-friendly.
* Architecture ready for future expansion.

---

## 🔮 Next Steps

1. Extract PyInstaller bundle (`MEIPASS`) to disk.
2. Automatic `.pyc → .py` decompilation.
3. Support for other binary formats (ELF, Mach-O).
4. Build caching and change detection.
5. Advanced fidelity reports.
6. Integration with native installers and packaging tools.
