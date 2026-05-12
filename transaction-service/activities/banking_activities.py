from temporalio import activity
import httpx

ACCOUNT_SERVICE = "http://localhost:8001"
NOTIFICATION_SERVICE = "http://localhost:8002"


@activity.defn
async def debit_account(account: str, amount: int):

    async with httpx.AsyncClient() as client:

        response = await client.post(
            f"{ACCOUNT_SERVICE}/debit",
            json={
                "account": account,
                "amount": amount
            }
        )

        if response.status_code != 200:
            raise Exception(response.text)

        print(response.json())


@activity.defn
async def credit_account(account: str, amount: int):

    async with httpx.AsyncClient() as client:

        response = await client.post(
            f"{ACCOUNT_SERVICE}/credit",
            json={
                "account": account,
                "amount": amount
            }
        )

        if response.status_code != 200:
            raise Exception(response.text)

        print(response.json())


@activity.defn
async def send_notification(message: str):

    async with httpx.AsyncClient() as client:

        response = await client.post(
            f"{NOTIFICATION_SERVICE}/notify",
            json={
                "message": message
            }
        )

        if response.status_code != 200:
            raise Exception(response.text)

        print(response.json())