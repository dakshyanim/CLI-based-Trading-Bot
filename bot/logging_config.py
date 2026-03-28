import logging
import os

def setup_logger():
    log_file = os.path.join(os.getcwd(), "bot.log")

    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        force=True   # 🔥 IMPORTANT (resets logging config)
    )