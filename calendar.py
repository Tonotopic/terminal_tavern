from enum import Enum

from utility import logger


class Season(Enum):
    SPRING = 1
    SUMMER = 2
    FALL = 3
    WINTER = 4

SEASONAL_TASTES = {
    Season.SPRING: ["floral", "berry-flavored"],
    Season.SUMMER: ["easy-drinking", "tropical"],
    Season.FALL: ["malty", "nutty", "woody"],
    Season.WINTER: ["dark", "spiced", "warm"]
}
SEASONAL_TASTE_MULTIPLIER = 5

CALENDAR_EVENTS = {
    "St. Patrick's Day": {
        "visible": True,
        "start": (1, 17),
        "end": (1, 17),
        },
    "Cinco De Mayo": {
        "visible": True,
        "start": (2, 5),
        "end": (2, 5),
        },
    "Pride": {
        "visible": True,
        "start": (2, 14),
        "end": (2, 14),
    },
    "Oktoberfest season": {
        "visible": False,
        "start": (3, 1),
        "end": (3, 28),
    },
    "Oktoberfest": {
        "visible": True,
        "start": (3, 11),
        "end": (3, 13)
    },
    "Pumpkin season": {
        "visible": False,
        "start": (3, 10),
        "end": (3, 28),
    },
    "Halloween": {
        "visible": True,
        "start": (3, 15),
        "end": (3, 15),
    },
    "Thanksgiving": {
        "visible": True,
        "start": (3, 24),
        "end":  (3, 27),
    },
    "Holiday season": {
        "visible": False,
        "start": (4, 15),
        "end": (4, 28),
    },
    "Christmas": {
        "visible": True,
        "start": (4, 25),
        "end": (4, 25),
    },
    "New Year's Eve": {
        "visible": True,
        "start": (4, 28),
        "end": (4, 28),
    },
}

def is_active(event:str, season:Season, day:int) -> bool:
    today = (season.value, day)
    start, end = CALENDAR_EVENTS[event]["start"], CALENDAR_EVENTS[event]["end"]
    if start <= end:
        return start <= today <= end
    return today >= start or today <= end

def seasonal_taste_bonus(drink, season, day):
    total = 0
    for taste in SEASONAL_TASTES[season]:
        if taste in drink.taste_profile:
            points = drink.taste_profile[taste] * SEASONAL_TASTE_MULTIPLIER
            total += points
            logger.log(f"   [dimmed]{points} points for seasonal taste - {taste}")
    return total



