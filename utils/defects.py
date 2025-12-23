from loguru import logger

class DefectManager:
    @staticmethod
    def log_defect(test_name: str, error_message: str):
        # Placeholder for Jira/GitHub integration
        logger.error(f"Test failed: {test_name}")
        logger.error(f"Error: {error_message}")
        logger.info("TODO: Create Jira ticket via API")
