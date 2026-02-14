from Signals.base_signal import TrafficSignal
from app_logger import logger

from config import (
    CITY_HIGH_TRAFFIC_TIME,
    CITY_LOW_GREEN_TIME,
    CITY_LOW_TRAFFIC_LIMIT,
)


class CitySignal(TrafficSignal):

    def green_time(self) -> int:
        """
        Returns the green signal time for city traffic based on vehicle count.
        """
        logger.info("Calculating green time for the city signal")

        if self._vehicle_count < CITY_LOW_TRAFFIC_LIMIT:
            return CITY_LOW_GREEN_TIME

        return CITY_HIGH_TRAFFIC_TIME

    def signal_type(self) -> str:
        """
        Returns the type of the signal.
        """
        return "City Signal"
