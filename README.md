
# Temporal Banking Microservices Application

A distributed banking transaction system built using:

- Python
- FastAPI
- Temporal
- Microservices Architecture
- Asyncio
- HTTP-based inter-service communication

This project demonstrates workflow orchestration using Temporal by simulating money transfers between bank accounts.

---

# Architecture

```text
Client
   ↓
Transaction Service (FastAPI)
   ↓
Temporal Workflow
   ↓
------------------------------------------------
| Account Service                              |
| Notification Service                         |
------------------------------------------------
````

---

# Features

* Money transfer workflow
* Debit account
* Credit account
* Notification service
* Temporal workflow orchestration
* Async activities
* Microservices communication
* Workflow execution monitoring
* Distributed system architecture

---

# Project Structure

```text
banking-msapp/
│
├── account-service/
│   └── main.py
│
├── notification-service/
│   └── main.py
│
├── transaction-service/
│   ├── workflows/
│   │   ├── __init__.py
│   │   └── transfer_workflow.py
│   │
│   ├── activities/
│   │   ├── __init__.py
│   │   └── banking_activities.py
│   │
│   ├── worker/
│   │   ├── __init__.py
│   │   └── worker.py
│   │
│   └── main.py
│
└── README.md
```

---

# Technologies Used

| Component         | Technology |
| ----------------- | ---------- |
| Workflow Engine   | Temporal   |
| Backend Framework | FastAPI    |
| Language          | Python     |
| HTTP Client       | httpx      |
| Async Runtime     | asyncio    |
| Workflow SDK      | temporalio |

---

# Prerequisites

Install Python packages:

```bash
pip install temporalio fastapi uvicorn httpx
```

---

# Install Temporal CLI

Run:

```bash
curl -sSf https://temporal.download/cli.sh | sh
```

Add Temporal CLI to PATH:

```bash
export PATH=$PATH:/home/codespace/.temporalio/bin
```

Verify installation:

```bash
temporal --version
```

---

# Running the Application

The application uses multiple services.

You must run each service in a separate terminal.

---

# STEP 1 — Start Temporal Server

Open Terminal 1:

```bash
export PATH=$PATH:/home/codespace/.temporalio/bin

temporal server start-dev
```

Expected Output:

```text
Server started
Frontend started on :7233
Web UI available at :8233
```

Keep this terminal running.

---

# STEP 2 — Start Account Service

Open Terminal 2:

```bash
cd /workspaces/banking-msapp/account-service

uvicorn main:app --reload --port 8001
```

Expected Output:

```text
Uvicorn running on http://127.0.0.1:8001
```

This service handles:

* account balances
* debit operations
* credit operations

---

# STEP 3 — Start Notification Service

Open Terminal 3:

```bash
cd /workspaces/banking-msapp/notification-service

uvicorn main:app --reload --port 8002
```

Expected Output:

```text
Uvicorn running on http://127.0.0.1:8002
```

This service handles:

* transaction notifications

---

# STEP 4 — Start Temporal Worker

Open Terminal 4:

```bash
cd /workspaces/banking-msapp/transaction-service

python -m worker.worker
```

Expected Output:

```text
Worker started...
```

The worker:

* polls Temporal task queue
* executes workflows
* executes activities

---

# STEP 5 — Start Transaction Service

Open Terminal 5:

```bash
cd /workspaces/banking-msapp/transaction-service

uvicorn main:app --reload --port 8000
```

Expected Output:

```text
Uvicorn running on http://127.0.0.1:8000
```

This service:

* receives transfer requests
* starts Temporal workflows

---

# Testing the Application

Open Terminal 6:

Run:

```bash
curl -X POST http://localhost:8000/transfer \
-H "Content-Type: application/json" \
-d '{
  "from_account": "A",
  "to_account": "B",
  "amount": 1000
}'
```

---

# Expected API Response

```json
{
  "workflow_id": "transfer-xxxxx",
  "result": "Transaction Successful"
}
```

---

# Expected Account Service Logs

```text
Debited 1000 from A
Credited 1000 to B
```

---

# Expected Notification Service Logs

```text
NOTIFICATION
Transferred 1000 from A to B
```

---

# Temporal Web UI

Open in browser:

```text
http://localhost:8233
```

The UI allows you to monitor:

* workflow executions
* activity executions
* retries
* failures
* workflow history
* execution states

---

# Workflow Execution Flow

```text
Transfer Request
      ↓
Transaction Service
      ↓
Temporal Workflow
      ↓
Debit Activity
      ↓
Credit Activity
      ↓
Notification Activity
      ↓
Workflow Completed
```

---

# Example Accounts

Initial in-memory accounts:

```python
accounts = {
    "A": 10000,
    "B": 5000
}
```

---

# Available APIs

## Transaction Service

### Transfer Money

```http
POST /transfer
```

Example:

```json
{
  "from_account": "A",
  "to_account": "B",
  "amount": 1000
}
```

---

## Account Service

### Get Balance

```http
GET /balance/{account}
```

Example:

```http
GET /balance/A
```

---

### Debit Account

```http
POST /debit
```

---

### Credit Account

```http
POST /credit
```

---

## Notification Service

### Send Notification

```http
POST /notify
```

---

# Concepts Demonstrated

This project demonstrates:

* Temporal Workflows
* Temporal Activities
* Microservices Architecture
* Async Python
* Distributed Systems
* REST APIs
* Workflow Orchestration
* Fault Tolerance
* Service-to-Service Communication
* Task Queues
* Event Driven Design

---

# Future Improvements

* PostgreSQL integration
* Retry policies
* Saga Pattern implementation
* Compensation workflows
* Authentication
* Docker/Podman support
* Kubernetes deployment
* Fraud detection service
* Transaction history database
* Monitoring and logging

---

# Author

Mohith Achar

Built for learning Temporal and Python Microservices.

```
```
