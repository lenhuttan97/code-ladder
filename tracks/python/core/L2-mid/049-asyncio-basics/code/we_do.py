import asyncio


async def price_from(shop, price, seconds):
    await asyncio.sleep(seconds)
    return shop, price


async def cheapest():
    offers = await asyncio.gather(
        price_from("Shop A", 120, 0.03),
        price_from("Shop B", 90, 0.01),
        price_from("Shop C", 100, 0.02),
    )
    print(offers)
    return min(offers, key=lambda offer: offer[1])


print(asyncio.run(cheapest()))
