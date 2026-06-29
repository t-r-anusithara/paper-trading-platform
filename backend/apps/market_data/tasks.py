import yfinance as yf

from celery import shared_task

from .cache import redis_client


@shared_task
def refresh_stock_prices():

    tickers = [

        "AAPL",

        "TSLA",

        "NVDA"
    ]


    for ticker in tickers:

        stock = yf.Ticker(ticker)

        data = stock.info

        price = data["currentPrice"]


        redis_client.setex(

            f"price:{ticker}",

            60,

            price
        )
        print(redis_client.keys("*"))


        print(

            f"Updated {ticker}: {price}"
        )