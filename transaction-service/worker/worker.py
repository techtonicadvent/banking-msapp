import asyncio

from temporalio.client import Client
from temporalio.worker import Worker

from workflows.transfer_workflow import TransferWorkflow

from activities.banking_activities import (
    debit_account,
    credit_account,
    send_notification
)


async def main():

    client = await Client.connect("localhost:7233")

    worker = Worker(
        client,
        task_queue="banking-task-queue",
        workflows=[TransferWorkflow],
        activities=[
            debit_account,
            credit_account,
            send_notification
        ],
    )

    print("Worker started...")

    await worker.run()


if __name__ == "__main__":
    asyncio.run(main())