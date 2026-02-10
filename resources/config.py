import configparser
import os


class ConfigReader:
    """
    Utility class for reading configuration values from config.ini.

    This class provides a centralized way to access configuration
    properties using Python's configparser module.
    """

    config = configparser.ConfigParser()
    config_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "config.ini"))
    config.read(config_path)

    @classmethod
    def get(cls, section, key):
        """
        Retrieve a configuration value for a given section and key.

        Args:
            section (str): Section name in the config file.
            key (str): Key name within the section.

        Returns:
            str: Configuration value associated with the key.

        Raises:
            Exception: If the specified section does not exist in the config file.
        """
        if not cls.config.has_section(section):
            raise Exception(f"Section '{section}' not found in config.ini. Available sections: {cls.config.sections()}")
        return cls.config.get(section, key)
