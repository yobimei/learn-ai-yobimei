import csv
import requests

URL = "https://archive-api.open-meteo.com/v1/archive"

LATITUDE = 26.05942
LONGITUDE = 119.198

START_DATE = "2024-01-01"
END_DATE = "2024-12-31"

HOURLY_VARIABLES = [
    "temperature_2m",
    "relative_humidity_2m",
    "apparent_temperature",
    "precipitation",
    "weather_code",
    "cloud_cover",
    "wind_speed_10m",
    "wind_direction_10m",
    "shortwave_radiation_instant",
    "is_day"
]

DAILY_VARIABLES = [
    "temperature_2m_mean",
    "temperature_2m_max",
    "temperature_2m_min",
    "precipitation_sum",
    "sunshine_duration"
]

params = {
    "latitude": LATITUDE,
    "longitude": LONGITUDE,
    "start_date": START_DATE,
    "end_date": END_DATE,
    "hourly": HOURLY_VARIABLES,
    "daily": DAILY_VARIABLES,
    "timezone": "UTC"
}

# 只发送一次请求
response = requests.get(URL, params=params, timeout=30)
response.raise_for_status()

data = response.json()

# ==================== 小时数据 ====================

hourly = data["hourly"]
hourly_times = hourly["time"]

with open(
    "fzu_hourly_weather_2024.csv",
    "w",
    encoding="utf-8-sig",
    newline=""
) as f:
    writer = csv.writer(f)

    writer.writerow([
        "时间",
        "温度_2米",
        "相对湿度_2米",
        "体感温度",
        "降水量",
        "天气代码",
        "总云量",
        "风速_10米",
        "风向_10米",
        "短波太阳辐射",
        "是否白天"
    ])

    for i in range(len(hourly_times)):
        writer.writerow([
            hourly_times[i],
            hourly["temperature_2m"][i],
            hourly["relative_humidity_2m"][i],
            hourly["apparent_temperature"][i],
            hourly["precipitation"][i],
            hourly["weather_code"][i],
            hourly["cloud_cover"][i],
            hourly["wind_speed_10m"][i],
            hourly["wind_direction_10m"][i],
            hourly["shortwave_radiation_instant"][i],
            hourly["is_day"][i]
        ])

print("小时数据已保存:fzu_hourly_weather_2024.csv")
print("小时数据行数：", len(hourly_times))

# ==================== 每日数据 ====================

daily = data["daily"]
daily_times = daily["time"]

with open(
    "fzu_daily_weather_2024.csv",
    "w",
    encoding="utf-8-sig",
    newline=""
) as f:
    writer = csv.writer(f)

    writer.writerow([
        "日期",
        "平均温度_2米",
        "最高温度_2米",
        "最低温度_2米",
        "降水量",
        "日照时长"
    ])

    for i in range(len(daily_times)):
        writer.writerow([
            daily_times[i],
            daily["temperature_2m_mean"][i],
            daily["temperature_2m_max"][i],
            daily["temperature_2m_min"][i],
            daily["precipitation_sum"][i],
            daily["sunshine_duration"][i]
        ])

print("每日数据已保存:fzu_daily_weather_2024.csv")
print("每日数据行数：", len(daily_times))
print("全部完成！")
