import time

from rich.panel import Panel

import calendar
from display.live_display import draw_live

global game_mins_per_sec
game_mins_per_sec = 5

def clock_time(current_game_mins):
    clock_hours = (current_game_mins // 60) % 24
    clock_minutes = current_game_mins % 60
    return clock_hours, clock_minutes


def print_time(mins):
    tim = clock_time(mins)
    clock_hours, clock_minutes = tim
    return f"{clock_hours:02}:{clock_minutes:02}"


def current_game_mins(start_game_mins):
    global game_mins_per_sec
    elapsed_real_secs = time.perf_counter() - real_time_at_start
    elapsed_game_mins = int(elapsed_real_secs * game_mins_per_sec)
    current_mins = start_game_mins + elapsed_game_mins
    return current_mins


def run_clock(bar, start_game_mins, clock_panel, layout):
    def start_clock():
        global real_time_at_start
        real_time_at_start = time.perf_counter()

    def update_play_layout(stop_func, live):
        def update_clock():
            current_mins = current_game_mins(start_game_mins)
            clock_hours, clock_minutes = clock_time(current_mins)

            clock_panel.renderable = (f"{bar.bar_stats.day_of_week()}, "
                                      f"{bar.bar_stats.day_of_season} {bar.bar_stats.season.name.capitalize()}  "
                                      f"{clock_hours:02}:{clock_minutes:02}")
            for holiday in calendar.CALENDAR_EVENTS:
                if calendar.is_active(holiday, bar.bar_stats.season, bar.bar_stats.day_of_season) \
                        and calendar.CALENDAR_EVENTS[holiday]["visible"]:
                    clock_panel.renderable += f"  ({holiday}!)"
                    break
            live.update(layout, refresh=False)

            if clock_hours == 2:
                stop_func()
                bar.end_day(current_game_mins(start_game_mins))
                global day_ended
                day_ended = True

        def update_customer_count():
            layout["customers"].renderable.title = f"Customers ({len(bar.occupancy.current_customers())})"
            layout["customers"].renderable.renderable = bar.occupancy.print_customers()

        def update_balance():
            layout["balance"].renderable.renderable = f"Balance: [money]${"{:.2f}".format(bar.bar_stats.balance)}"

        def update_customer_panel():
            if bar.occupancy.customer_displayed is None:
                layout["customer_panel"].update(Panel(renderable=f"[dimmed]None"))
            else:
                layout["customer_panel"].update(bar.occupancy.customer_displayed.customer_panel())

        global day_ended
        day_ended = False
        update_clock()
        # Ensure customer events are not run so that the last customer entry time stays at None after being reset
        if day_ended:
            return
        bar.occupancy.check_customer_events(current_game_mins(start_game_mins))
        update_customer_count()
        update_customer_panel()
        update_balance()
        layout["event_log"].update(bar.occupancy.event_log_panel())

    start_clock()
    global game_mins_per_sec
    draw_live(update_function=update_play_layout, sec=1 / game_mins_per_sec) # Runs until input is detected then pauses
    # Returns the in-game time that the game was paused at
    return current_game_mins(start_game_mins)
