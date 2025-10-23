from version_control_logger import VersionControlLogger
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('dvc_git_operations.log', mode='a'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

if __name__ == "__main__":
    logger.info("=" * 70)
    logger.info("STORING SECOND VERSION")
    logger.info("=" * 70)
    
    vc_logger = VersionControlLogger()
    git_hash, dvc_hash = vc_logger.store_version("version_2")
    
    logger.info("=" * 70)
    logger.info("Second version stored successfully!")
    logger.info(f"Git Hash: {git_hash}")
    logger.info(f"DVC Hash: {dvc_hash}")
    logger.info("=" * 70)
    
    # Display all versions
    vc_logger.display_all_versions()

