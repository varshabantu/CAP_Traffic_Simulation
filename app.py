from Signals.city_signal import CitySignal
from Signals.highway_signal import HighwaySignal
from Controller.controller import SignalController
from app_logger import logger

logger.info("Traffic Simulation Started")

controller = SignalController()

city_vehicle = int(input("Enter number of vehicle for city: "))
highway_vehicle = int(input("Enter number of vehicle for highway: "))

CitySignal=CitySignal(city_vehicle)
HighwaySignal=HighwaySignal(highway_vehicle)

controller.operate(CitySignal)
controller.operate(HighwaySignal)

logger.info("Simulation Completed")