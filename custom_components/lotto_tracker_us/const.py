"""Constants for the Lotto Tracker US integration."""

DOMAIN = "lotto_tracker_us"

# The only three outbound URLs. Fixed here, never user-configurable.
GAME_POWERBALL = "powerball"
GAME_MEGA_MILLIONS = "mega_millions"
GAME_MILLIONAIRE_FOR_LIFE = "millionaire_for_life"

GAME_URLS = {
    GAME_POWERBALL: "https://nylottery.ny.gov/nyl-api/games/powerball/draws",
    GAME_MEGA_MILLIONS: "https://nylottery.ny.gov/nyl-api/games/megamillions/draws",
    GAME_MILLIONAIRE_FOR_LIFE: "https://nylottery.ny.gov/nyl-api/games/million4life/draws",
}

GAME_NAMES = {
    GAME_POWERBALL: "Powerball",
    GAME_MEGA_MILLIONS: "Mega Millions",
    GAME_MILLIONAIRE_FOR_LIFE: "Millionaire for Life",
}

# Games whose feed has a jackpot and cash value. Millionaire for Life has a
# fixed top prize, so its feed has neither (and no Prev Won can be worked out).
JACKPOT_GAMES = (GAME_POWERBALL, GAME_MEGA_MILLIONS)

REQUEST_TIMEOUT = 30  # seconds

CONF_SCAN_INTERVAL = "scan_interval"  # hours
INTERVAL_OPTIONS = [1, 2, 3, 4, 6, 12, 24]
DEFAULT_SCAN_INTERVAL = 6

# Jackpot drop below this share of the previous jackpot counts as a win.
WIN_DROP_RATIO = 0.9

STORAGE_KEY = DOMAIN
STORAGE_VERSION = 1

DATE_FORMAT = "%m/%d/%Y"
# The feed gives draw times as midnight Eastern on the draw date.
DRAW_TIME_ZONE = "America/New_York"
