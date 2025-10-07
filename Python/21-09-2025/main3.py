
import reporter

city = input("Enter city name: ")


weather = reporter.fetch_weather(city)
print("Weather info:", weather)


info = reporter.system_info()
print("System info:", info)
