from app_logger import logger
from Signals.base_signal import TrafficSignal

class SignalController:

    def operate(self, signal: TrafficSignal) -> None:
        """
        Operates the given traffic signal and logs its green time.
        """

        logger.info(f"SignalController started for {signal.signal_type()}")

        time: int = signal.green_time()

        logger.info(f"{signal.signal_type()} ---> Green for {time} seconds")
        logger.info("SignalController operation completed")
