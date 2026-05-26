# Python Installation and VS Code Setup

A beginner-friendly guide to installing Python and setting it up with Visual Studio Code (VS Code), along with a simple Python script to verify your setup.

---

## 📹 Video Walkthrough

A full video tutorial is included in this repository: **`Python installation.mov`**

It covers:
- Downloading and installing Python
- Installing VS Code
- Setting up the Python extension in VS Code
- Running your first Python script

---

## 📋 Prerequisites

- A computer running **Windows**, **macOS**, or **Linux**
- Internet connection (for downloads)

---

## 🐍 Step 1: Install Python

### Windows
1. Go to [https://www.python.org/downloads/](https://www.python.org/downloads/)
2. Click **"Download Python"** (latest version)
3. Run the installer
4. ✅ **Check "Add Python to PATH"** before clicking Install
5. Click **Install Now**

### macOS
1. Go to [https://www.python.org/downloads/](https://www.python.org/downloads/)
2. Download the macOS installer and run it
3. Follow the on-screen instructions

   Or use Homebrew:
   ```bash
   brew install python
   ```

### Linux (Ubuntu/Debian)
```bash
sudo apt update
sudo apt install python3 python3-pip
```

### ✅ Verify Installation
Open a terminal and run:
```bash
python --version
# or
python3 --version
```
You should see something like: `Python 3.x.x`

---

## 💻 Step 2: Install Visual Studio Code

1. Go to [https://code.visualstudio.com/](https://code.visualstudio.com/)
2. Download the installer for your OS
3. Run the installer and follow the prompts

---

## 🔌 Step 3: Install the Python Extension in VS Code

1. Open VS Code
2. Click the **Extensions** icon in the left sidebar (or press `Ctrl+Shift+X` / `Cmd+Shift+X`)
3. Search for **"Python"**
4. Click **Install** on the extension by **Microsoft**

---

## ▶️ Step 4: Run the Python Script

1. Open VS Code
2. Open the project folder: **File → Open Folder** → select this folder
3. Open `hello.py`
4. Click the **▶ Run** button (top right) or press `F5`
5. In the terminal at the bottom, you should see:

```
Hello Team!
```

Or run it directly from the terminal:
```bash
python hello.py
# or
python3 hello.py
```

---

## 🧪 Running the Tests

This project includes a test file to verify `hello.py` works correctly.

### Install pytest (if not already installed)
```bash
pip install pytest
```

### Run the tests
```bash
pytest test_hello.py -v
```

Expected output:
```
test_hello.py::test_hello_output PASSED
test_hello.py::test_hello_is_string PASSED
```

---

## 📁 Project Structure

```
.
├── hello.py                  # Simple Python script
├── test_hello.py             # Unit tests for hello.py
├── Python installation.mov   # Video walkthrough
└── README.md                 # This file
```

---

## 🛠️ Troubleshooting

| Problem | Solution |
|--------|----------|
| `python` not found | Use `python3` instead, or re-install with PATH option checked |
| Extension not working | Select interpreter: `Ctrl+Shift+P` → "Python: Select Interpreter" |
| Permission error on Linux | Prefix command with `sudo` |

---

## 📄 License

This project is open source and available for educational use.
