"""
Simple DVC and Git Version Control Workflow
MLOps Class Activity - FAST NUCES Islamabad
"""

import subprocess
import logging
import json
from datetime import datetime

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(message)s',
    handlers=[
        logging.FileHandler('activity.log'),
        logging.StreamHandler()
    ]
)

def run_cmd(cmd):
    """Run command and return output"""
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout.strip()

def get_git_hash():
    """Get current git commit hash"""
    return run_cmd("git rev-parse HEAD")

def get_dvc_hash():
    """Get DVC file hash"""
    import yaml
    with open('data.csv.dvc', 'r') as f:
        dvc_data = yaml.safe_load(f)
        return dvc_data['outs'][0]['md5']

def store_version(name):
    """Store version hashes"""
    git_hash = get_git_hash()
    dvc_hash = get_dvc_hash()
    
    logging.info(f"=== STORING {name.upper()} ===")
    logging.info(f"Git Hash: {git_hash}")
    logging.info(f"DVC Hash: {dvc_hash}")
    
    # Save to JSON
    try:
        with open('versions.json', 'r') as f:
            versions = json.load(f)
    except:
        versions = {}
    
    versions[name] = {
        "time": datetime.now().isoformat(),
        "git_hash": git_hash,
        "dvc_hash": dvc_hash
    }
    
    with open('versions.json', 'w') as f:
        json.dump(versions, f, indent=2)
    
    logging.info(f"{name} saved successfully!\n")
    return git_hash

def revert_to_version(name):
    """Revert to a specific version"""
    with open('versions.json', 'r') as f:
        versions = json.load(f)
    
    git_hash = versions[name]['git_hash']
    
    logging.info(f"=== REVERTING TO {name.upper()} ===")
    logging.info(f"Git Hash: {git_hash}")
    
    run_cmd(f"git checkout {git_hash}")
    run_cmd("dvc checkout")
    
    logging.info(f"Successfully reverted to {name}!\n")

def show_versions():
    """Display all stored versions"""
    try:
        with open('versions.json', 'r') as f:
            versions = json.load(f)
        
        logging.info("=== ALL VERSIONS ===")
        for name, data in versions.items():
            logging.info(f"\n{name}:")
            logging.info(f"  Time: {data['time']}")
            logging.info(f"  Git: {data['git_hash'][:8]}...")
            logging.info(f"  DVC: {data['dvc_hash'][:8]}...")
        logging.info("")
    except:
        logging.info("No versions stored yet.\n")

if __name__ == "__main__":
    logging.info("\n" + "="*60)
    logging.info("DVC & GIT VERSION CONTROL - CLASS ACTIVITY")
    logging.info("="*60 + "\n")
    
    # Show current versions
    show_versions()

