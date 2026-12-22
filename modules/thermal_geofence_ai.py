"""
Project: NAF-SUNDARBAN-WATCH | Modules 6, 11 & 15: Hotspot AI, LiDAR & Geo-Fencing
Authors: Istiak Abir & Nusrat Jahan Orin (Department of ICE, BAUET)
"""

class PredictiveBorderAnalytics:
    def forecast_smuggling_hotspot(self, high_tide, moonless_night):
        """মডিউল ৬: জোয়ার-ভাটা ও অমাবস্যা বিশ্লেষণ করে চোরাচালানের ঝুঁকি নির্ণয়"""
        risk_score = 0.91 if (high_tide and moonless_night) else 0.34
        return {"hotspot_risk": risk_score, "sector": "TEKNAAF-SHAHPORI CORRIDOR"}

    def classify_thermal_lidar(self, object_height_m, thermal_temp_c):
        """মডিউল ১১: থার্মাল ও LiDAR ডেটায় মানুষ ও গবাদিপশুর পার্থক্য নির্ণয়"""
        if 1.5 <= object_height_m <= 1.95 and thermal_temp_c >= 36.0:
            return "HUMAN INTRUDER CLASSIFIED (LiDAR + Thermal)"
        return "ANIMAL / NON-HUMAN SIGNATURE"

    def check_camp_geofence(self, outside_perimeter_night):
        """মডিউল ১৫: সীমান্তবর্তী ক্যাম্প এলাকায় রাতের বেলায় জিও-ফেন্সিং অ্যালার্ট"""
        return "GEO-FENCE BREACH: Unauthorized night movement near border corridor!" if outside_perimeter_night else "PERIMETER INTACT"
