import os
import subprocess

class GitOps:
    def git_push(self, folder_path: str, repo_name: str):
        """
        Initializes a git repo, adds all files, commits, and pushes to the specified remote.
        This assumes the folder exists.
        """
        original_cwd = os.getcwd()
        try:
            print(f"Initializing Git in {folder_path}...")
            os.chdir(folder_path)
            
            # Check if .git exists
            if not os.path.exists(".git"):
                subprocess.run(["git", "init"], check=True)
            
            # Add all files
            subprocess.run(["git", "add", "."], check=True)
            
            # Commit
            subprocess.run(["git", "commit", "-m", "Initial commit from Harish AI"], check=False) # Check=False in case nothing to commit
            
            # Rename branch to main
            subprocess.run(["git", "branch", "-M", "main"], check=True)
            
            # Add remote if not exists
            # We assume repo_name is the full URL or we construct it. 
            # If user provides just "project1", we might need more info or assume a base URL.
            # For this implementation, let's assume the user provides the full URL for simplicity 
            # OR we construct it if we know the username.
            remote_url = repo_name
            if not remote_url.startswith("http") and not remote_url.startswith("git@"):
                 # Assuming user provided just the name, and we don't know the username easily without config.
                 # Let's ask for full URL in the tool definition or assume it's the URL.
                 # But the prompt says "repo_name". Let's try to detect.
                 pass

            # Check if remote 'origin' exists
            result = subprocess.run(["git", "remote", "get-url", "origin"], capture_output=True, text=True)
            if result.returncode != 0:
                subprocess.run(["git", "remote", "add", "origin", remote_url], check=True)
            else:
                 print("Remote origin already exists. Skipping adding remote.")

            # Push
            print(f"Pushing to {remote_url}...")
            subprocess.run(["git", "push", "-u", "origin", "main"], check=True)
            print("Git push successful!")
            
        except subprocess.CalledProcessError as e:
            print(f"Git Error: {e}")
        except Exception as e:
            print(f"Error: {e}")
        finally:
            os.chdir(original_cwd)
