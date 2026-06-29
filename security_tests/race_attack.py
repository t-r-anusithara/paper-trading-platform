import asyncio
import aiohttp


TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzgxNzk3NDc3LCJpYXQiOjE3ODE3OTcxNzcsImp0aSI6ImI1Y2JlYmU1ODQ5YjRhNWU5NGNhNWNkYTUwYzBkM2JlIiwidXNlcl9pZCI6IjEifQ.k2q0FxNkHiswV-yynXCUnP9CkDzwqekG6-KeXK2lkmM"


URL = "http://127.0.0.1:8000/api/trade/buy/"


HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}


PAYLOAD = {
    "ticker": "AAPL",
    "quantity": 1
}


async def attack_request(session, request_id):

    async with session.post(
        URL,
        headers=HEADERS,
        json=PAYLOAD
    ) as response:

        result = await response.text()

        print(
            f"Request {request_id}: {response.status} → {result}"
        )


async def main():

    async with aiohttp.ClientSession() as session:

        tasks = [

            attack_request(
                session,
                i
            )

            for i in range(10)
        ]

        await asyncio.gather(
            *tasks
        )


asyncio.run(main())