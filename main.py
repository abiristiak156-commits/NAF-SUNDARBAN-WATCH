"""
Project: NAF-SUNDARBAN-WATCH | Contributors: Istiak Abir & Nusrat Jahan Orin (ICE, BAUET)
"""
from modules.riverine_sonar_radar import RiverineSurveillanceCore
from modules.thermal_geofence_ai import PredictiveBorderAnalytics

if __name__ == "__main__":
    riv = RiverineSurveillanceCore()
    ai = PredictiveBorderAnalytics()
    print(riv.track_naf_river_boat(22.5, True, True))
    print(riv.sundarban_creek_acoustic(1850, 68.4))
    print(ai.forecast_smuggling_hotspot(True, True))
    print(ai.classify_thermal_lidar(1.72, 36.8))
    print(ai.check_camp_geofence(True))
