import logging

"""
Create a logger with the supplied name and logging level. Level affects console output.
"""
class Log:
    def __init__(self, name="zendesk_search", level=logging.DEBUG):

        self.logger = logging.getLogger(name)

        # Set logger handler and log format
        if not self.logger.handlers:
            # create console handler and set default level to debug
            handler = logging.StreamHandler()
            handler.setLevel(level)
            formatter = logging.Formatter("%(levelname)s - %(message)s")
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)

    def info(self, msg):
        self.logger.info(msg)

    def debug(self, msg):
        self.logger.debug(msg)

    def error(self, msg):
        self.logger.error(msg)


def get_logger():
    LOGGER = Log()
    return LOGGER
