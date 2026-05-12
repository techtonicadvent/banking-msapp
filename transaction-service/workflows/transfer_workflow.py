from temporalio import workflow
from datetime import timedelta

with workflow.unsafe.imports_passed_through():
    from activities.banking_activities import (
        debit_account,
        credit_account,
        send_notification
    )


@workflow.defn
class TransferWorkflow:

    @workflow.run
    async def run(
        self,
        from_acc: str,
        to_acc: str,
        amount: int
    ):

        await workflow.execute_activity(
            debit_account,
            args=[from_acc, amount],
            start_to_close_timeout=timedelta(seconds=10),
        )

        await workflow.execute_activity(
            credit_account,
            args=[to_acc, amount],
            start_to_close_timeout=timedelta(seconds=10),
        )

        await workflow.execute_activity(
            send_notification,
            args=[
                f"Transferred {amount} from {from_acc} to {to_acc}"
            ],
            start_to_close_timeout=timedelta(seconds=10),
        )

        return "Transaction Successful"