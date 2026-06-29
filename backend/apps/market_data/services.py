import yfinance as yf

from .cache import redis_client


def fetch_live_price(ticker):

    cache_key = f"price:{ticker}"

    # try redis first
    cached_price = redis_client.get(cache_key)

    # cache hit
    if cached_price:

        print("REDIS CACHE HIT")

        return float(cached_price)

    # cache miss
    print("REDIS CACHE MISS")

    # fallback to yfinance
    stock = yf.Ticker(ticker)

    data = stock.info

    price = data["currentPrice"]

    # cache for 60 seconds
    redis_client.setex(
        cache_key,
        60,
        price
    )

    return price