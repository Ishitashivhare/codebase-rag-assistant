import os
import shutil
import subprocess
import zipfile
import requests
from pathlib import Path
from io import BytesIO

GITHUB_CACHE_DIR = "github_repos"

def clone_github_repo(github_url):
    """Clone a GitHub repository to a local cache directory.
    
    Uses git if available, falls back to downloading ZIP file.
    
    Args:
        github_url: Full GitHub URL (e.g., https://github.com/user/repo)
        
    Returns:
        Path to the cloned repository
    """
    # Extract repo name from URL
    repo_name = github_url.rstrip("/").split("/")[-1].replace(".git", "")
    
    # Create cache directory if it doesn't exist
    if not os.path.exists(GITHUB_CACHE_DIR):
        os.makedirs(GITHUB_CACHE_DIR)
    
    repo_path = os.path.join(GITHUB_CACHE_DIR, repo_name)
    
    # Check if already cloned
    if os.path.exists(repo_path):
        print(f"Repository already cloned at {repo_path}. Using cached version.")
        return repo_path
    
    # Validate GitHub URL
    if "github.com" not in github_url.lower():
        raise ValueError("Please provide a valid GitHub URL (e.g., https://github.com/user/repo)")
    
    try:
        print(f"Cloning {github_url}...")
        
        # Try using git first
        try:
            if not github_url.endswith(".git"):
                github_url_git = github_url + ".git"
            else:
                github_url_git = github_url
            
            subprocess.run(
                ["git", "clone", "--depth", "1", github_url_git, repo_path],
                check=True,
                capture_output=True,
                timeout=60
            )
            print(f"Successfully cloned to {repo_path}")
            return repo_path
        except FileNotFoundError:
            print("Git not found. Using ZIP download method...")
            # Fall back to ZIP download
            return _download_github_as_zip(github_url, repo_name, repo_path)
        
    except subprocess.CalledProcessError as e:
        print("Git clone failed. Trying ZIP download...")
        return _download_github_as_zip(github_url, repo_name, repo_path)
    except subprocess.TimeoutExpired:
        raise Exception("Repository clone timed out. Repository may be too large.")


def _download_github_as_zip(github_url, repo_name, repo_path):
    """Download GitHub repository as ZIP file and extract it.
    
    Args:
        github_url: GitHub repository URL
        repo_name: Name of the repository
        repo_path: Where to extract the repository
        
    Returns:
        Path to the extracted repository
    """
    try:
        # Extract owner and repo name from URL
        github_url_clean = github_url.rstrip("/").replace(".git", "")
        parts = github_url_clean.split("/")
        owner = parts[-2]
        repo = parts[-1]
        
        # Build ZIP download URL (try main branch first, then master)
        zip_urls = [
            f"https://github.com/{owner}/{repo}/archive/refs/heads/main.zip",
            f"https://github.com/{owner}/{repo}/archive/refs/heads/master.zip"
        ]
        
        zip_data = None
        branch_name = None
        
        for zip_url in zip_urls:
            print(f"Downloading from: {zip_url}")
            try:
                response = requests.get(zip_url, timeout=60)
                if response.status_code == 200:
                    zip_data = response.content
                    branch_name = zip_url.split("/")[-1].replace(".zip", "")
                    break
            except requests.RequestException:
                continue
        
        if zip_data is None:
            raise Exception(f"Failed to download repository. Check the URL and try again.")
        
        print(f"Downloaded {len(zip_data) / (1024*1024):.2f}MB. Extracting...")
        
        # Extract ZIP file
        with zipfile.ZipFile(BytesIO(zip_data)) as zip_ref:
            # Get the top-level folder name from the ZIP
            top_level = zip_ref.namelist()[0].split("/")[0]
            zip_ref.extractall(GITHUB_CACHE_DIR)
            
            # Rename extracted folder to repo_name
            extracted_path = os.path.join(GITHUB_CACHE_DIR, top_level)
            if extracted_path != repo_path:
                if os.path.exists(repo_path):
                    shutil.rmtree(repo_path)
                os.rename(extracted_path, repo_path)
        
        print(f"Successfully extracted to {repo_path}")
        return repo_path
        
    except requests.RequestException as e:
        raise Exception(f"Failed to download repository: {str(e)}. Check your internet connection.")
    except zipfile.BadZipFile:
        raise Exception("Downloaded file is not a valid ZIP. Repository may not exist.")
    except Exception as e:
        raise Exception(f"Error extracting repository: {str(e)}")


def remove_github_cache(repo_name=None):
    """Remove cached GitHub repositories.
    
    Args:
        repo_name: Specific repo to remove. If None, removes all cached repos.
    """
    if repo_name:
        repo_path = os.path.join(GITHUB_CACHE_DIR, repo_name)
        if os.path.exists(repo_path):
            shutil.rmtree(repo_path)
            print(f"Removed cached repository: {repo_name}")
    else:
        if os.path.exists(GITHUB_CACHE_DIR):
            shutil.rmtree(GITHUB_CACHE_DIR)
            print("Cleared all GitHub cache")


def list_cached_repos():
    """List all cached GitHub repositories."""
    if not os.path.exists(GITHUB_CACHE_DIR):
        return []
    
    return [d for d in os.listdir(GITHUB_CACHE_DIR) 
            if os.path.isdir(os.path.join(GITHUB_CACHE_DIR, d))]


def get_repo_info(github_url):
    """Extract repository information from GitHub URL.
    
    Args:
        github_url: Full GitHub URL
        
    Returns:
        Dictionary with repo name, owner, and URL
    """
    url = github_url.rstrip("/").replace(".git", "")
    parts = url.split("/")
    
    return {
        "owner": parts[-2],
        "name": parts[-1],
        "url": github_url,
        "cache_name": parts[-1]
    }
