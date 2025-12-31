 Repo Cloner

 ![1](1.png)

Clone all repositories you own or collaborate on from GitHub to a local (or network) folder using a single Python script.

 Overview
- Uses GitHub REST API to list repositories and clones them with `git`.
- Authenticates with a Personal Access Token (PAT) to avoid interactive prompts and to reach private repos.
- Default script location: [1.py](1.py).

 Prerequisites
- Python 3.8+ (for `requests`).
- Git installed and available in your PATH.
- Network or local folder accessible for the output path (e.g., `\\192.168.0.105\C_Drive\Users\Administrator\Desktop\Repos`).
- A GitHub PAT with at least `repo` and `read:org` scopes for private repos.

 Configure
Edit the config block near the top of [1.py](1.py) or set environment variables:

```bash
 Powershell example
$env:GITHUB_USERNAME="your-username"
$env:GITHUB_TOKEN="ghp_..."            keep this secret
$env:OUTPUT_DIR="C:\\path\\to\\Repos"
```

Suggested code changes (if you prefer env vars) inside [1.py](1.py):
- Read `USERNAME` from `os.getenv("GITHUB_USERNAME")`.
- Read `TOKEN` from `os.getenv("GITHUB_TOKEN")` and validate it is not empty.
- Read `OUTPUT_DIR` from `os.getenv("OUTPUT_DIR")` with a sane default.

Security tip: never commit tokens or logs containing token-injected URLs.

 Run
From the project directory:

```bash
python 1.py
```

The script will:
1) Fetch up to 100 repositories you own, collaborate on, or belong to via organizations.
2) Create `OUTPUT_DIR` if it does not exist.
3) Clone each repo (skipping ones that already exist).

 Troubleshooting
- Authentication errors: confirm the PAT scopes and that `TOKEN` is set.
- Network path issues: ensure the UNC path is reachable or switch to a local path first.
- Rate limits: GitHub applies API limits to tokens; retry after cooldown or reduce frequency.
