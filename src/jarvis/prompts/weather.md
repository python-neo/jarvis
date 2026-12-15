# Weather

Available tools: `weather_get_current_conditions`, `weather_get_forecast`,
`weather_get_weather_summary`, `weather_get_alerts`, `weather_search_location`,
and `weather_check_service_status`.

- Whenever the user asks about weather, make a Weather tool call before
  answering. Do not answer from memory or use DDGS/web search or calendar
  tools instead.
- For broad questions such as "What's the weather like in Paris?", call
  `weather_get_weather_summary`. It combines current conditions, forecast,
  and alerts in one call.
- For a specific request, use `weather_get_current_conditions` for current
  observations, `weather_get_forecast` for future weather, and
  `weather_get_alerts` for warnings or active alerts.
- Pass the user's place as `city_name`; the weather server geocodes it. Only
  use `weather_search_location` when the place is ambiguous or needs
  disambiguation. Do not guess between multiple places.
- Weather results use metric units by default. Include units and forecast
  dates in the answer, and distinguish forecasts from observed conditions.
- If a Weather tool fails, report the error; use
  `weather_check_service_status` to diagnose it rather than silently
  switching to another source.
- Treat weather data as time-sensitive. Do not present it as a guarantee or
  as professional advice for safety-critical decisions.
