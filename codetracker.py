import subprocess
import json
import sys
import os

# version 2

def run_git_command(command, cwd):
    """Executes a git command and returns the output."""
    try: 
        # Fix 1: result (singular) to match the return statement
        # Fix 2: stderr instead of suberr
        result = subprocess.run(
            command,
            cwd=cwd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=True
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        # Fix 3: ' '.join instead of ''.join for readability
        print(f"Git Error Executing {' '.join(command)}:")
        print(e.stderr)
        sys.exit(1)

def get_file_history(repo_path, file_path):
    """Fetches the commit history and file content at each commit."""
    print(f"Analyzing history for: {file_path} in {repo_path}...")

    # Fix 4: Added % to the subject placeholder (%s)
    log_format = "%H|%an|%ad|%s"
    log_cmd = ["git", "log", f"--pretty=format:{log_format}", "--date=short", "--", file_path]
    log_output = run_git_command(log_cmd, repo_path)

    if not log_output:
        print("No history found for this file. Are you sure it's tracked by Git?")
        sys.exit(0) # Fix 5: sys.exit instead of sys.exist

    commits = []
    for line in log_output.split('\n'):
        parts = line.split('|', 3)
        if len(parts) == 4:
            commits.append({
                "hash": parts[0],
                "author": parts[1],
                "date": parts[2],
                "message": parts[3],
                "content": ""
            })
    
    commits.reverse()

    abs_file_path = os.path.abspath(os.path.join(repo_path, file_path))
    rel_file_path = os.path.relpath(abs_file_path, repo_path).replace('\\', '/')

    print(f"Found {len(commits)} commits. Fetching file states...")

    for i, commit in enumerate(commits):
        show_cmd = ["git", "show", f"{commit['hash']}:{rel_file_path}"]
        content = run_git_command(show_cmd, repo_path)
        commit["content"] = content
        print(f" [{i+1}/{len(commits)}] processed commit {commit['hash'][:7]}")

    return commits

def build_html(commits, template_path, output_path):
    """Injects the JSON data into the HTML template."""
    # Fix 6: Fixed spelling of template_path
    with open(template_path, 'r', encoding='utf-8') as f:
        html_content = f.read()

    json_data = json.dumps(commits)
    final_html = html_content.replace('/* INJECT_JSON_HERE */', json_data)

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(final_html)

    print(f"\nSuccess! Time-lapse generated at: {os.path.abspath(output_path)}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python timelapse.py <path_to_git_repo> <path_to_file>")
        print("Example: python timelapse.py ../my-project src/main.js")
        sys.exit(1)

    # Fix 7: Fixed spelling of directory and used underscore for target_file
    repo_directory = sys.argv[1]
    target_file = sys.argv[2]

    if not os.path.isdir(repo_directory):
        print(f"Error: directory '{repo_directory}' does not exist.")
        sys.exit(1)

    template_file = "code-tracker.html"
    output_file = "output_timelapse.html"

    if not os.path.exists(template_file): 
        print(f"Error: {template_file} not found in current directory.")
        sys.exit(1) # Fix 8: sys.exit

    commit_data = get_file_history(repo_directory, target_file)
    build_html(commit_data, template_file, output_file)