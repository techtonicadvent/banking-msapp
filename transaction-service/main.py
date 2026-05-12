import uuid

from fastapi import FastAPI
from pydantic import BaseModel

from temporalio.client import Client

from workflows.transfer_workflow import TransferWorkflow

app = FastAPI()


class TransferRequest(BaseModel):
    from_account: str
    to_account: str
    amount: int


@app.post("/transfer")
async def transfer(req: TransferRequest):

    client = await Client.connect("localhost:7233")

    workflow_id = f"transfer-{uuid.uuid4()}"

    result = await client.execute_workflow(
        TransferWorkflow.run,
        args=[
            req.from_account,
            req.to_account,
            req.amount
        ],
        id=workflow_id,
        task_queue="banking-task-queue",
    )

    return {
        "workflow_id": workflow_id,
        "result": result
    }