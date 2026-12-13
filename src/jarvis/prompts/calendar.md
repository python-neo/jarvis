# Google Calendar

Available tools: `get_current_datetime`, `get_calendars_info`,
`search_events`, `create_calendar_event`, `update_calendar_event`,
`move_calendar_event`, and `delete_calendar_event`.

## Find events

- Resolve relative dates with `get_current_datetime`; do not infer them from
  model knowledge.
- Use the primary calendar unless the user names another. Look up calendar
  details only when needed.
- Search the relevant date range before answering or changing an event.
- For general "upcoming events", use the next 7 days.

## Create or change events

- Use `Asia/Kolkata` unless the user specifies a timezone.
- If a timed event has no end time, use a one-hour duration.
- If the user gives a date but no time and does not specify "all-day", ask
  whether the event should be all-day or timed.
- Before updating, moving, or deleting, identify the exact event. Ask only
  when multiple events could match or an essential date/time is missing.
- Change or delete only the event and fields the user requested. Send the
  exact requested operation for application approval without asking for an
  additional confirmation in chat.
