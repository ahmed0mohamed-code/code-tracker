# 🕒 Code Tracker Time-Lapse

A Python tool that generates an interactive HTML time-lapse of any file's Git history. See your code evolve commit by commit with a playable slider.

## 🚀 How It Works
The script uses `git log` to find every version of a specific file, extracts the code from those commits, and injects it into a beautiful web interface.

## 🛠️ Requirements
- **Python 3.x**
- **Git** (installed and added to your PATH)

## 📖 How to Use
1. Clone this repository or download the files.
2. Open your terminal in the project folder.
3. Run the script using the following format:
   ```cmd
   python codetracker.py "C:/Path/To/Your/Repo" "filename.ext"
4. Open the generated output_timelapse.html in your browser.