def setup_logger():
    '''
    Sets up the logger for the application.
    '''
    import logging
    import datetime

    CURRENT_TIME = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    logger = logging.getLogger(__name__)
    logger.setLevel(logging.INFO)

    file_handler = logging.FileHandler(f'logs/program/{CURRENT_TIME}.log')

    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger

