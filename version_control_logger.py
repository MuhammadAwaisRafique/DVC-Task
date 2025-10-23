import logging
import subprocess
import datetime
import json
from pathlib import Path

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('dvc_git_operations.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


class VersionControlLogger:
    """Logger for DVC and Git version control operations"""
    
    def __init__(self, data_file="data.csv"):
        self.data_file = data_file
        self.hashes_file = "version_hashes.json"
        self.hashes = self.load_hashes()
        logger.info("Version Control Logger initialized")
    
    def load_hashes(self):
        """Load stored hashes from JSON file"""
        if Path(self.hashes_file).exists():
            with open(self.hashes_file, 'r') as f:
                return json.load(f)
        return {}
    
    def save_hashes(self):
        """Save hashes to JSON file"""
        with open(self.hashes_file, 'w') as f:
            json.dump(self.hashes, f, indent=2)
        logger.info(f"Saved hashes to {self.hashes_file}")
    
    def run_command(self, command, description=""):
        """Run a shell command and log the output"""
        logger.info(f"Running command: {command}")
        if description:
            logger.info(f"Description: {description}")
        
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                cwd=Path(__file__).parent
            )
            
            if result.stdout:
                logger.info(f"Output: {result.stdout.strip()}")
            if result.stderr:
                logger.warning(f"Error/Warning: {result.stderr.strip()}")
            
            return result
        except Exception as e:
            logger.error(f"Command failed: {str(e)}")
            return None
    
    def git_add_commit(self, message):
        """Add all changes and commit to Git"""
        logger.info(f"Committing to Git: {message}")
        self.run_command("git add .", "Staging all changes")
        result = self.run_command(f'git commit -m "{message}"', "Committing changes")
        return result
    
    def get_git_hash(self):
        """Get current Git commit hash"""
        result = self.run_command("git rev-parse HEAD", "Getting Git commit hash")
        if result and result.returncode == 0:
            hash_value = result.stdout.strip()
            logger.info(f"Git commit hash: {hash_value}")
            return hash_value
        return None
    
    def get_dvc_hash(self):
        """Get DVC file hash"""
        dvc_file = f"{self.data_file}.dvc"
        if Path(dvc_file).exists():
            with open(dvc_file, 'r') as f:
                import yaml
                dvc_data = yaml.safe_load(f)
                if 'outs' in dvc_data and len(dvc_data['outs']) > 0:
                    hash_value = dvc_data['outs'][0].get('md5', 'N/A')
                    logger.info(f"DVC hash (MD5): {hash_value}")
                    return hash_value
        return None
    
    def store_version(self, version_name):
        """Store Git and DVC hashes for a version"""
        logger.info(f"Storing version: {version_name}")
        git_hash = self.get_git_hash()
        dvc_hash = self.get_dvc_hash()
        
        self.hashes[version_name] = {
            "timestamp": datetime.datetime.now().isoformat(),
            "git_hash": git_hash,
            "dvc_hash": dvc_hash
        }
        
        self.save_hashes()
        logger.info(f"Version '{version_name}' stored successfully")
        logger.info(f"  Git hash: {git_hash}")
        logger.info(f"  DVC hash: {dvc_hash}")
        
        return git_hash, dvc_hash
    
    def checkout_version(self, version_name):
        """Checkout a specific version using Git and DVC"""
        if version_name not in self.hashes:
            logger.error(f"Version '{version_name}' not found in stored hashes")
            return False
        
        git_hash = self.hashes[version_name]["git_hash"]
        logger.info(f"Checking out version: {version_name}")
        logger.info(f"  Git hash: {git_hash}")
        
        # Checkout Git commit
        self.run_command(f"git checkout {git_hash}", "Checking out Git commit")
        
        # Checkout DVC files
        self.run_command("dvc checkout", "Checking out DVC files")
        
        logger.info(f"Successfully reverted to version '{version_name}'")
        return True
    
    def display_all_versions(self):
        """Display all stored versions"""
        logger.info("=" * 70)
        logger.info("ALL STORED VERSIONS")
        logger.info("=" * 70)
        
        for version_name, data in self.hashes.items():
            logger.info(f"\nVersion: {version_name}")
            logger.info(f"  Timestamp: {data['timestamp']}")
            logger.info(f"  Git Hash: {data['git_hash']}")
            logger.info(f"  DVC Hash: {data['dvc_hash']}")
        
        logger.info("=" * 70)


if __name__ == "__main__":
    logger.info("=" * 70)
    logger.info("DVC and Git Version Control Logging System")
    logger.info("=" * 70)
    
    vc_logger = VersionControlLogger()
    vc_logger.display_all_versions()

