# Setup

Complete these steps once before Day 1. Total time: about 15 minutes.

## 1. Install Python

1. Go to python.org, open **Downloads**, and download **Python 3.12 or newer**.
2. Run the installer.
3. On the first screen, select **"Add Python to PATH"**. This option makes the `python` command available in the terminal. If you skip it, the command will not be found.
4. Select **Install Now**.

Verify the installation by opening PowerShell and running:

```powershell
python --version
```

The output should show a version number, for example `Python 3.13.2`.

---

## 2. Install VS Code

VS Code is a **code editor**: a program for writing and running code.

1. Download it from code.visualstudio.com and install it.
2. Open VS Code and select the **Extensions** icon on the left sidebar.
3. Search for **Python** and install the extension published by **Microsoft**.

---

## 3. Disable AI Code Completion

If VS Code has GitHub Copilot or any other AI completion tool installed, disable it for the duration of this course:

- Select the Copilot icon in the status bar and choose **Disable completions**, or
- Open Extensions, find Copilot, and select **Disable**.

**Reason:** when a tool completes your code, you skip the thinking that builds skill. You can enable it again after Day 30.

---

## 4. Open the Course Folder

1. In VS Code, select **File > Open Folder** and choose `Documents\Learning-Python`.
2. Open the integrated terminal with **View > Terminal** (shortcut: `` Ctrl + ` ``).

To read any `.md` file in its formatted form, open it and press `Ctrl + Shift + V`.

---

## 5. Run a Test Script

1. In `week-1-basics/day-01-hello-python/my-code/`, create a file named `test.py`.
2. Enter:

   ```python
   print("Setup complete")
   ```

3. In the terminal, run:

   ```powershell
   cd week-1-basics\day-01-hello-python\my-code
   python test.py
   ```

4. The terminal should display `Setup complete`.

---

## 6. Save Your Work to GitHub Daily

At the end of each day, run these commands from the main `Learning-Python` folder:

```powershell
git add .
```

```powershell
git commit -m "Complete Day 1"
```

```powershell
git push
```

| Command | Purpose |
|---|---|
| `git add .` | Stages all changed files, meaning they are selected for the next commit |
| `git commit -m "..."` | Records a snapshot of the staged files with a message |
| `git push` | Uploads your commits to GitHub |

Note: this repository is public, so never put passwords or API keys in your code.

Next: [HOW-TO-STUDY.md](HOW-TO-STUDY.md)
