import requests
import os
import sys

# --- CONFIGURATION ---
# Read from environment variables for security
USERNAME = os.getenv("GITHUB_USERNAME", "fytroy")
TOKEN = os.getenv("GITHUB_TOKEN")  # REQUIRED: Set this as an environment variable

# Your network path (using 'r' for raw string to fix the previous error)
OUTPUT_DIR = os.getenv("OUTPUT_DIR", r"\\192.168.0.105\C_Drive\Users\Administrator\Desktop\Repos")
# ---------------------

# Validate required configuration
if not TOKEN:
    print("ERROR: GITHUB_TOKEN environment variable is required.")
    print("Set it with: set GITHUB_TOKEN=your_token_here (Windows CMD)")
    print("Or: $env:GITHUB_TOKEN='your_token_here' (PowerShell)")
    sys.exit(1)

def clone_repos():
    # We now add headers to authenticate the request
    headers = {
        "Authorization": f"token {TOKEN}",
        "Accept": "application/vnd.github.v3+json"
    }

    # Fetching repos (limit increased to 100 per page)
    url = f"https://api.github.com/user/repos?per_page=100&affiliation=owner,collaborator,organization_member"
    
    print(f"Fetching repository list for user: {USERNAME}...")
    
    # Pass the headers here
    response = requests.get(url, headers=headers)
    
    if response.status_code != 200:
        print(f"Error: {response.status_code}")
        print(f"Message: {response.text}")
        return

    repos = response.json()
    print(f"Found {len(repos)} repositories.")
    
    if not os.path.exists(OUTPUT_DIR):
        try:
            os.makedirs(OUTPUT_DIR)
        except OSError as e:
            print(f"Error creating directory: {e}")
            return

    for repo in repos:
        # Use ssh_url if you have SSH keys set up, otherwise clone_url (HTTPS)
        # clone_url requires you to type a password unless you use a credential manager
        git_url = repo['clone_url'] 
        
        # Inject token into URL for automatic authentication (CAREFUL: Don't share logs containing this URL)
        # This format is: https://TOKEN@github.com/user/repo.git
        auth_clone_url = git_url.replace("https://", f"https://{TOKEN}@")

        repo_name = repo['name']
        target_folder = os.path.join(OUTPUT_DIR, repo_name)
        
        if os.path.exists(target_folder):
            print(f"Skipping {repo_name} (already exists)...")
        else:
            print(f"Cloning {repo_name}...")
            # We use the auth_clone_url so it doesn't ask for a password in the console
            os.system(f"git clone {auth_clone_url} {target_folder}")

if __name__ == "__main__":
    clone_repos()