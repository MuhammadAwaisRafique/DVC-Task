from version_control_logger import VersionControlLogger
import logging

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

if __name__ == "__main__":
    logger.info("=" * 70)
    logger.info("STORING FIRST VERSION")
    logger.info("=" * 70)
    
    vc_logger = VersionControlLogger()
    git_hash, dvc_hash = vc_logger.store_version("version_1")
    
    logger.info("=" * 70)
    logger.info("First version stored successfully!")
    logger.info(f"Git Hash: {git_hash}")
    logger.info(f"DVC Hash: {dvc_hash}")
    logger.info("=" * 70)

