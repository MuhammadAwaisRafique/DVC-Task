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
    logger.info("REVERTING TO FIRST VERSION")
    logger.info("=" * 70)
    
    vc_logger = VersionControlLogger()
    
    # Display all versions before reverting
    vc_logger.display_all_versions()
    
    # Revert to version 1
    logger.info("\nReverting to version_1...")
    success = vc_logger.checkout_version("version_1")
    
    if success:
        logger.info("=" * 70)
        logger.info("Successfully reverted to version_1!")
        logger.info("=" * 70)
    else:
        logger.error("Failed to revert to version_1")

