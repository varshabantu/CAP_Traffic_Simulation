from abc import ABC, abstractmethod
from app_logger import logger


class TrafficSignal(ABC):
    def __init__(self, vehicle_count: int) -> None:
        """
        Initializes a TrafficSignal object with the given vehicle count.

        :param vehicle_count: Number of vehicles waiting at the signal
        :type vehicle_count: int
        """

        self._vehicle_count = vehicle_count
        logger.info(f"Traffic Signal created with vehicle count = {vehicle_count}")

    @abstractmethod
    def green_time(self) -> int:
        """
        Calculates and returns the green signal duration.

        :return: Green signal time in seconds
        :rtype: int
        """
        pass

    @abstractmethod
    def signal_type(self) -> str:
        """
        Returns the type of traffic signal.

        This method must be implemented by subclasses to identify
        the signal category (for example: City or Highway).

        :return: Type of the signal
        :rtype: str
        """
        pass
