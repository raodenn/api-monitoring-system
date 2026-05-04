# API Testing & Monitoring System

## Overview

This project implements an automated API testing and monitoring system using Postman, Newman, Jest, Python, SQLite, and Grafana. The system executes API tests, collects performance metrics, stores them in a database, and visualizes them through dashboards.

The goal is to demonstrate a complete pipeline for API validation and monitoring, including automation, data processing, and visualization.

---

## System Architecture

```
Jest → Newman → results.json → Python → SQLite → Grafana
```

* **Jest**: Triggers the testing pipeline
* **Newman**: Executes Postman API tests
* **results.json**: Stores raw test results
* **Python Script**: Extracts and processes metrics
* **SQLite Database**: Stores structured metrics
* **Grafana**: Visualizes monitoring data

---

## Tools & Technologies

* Postman (API test creation)
* Newman (command-line test execution)
* Jest (automation controller)
* Python (data processing)
* SQLite (database storage)
* Grafana (data visualization)

---

## Features

* Automated API testing using Postman collections
* Execution via Newman CLI
* Performance metrics extraction:

  * Total requests
  * Success rate
  * Average response time
* Persistent storage using SQLite
* Data visualization using Grafana dashboards
* Automated pipeline execution using Jest or batch script

---

## How to Run the Project

### Option 1: Using Jest

```bash
npx jest
```

### Option 2: Using Batch Script

```bash
run_all.bat
```

---

## Output

After execution:

* `results.json` → Raw API test results
* `metrics.db` → Processed metrics stored in SQLite

---

## Grafana Setup

1. Install SQLite plugin in Grafana
2. Add SQLite as a data source
3. Connect to:

```
metrics.db
```

### Example Queries

**Average Response Time**

```sql
SELECT timestamp as time, avg_response_time FROM metrics
```

**Success Rate**

```sql
SELECT timestamp as time, success_rate FROM metrics
```

**Total Requests**

```sql
SELECT timestamp as time, total_requests FROM metrics
```

---

## Sample Metrics

* Average Response Time: Measured per execution
* Success Rate: Ratio of successful API responses
* Total Requests: Number of API calls executed

---

## Demo Steps

1. Run the pipeline using Jest or batch file
2. Open Grafana dashboard
3. Observe updated metrics

---

## Conclusion

This project demonstrates a complete API monitoring workflow combining testing, automation, data processing, and visualization. It provides a foundation for building scalable monitoring systems used in real-world software engineering environments.

---
