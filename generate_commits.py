#!/usr/bin/env python3
"""
Script to generate 100 commits to the git repository.
Each commit increments a counter in a file.
"""

import subprocess
import os

def run_command(cmd, cwd=None):
    """Run a shell command and return the result."""
    result = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
    return result.returncode, result.stdout, result.stderr

def main():
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    counter_file = os.path.join(repo_dir, "COMMIT_COUNTER.txt")
    
    # Initialize counter file
    with open(counter_file, 'w') as f:
        f.write("0\n")
    
    # Create initial commit
    run_command(f'git add "{counter_file}"', cwd=repo_dir)
    run_command('git commit -m "Initialize commit counter"', cwd=repo_dir)
    
    # Generate 100 commits
    for i in range(1, 101):
        # Update counter file
        with open(counter_file, 'w') as f:
            f.write(f"{i}\n")
        
        # Stage the file
        run_command(f'git add "{counter_file}"', cwd=repo_dir)
        
        # Create commit
        commit_msg = f"Commit #{i}: Increment counter to {i}"
        returncode, stdout, stderr = run_command(
            f'git commit -m "{commit_msg}"',
            cwd=repo_dir
        )
        
        if returncode == 0:
            print(f"✓ Created commit {i}/100")
        else:
            print(f"✗ Failed to create commit {i}: {stderr}")
    
    print("\n✓ Successfully created 100 commits!")
    
    # Show git log summary
    _, stdout, _ = run_command('git log --oneline | head -20', cwd=repo_dir)
    print("\nLatest commits:")
    print(stdout)

if __name__ == "__main__":
    main()
