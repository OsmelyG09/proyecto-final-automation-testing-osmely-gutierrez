import logging
import os

# Sistema de Logging

def get_logger(name="FrameworkQA"):
    os.makedirs("logs", exist_ok=True)
    logger = logging.getLogger(name)

    if not logger.handlers:
        logger.setLevel(logging.INFO)
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )

        # Salida a archivo
        file_handler = logging.FileHandler("logs/ejecucion.log", mode="a", encoding="utf-8")
        file_handler.setFormatter(formatter)

        # Salida a consola
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(formatter)

        logger.addHandler(file_handler)
        logger.addHandler(console_handler)

    return logger