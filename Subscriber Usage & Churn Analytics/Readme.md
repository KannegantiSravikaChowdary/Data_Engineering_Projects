
# Subscriber Usage & Churn Analytics

## Project Overview

Subscriber Usage & Churn Analytics is an end-to-end Data Engineering project built on Databricks using PySpark, Delta Lake, Lakeflow Spark Declarative Pipelines (SDP), Medallion Architecture, Databricks Workflows, and AI/BI Dashboards.

The project processes telecom subscriber data from multiple CSV sources, applies data quality validations, transforms raw records into analytics-ready datasets, and generates business insights related to subscriber churn, usage patterns, revenue, network quality, and customer support performance.

---

## Business Problem

Telecom operators often struggle to understand:

- Why subscribers churn
- Which plans and regions experience the highest churn
- How usage behavior impacts revenue
- Whether network quality affects customer retention
- How customer support performance influences churn

The source data also contains data quality issues such as:

- Duplicate records
- Missing identifiers
- Invalid dates
- Incorrect churn status
- Negative usage values
- Invalid ticket information

This project builds a reliable analytics platform to solve these challenges.

---

## Technology Stack

- Databricks
- PySpark
- Delta Lake
- Lakeflow Spark Declarative Pipelines (SDP)
- Databricks Workflows
- Unity Catalog
- Auto Loader (cloudFiles)
- Databricks AI/BI Dashboard
- Medallion Architecture

---

## Architecture

```text
CSV Files
    │
    ▼
Bronze Layer
(Raw Ingestion)
    │
    ▼
Silver Layer
(Data Cleansing & Validation)
    │
    ├── Valid Records
    └── Rejected Records
    │
    ▼
Gold Layer
(Business Analytics)
    │
    ▼
Lakeflow SDP Pipeline
    │
    ▼
Databricks Workflows
    │
    ▼
AI/BI Dashboard
```

---

## Source Datasets

### plans.csv
Contains telecom plan information.

### subscribers.csv
Contains subscriber master data and churn information.

### usage.csv
Contains monthly subscriber usage and billing data.

### tickets.csv
Contains customer support ticket information.

---

## Bronze Layer

The Bronze layer preserves source data exactly as received.

### Features

- Auto Loader ingestion
- Schema preservation
- Source file tracking
- Ingestion timestamp tracking
- Delta streaming tables

### Bronze Tables

- bronze_plans
- bronze_subscribers
- bronze_usage
- bronze_tickets

---

## Silver Layer

The Silver layer performs data cleansing, standardization, and validation.

### Transformations

- Text trimming
- Date conversions
- Numeric conversions
- Standardization of categories
- Duplicate detection
- Validation framework

### Outputs

For every source:

- Validated dataset
- Valid records dataset
- Rejected records dataset

### Silver Tables

- silver_plans
- silver_plans_rejected
- silver_subscribers
- silver_subscribers_rejected
- silver_usage
- silver_usage_rejected
- silver_tickets
- silver_tickets_rejected

---

## Validation Rules

### Plans

- Missing Plan ID
- Missing Plan Name
- Invalid Plan Type
- Invalid Monthly Fee
- Invalid Data Limits
- Duplicate Plan IDs

### Subscribers

- Missing Subscriber ID
- Invalid Gender
- Invalid Activation Date
- Invalid Churn Status
- Duplicate Subscriber IDs

### Usage

- Invalid Usage Month
- Negative Usage Values
- Invalid Billing Amount
- Duplicate Usage IDs

### Tickets

- Invalid Ticket Category
- Invalid Priority
- Invalid Resolution Hours
- Duplicate Ticket IDs

---

## Gold Layer

The Gold layer creates analytical datasets for reporting.

### Gold Tables

#### gold_churn_summary

- Churn by region
- Churn by plan
- Churn reasons
- Churn rate %

#### gold_usage_summary

- Revenue analysis
- Data usage analysis
- Voice usage analysis
- ARPU calculation

#### gold_ticket_summary

- Ticket trends
- Resolution performance
- Escalation analysis

#### gold_churn_drivers

- Churn vs Support Tickets
- Churn vs Network Quality
- Ticket Band Analysis
- Network Band Analysis

---

## Business Insights Generated

- Total Subscribers
- Active Subscribers
- Churned Subscribers
- Churn Rate %
- ARPU
- Revenue Trends
- Network Quality Metrics
- Ticket Resolution Performance
- Churn Drivers Analysis

---

## Workflow Automation

Using Databricks Workflows:

1. Execute Lakeflow SDP Pipeline
2. Run Validation Checks
3. Generate Gold Analytics Tables
4. Refresh Dashboard

---

## Dashboard Features

### Churn Overview

- Churn Rate by Region
- Churn Rate by Plan
- Churn Reasons
- Subscriber Distribution

### Usage & Revenue

- Monthly Revenue Trend
- ARPU Analysis
- Data Usage Trend
- Dropped Calls Analysis

### Support & Churn Drivers

- Ticket Categories
- Resolution Time Analysis
- Churn by Ticket Band
- Churn by Network Quality

---

## Project Deliverables

- Databricks Lakeflow SDP Pipeline
- Bronze, Silver, and Gold Delta Tables
- Databricks Workflow
- Validation Notebook
- AI/BI Dashboard
- Project Documentation

---

## Key Learnings

- Medallion Architecture Implementation
- Auto Loader Ingestion
- Data Quality Framework Design
- Delta Lake Processing
- Lakeflow Spark Declarative Pipelines
- Workflow Orchestration
- Business Analytics Development
- Dashboard Creation



GitHub: https://github.com/your-github-profile

LinkedIn: https://linkedin.com/in/your-linkedin-profile
