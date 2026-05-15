🕒 ## Git Code Tracker: Interactive Time-Lapse
Git Code Tracker is a Python-based utility that transforms your file's Git history into an interactive, playable web experience. It allows you to visualize how your code evolved over time using a slider, syntax highlighting, and commit-by-commit playback.

🚀## Features
Automatic History Extraction: Uses Git logs to pull every version of a specific file from your repository's history.

Interactive UI: A custom-built HTML dashboard featuring a timeline slider, "Play/Pause" animations, and navigation buttons.

Syntax Highlighting: Beautiful, readable code rendering powered by Highlight.js.

Meta Data Tracking: Displays the author, date, and commit message for every change in the timeline.

🛠️ ##  Requirements
Python 3.x: The core logic is written in Python.

Git: Must be installed and configured in your system environment (PATH).

A Git Repository: The tool needs an initialized repository (git init) with at least one commit to generate data.

📂 ## Project Structure
codetracker.py: The Python engine that processes Git data.

code-tracker.html: The web template used to generate the interactive output.

output_timelapse.html: The final generated file containing your code's history.

📖 ## How to Use
1. Initialize your repository
If you haven't already, ensure your project is a Git repo and has commits:

DOS
git init
git add .
git commit -m "Initial commit"
2. Run the Generator
Open your terminal in the project folder and run the script by providing the path to the repository and the specific file you want to track:

DOS
python codetracker.py "D:/path/to/your/project" "yourfilename.py"
3. View the Result
Open the newly created output_timelapse.html in any modern web browser (Chrome, Firefox, Edge).

🖥️ ## Technologies Used
Python: Handles subprocess calls to the Git CLI and JSON data injection.

JavaScript (ES6+): Powers the interactive timeline and DOM updates.

CSS3: Custom dark-themed UI.

Highlight.js: Provides syntax highlighting for various programming languages.

⚠️ ## Important Configuration
The script looks for a specific anchor in the HTML template to inject data. Ensure your code-tracker.html contains this exact line:

JavaScript
const commitData = /* INJECT_JSON_HERE */;
Note: Do not modify the text inside the comment, as the Python script uses it as a placeholder.

👤 ## Author
Ahmed Abdul-Tawab

Project created for tracking software development progress.
