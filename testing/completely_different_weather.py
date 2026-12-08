"""
Weather Data Analyzer
Author: Student E
Date: 2026-05-05
"""

import csv
import statistics
from datetime import datetime

class WeatherAnalyzer:
    def __init__(self, city_name):
        self.city = city_name
        self.readings = []

    def add_reading(self, date_str, temperature, humidity, wind_speed):
        try:
            date = datetime.strptime(date_str, "%Y-%m-%d")
            self.readings.append({
                'date': date,
                'temp': float(temperature),
                'humidity': float(humidity),
                'wind': float(wind_speed)
            })
        except ValueError as e:
            print(f"Skipping invalid record: {e}")

    def load_from_csv(self, filepath):
        with open(filepath, 'r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                self.add_reading(
                    row.get('date', ''),
                    row.get('temperature', 0),
                    row.get('humidity', 0),
                    row.get('wind_speed', 0)
                )

    def get_temperature_stats(self):
        temps = [r['temp'] for r in self.readings]
        if not temps:
            return None
        return {
            'min': min(temps),
            'max': max(temps),
            'avg': round(statistics.mean(temps), 2),
            'median': round(statistics.median(temps), 2),
            'std_dev': round(statistics.stdev(temps), 2) if len(temps) > 1 else 0
        }

    def get_humidity_trend(self):
        humidities = [r['humidity'] for r in self.readings]
        if len(humidities) < 2:
            return "Insufficient data"

        first_half = statistics.mean(humidities[:len(humidities)//2])
        second_half = statistics.mean(humidities[len(humidities)//2:])

        if second_half > first_half * 1.1:
            return "Increasing"
        elif second_half < first_half * 0.9:
            return "Decreasing"
        return "Stable"

    def detect_heatwaves(self, threshold=35, min_days=3):
        heatwaves = []
        current_streak = []

        for reading in sorted(self.readings, key=lambda x: x['date']):
            if reading['temp'] >= threshold:
                current_streak.append(reading)
            else:
                if len(current_streak) >= min_days:
                    heatwaves.append({
                        'start': current_streak[0]['date'].strftime("%Y-%m-%d"),
                        'end': current_streak[-1]['date'].strftime("%Y-%m-%d"),
                        'duration': len(current_streak),
                        'peak_temp': max(r['temp'] for r in current_streak)
                    })
                current_streak = []

        # Check if streak continues to end of data
        if len(current_streak) >= min_days:
            heatwaves.append({
                'start': current_streak[0]['date'].strftime("%Y-%m-%d"),
                'end': current_streak[-1]['date'].strftime("%Y-%m-%d"),
                'duration': len(current_streak),
                'peak_temp': max(r['temp'] for r in current_streak)
            })

        return heatwaves

    def generate_summary(self):
        stats = self.get_temperature_stats()
        trend = self.get_humidity_trend()
        heatwaves = self.detect_heatwaves()

        summary = f"\n{'='*50}\n"
        summary += f"WEATHER SUMMARY FOR {self.city.upper()}\n"
        summary += f"{'='*50}\n"
        summary += f"Total Readings: {len(self.readings)}\n"
        summary += f"Humidity Trend: {trend}\n"

        if stats:
            summary += f"\nTemperature Statistics:\n"
            summary += f"  Minimum: {stats['min']}°C\n"
            summary += f"  Maximum: {stats['max']}°C\n"
            summary += f"  Average: {stats['avg']}°C\n"
            summary += f"  Median: {stats['median']}°C\n"
            summary += f"  Std Dev: {stats['std_dev']}\n"

        if heatwaves:
            summary += f"\nHeatwave Alerts:\n"
            for hw in heatwaves:
                summary += f"  {hw['start']} to {hw['end']}: "
                summary += f"{hw['duration']} days, peak {hw['peak_temp']}°C\n"
        else:
            summary += "\nNo heatwaves detected.\n"

        summary += f"{'='*50}\n"
        return summary


def main():
    analyzer = WeatherAnalyzer("Mumbai")

    # Simulate some data
    sample_data = [
        ("2026-04-01", 32.5, 65, 12),
        ("2026-04-02", 33.8, 68, 10),
        ("2026-04-03", 35.2, 70, 8),
        ("2026-04-04", 36.5, 72, 9),
        ("2026-04-05", 37.1, 75, 11),
        ("2026-04-06", 34.0, 70, 15),
        ("2026-04-07", 31.2, 62, 18),
    ]

    for date, temp, hum, wind in sample_data:
        analyzer.add_reading(date, temp, hum, wind)

    print(analyzer.generate_summary())


if __name__ == "__main__":
    main()
