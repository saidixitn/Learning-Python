# Setup

You can read the lessons on the website and run their examples without installing anything. For the practice exercises and projects, you need Python on your own computer. Do these steps once, before Day 1. They take about 30 minutes.

Each step has instructions for **Windows** and **macOS**. Follow the ones for your computer.

---

## 1. Open a Terminal

A **terminal** is a window where you type commands and press `Enter` to run them. You use it in every step below.

- **Windows:** press the `Windows` key, type `PowerShell`, and select **Windows PowerShell**.
- **macOS:** press `Cmd + Space`, type `Terminal`, and press `Enter`.

In this course, a box marked `powershell` holds a command for the terminal. Type it exactly, then press `Enter`.

---

## 2. Install Python

**Windows**

1. Open python.org/downloads/windows in your browser.
2. Under the latest Python 3 release, select **Windows installer (64-bit)**. On a laptop with an ARM processor, select **Windows installer (ARM64)** instead.
3. Open the downloaded file.
4. On the first screen, tick **Add python.exe to PATH** at the bottom. Without it, the `python` command does not work in the terminal.
5. Select **Install Now** and wait for **Setup was successful**. Then select **Close**.

**macOS**

1. Open python.org/downloads in your browser and select the yellow **Download Python 3.x.x** button.
2. Open the downloaded `.pkg` file and select **Continue**, **Agree** and **Install** until it finishes. Enter your Mac password if asked.
3. A Finder window opens with the Python folder. Double-click **Install Certificates.command**. This lets Python download data from websites, which you need on Day 15. A terminal window opens and prints some lines. Close it when it ends.

**Check that it worked.** Close the terminal, open a new one (step 1), and type:

```powershell
python --version
```

On macOS, type `python3 --version` instead.

**Success looks like** a version number of 3.12 or higher, for example:

```
Python 3.14.4
```

**If it fails:**

- Windows says `python is not recognized` or opens the Microsoft Store: run the installer again, choose **Modify** or uninstall and reinstall, and make sure **Add python.exe to PATH** is ticked. Then open a new terminal.
- macOS shows an older version such as `Python 3.9`: this is the version that comes with macOS. Check that the installer finished, then open a new terminal and try again.

**On macOS, use `python3` wherever this course writes `python`**, and use forward slashes `/` in folder paths where the course shows backslashes `\`.

---

## 3. Install VS Code

VS Code is a free **code editor**: a program for writing and running code.

1. Open code.visualstudio.com and select the download button for your system.
2. Install it:
   - **Windows:** open the downloaded file, accept the agreement, and select **Next** on each screen, then **Install** and **Finish**.
   - **macOS:** open the downloaded file and drag **Visual Studio Code** into the **Applications** folder.
3. Open VS Code. On the left edge there is a column of icons. Select the **Extensions** icon (four small squares).
4. In the search box, type `Python`. Select the extension named **Python** published by **Microsoft**, and select **Install**.

---

## 4. Turn Off AI Code Completion

If VS Code has GitHub Copilot or any other AI completion tool installed, turn it off for the length of this course:

- Select the Copilot icon in the status bar at the bottom of the window and choose **Disable completions**, or
- Open Extensions, find Copilot, and select **Disable**.

**Why:** when a tool writes your code, you skip the thinking that builds skill. You can turn it on again after Day 30.

---

## 5. Install Git and Create a GitHub Account

**Git** records the history of your files. **GitHub** is a website that keeps a copy of that history online. You save your work to GitHub at the end of each day. Day 12 explains Git in detail; for now, follow the steps below.

**Install Git**

- **Windows:** open git-scm.com/downloads, select **Windows**, and download the installer. Open it and select **Next** on every screen (the default choices are correct), then **Install** and **Finish**.
- **macOS:** in the terminal, type `git --version`. If Git is missing, macOS offers to install the **command line developer tools**. Select **Install** and wait for it to finish.

Close the terminal and open a new one. Check:

```powershell
git --version
```

**Success looks like** `git version 2.` followed by more numbers.

**Create a GitHub account.** Go to github.com and select **Sign up**. The free plan is sufficient for this course.

**Tell Git who you are.** Type these two commands, with your own name and the email address of your GitHub account inside the quotes:

```powershell
git config --global user.name "Your Name"
```

```powershell
git config --global user.email "you@example.com"
```

These commands print nothing when they succeed.

---

## 6. Get Your Own Copy of the Course

You need your own copy of the course on GitHub, to save your work, and a copy on your computer.

1. Sign in to GitHub and open github.com/saidixitn/Learning-Python.
2. Select **Fork** at the top right, then **Create fork**. GitHub creates `github.com/YOUR-USERNAME/Learning-Python`, a copy that belongs to you.
3. In the terminal, move into your Documents folder:

   ```powershell
   cd ~/Documents
   ```

4. Download your copy. Replace `YOUR-USERNAME` with your GitHub username:

   ```powershell
   git clone https://github.com/YOUR-USERNAME/Learning-Python.git
   ```

**Success looks like** a few lines ending in `done.`, and a new folder `Documents/Learning-Python` on your computer.

If you do not want to use GitHub yet, select **Code > Download ZIP** on the course page. Unzip it into your Documents folder and rename the folder to `Learning-Python`. You can set up GitHub on Day 12.

---

## 7. Open the Course Folder in VS Code

1. In VS Code, select **File > Open Folder** and choose `Documents/Learning-Python`.
2. If VS Code asks whether you trust the authors of the files in this folder, select **Yes, I trust the authors**.
3. Open the terminal with **View > Terminal** (shortcut: `` Ctrl + ` ``, the key above `Tab`). It opens at the bottom, already inside the `Learning-Python` folder. Use this terminal from now on.

The file list on the left shows the course folders. To read a `.md` file with its formatting, open it and press `Ctrl + Shift + V` (`Cmd + Shift + V` on macOS).

---

## 8. Run a Test Script

1. In the file list, open `week-1-basics`, then `day-01-hello-python`. Right-click the `my-code` folder and select **New File**. Name it `test.py`.
2. Type this line into the file and save it with `Ctrl + S` (`Cmd + S` on macOS):

   ```python
   print("Setup complete")
   ```

3. In the VS Code terminal, move into the folder and run the file.

   Windows:

   ```powershell
   cd week-1-basics\day-01-hello-python\my-code
   python test.py
   ```

   macOS:

   ```powershell
   cd week-1-basics/day-01-hello-python/my-code
   python3 test.py
   ```

**Success looks like** this line in the terminal:

```
Setup complete
```

If you see `No such file or directory` or `can't open file`, check that you saved the file and that its name is exactly `test.py`.

To go back to the main `Learning-Python` folder later, type `cd ../../..` (three levels up).

---

## 9. Save Your Work to GitHub Each Day

At the end of each day, run these commands in the main `Learning-Python` folder. Change the message to match the day.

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
| `git add .` | Selects all changed files for the next commit (this is called staging) |
| `git commit -m "..."` | Records a snapshot of the selected files with a message |
| `git push` | Uploads your commits to your copy on GitHub |

The first time you push, a window asks you to sign in to GitHub. Follow the steps in your browser. Then refresh your page on GitHub to see your files.

Your fork is public, so never put passwords or API keys in your code.

On the website, also select **Mark day complete** at the end of each day. With a free account, your progress is saved and shown on the People board.

Next: [HOW-TO-STUDY.md](HOW-TO-STUDY.md)
