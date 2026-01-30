import logging

def setup_logger():
    logging.basicConfig(
        filename="finance_tracker.log",
        level=logging.DEBUG,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )