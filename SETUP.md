# 🛠️ Setup — Do This Once (15 minutes)

## 1. Install Python

1. Go to **python.org** → Downloads → get **Python 3.12 or newer**.
2. Run the installer.
3. ⚠️ **Tick the box "Add Python to PATH"** at the bottom of the first screen. (Most people miss this. Then nothing works.)
4. Click **Install Now**.

**Check it worked.** Open PowerShell and type:

```powershell
python --version
```

You should see something like `Python 3.13.2`. ✅

---

## 2. Install VS Code (your code editor)

1. Download from **code.visualstudio.com** and install.
2. Open VS Code → click the **Extensions** icon on the left (4 small squares).
3. Search **Python** → install the one by **Microsoft**.

---

## 3. ⚠️ Turn OFF AI autocomplete (very important)

If VS Code has **GitHub Copilot** or any AI suggestion tool:

- Click the Copilot icon at the bottom right → **Disable completions**.
- Or go to Extensions → find Copilot → **Disable**.

**Why?** If AI finishes your lines, *your brain stops learning*. For 30 days, every character is yours.
You can turn it back on after Day 30.

---

## 4. Open this folder in VS Code

1. VS Code → **File → Open Folder** → choose `Documents\Learning-Python`.
2. Open the terminal inside VS Code: **View → Terminal** (or press `` Ctrl + ` ``).

---

## 5. Run your first file (test)

1. In `week-1-basics/day-01-hello-python/my-code/`, make a file called `test.py`.
2. Type:
   ```python
   print("Setup done!")
   ```
3. In the terminal:
   ```powershell
   cd week-1-basics\day-01-hello-python\my-code
   python test.py
   ```
4. You should see: `Setup done!` 🎉

---

## 6. Save your work to GitHub (every day)

At the end of each day, in the terminal from the main `Learning-Python` folder:

```powershell
git add .
git commit -m "Day 1 done"
git push
```

That's it. You're ready → [Read HOW-TO-STUDY.md](HOW-TO-STUDY.md)
