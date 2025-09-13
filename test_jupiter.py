from jupiter_api import JupiterAPI
import asyncio

async def test_jupiter():
    async with JupiterAPI() as jupiter:
        tokens = await jupiter.get_new_tokens()
        print(f"Found {len(tokens)} real tokens:")
        for i, token in enumerate(tokens[:5]):
            print(f"- {token['ticker']} ({token['mint'][:8]}...)")

if __name__ == "__main__":
    asyncio.run(test_jupiter())
