from enum import StrEnum

class Region(StrEnum):
    AMERICA = "america"
    ASIA = "asia"
    EUROPE = "europe"
    AFRICA = "africa"
    PACIFIC = "pacific"
    MIDDLE_EAST = "middle_east"

class China(StrEnum):
    CHINA = "china"
    HONGKONG = "hongkong"
    TAIWAN = "taiwan"

class America(StrEnum):
    USA = "america"
    CANADA = "canada"
    MEXICO = "mexico"
    BRAZIL = "brazil"
    ARGENTINA = "argentina"

class Europe(StrEnum):
    UK = "uk"
    GERMANY = "germany"
    FRANCE = "france"
    SPAIN = "spain"
    ITALY = "italy"
    RUSSIA = "russia"
    POLAND = "poland"
    SWEDEN = "sweden"
    NETHERLANDS = "netherlands"
    TURKEY = "turkey"

class Asia(StrEnum):
    JAPAN = "japan"
    INDIA = "india"
    SOUTH_KOREA = "korea"
    SINGAPORE = "singapore"
    THAILAND = "thailand"
    VIETNAM = "vietnam"
    INDONESIA = "indonesia"
    MALAYSIA = "malaysia"

class Crypto(StrEnum):
    CRYPTO = "crypto"

class Forex(StrEnum):
    FOREX = "forex"

class LogTags(StrEnum):
    MAIN = "MAIN"
    CONFIG = "CONFIG"
    MARKET_SCAN = "MARKET_SCAN"
    MARKET_RESULT = "MARKET_RESULT"
    ERROR = "ERROR"

class Highs(StrEnum):
    HIGH_1M = "High.1M"
    HIGH_3M = "High.3M"
    HIGH_6M = "High.6M"
    HIGH_52W = "High.52W"
    HIGH_ALL = "High.All"

class Lows(StrEnum):
    LOW_1M = "Low.1M"
    LOW_3M = "Low.3M"
    LOW_6M = "Low.6M"
    LOW_52W = "Low.52W"
    LOW_ALL = "Low.All"




PERIOD_DAYS = {
    Highs.HIGH_1M: 20,
    Highs.HIGH_3M: 60,
    Highs.HIGH_6M: 120,
    Highs.HIGH_52W: 250,
    Highs.HIGH_ALL: 99999,
    Lows.LOW_1M: 20,
    Lows.LOW_3M: 60,
    Lows.LOW_6M: 120,
    Lows.LOW_52W: 250,
    Lows.LOW_ALL: 99999,
}

if __name__ == "__main__":
    print(Highs.HIGH_1M.value)
    # breakpoint()
    # print(Lows.LOW_1M)