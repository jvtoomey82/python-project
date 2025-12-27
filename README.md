# python-project

Minimal Python 3 project scaffold.

## Setup (Windows PowerShell)

Create and activate a virtual environment, then install test deps:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Run

Run the package's CLI:

```powershell
python -m app
python -m app Alice
```

## Tests

Run the test suite with `pytest`:

```powershell
pytest -q
```

## Notes

- Recommended Python version: 3.8+
- VS Code: use the recommended extensions (`ms-python.python`, `ms-python.vscode-pylance`).
