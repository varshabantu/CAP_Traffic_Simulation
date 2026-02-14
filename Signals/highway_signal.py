from Signals.base_signal import TrafficSignal
from app_logger import logger

from config import (
    HIGHWAY_HIGH_TRAFFIC_TIME,
    HIGHWAY_LOW_GREEN_TIME,
    HIGHWAY_LOW_TRAFFIC_LIMIT,
)


class HighwaySignal(TrafficSignal):

    def green_time(self) -> int:
        """
        Returns the green signal time for highway traffic based on vehicle count.
        """
        logger.info("Calculating green time for the highway signal")

        if self._vehicle_count < HIGHWAY_LOW_TRAFFIC_LIMIT:
            return HIGHWAY_LOW_GREEN_TIME

        return HIGHWAY_HIGH_TRAFFIC_TIME

    def signal_type(self) -> str:
        """
        Returns the type of the signal.
        """
        return "Highway Signal"



    
    