# Manufacturing Production & Quality Analytics

## End-to-End Data Engineering Project

**Technologies:** Databricks • PySpark • Delta Lake • Lakeflow Spark Declarative Pipelines (SDP) • Medallion Architecture • Databricks Workflows • AI/BI Dashboard

---

## Project Overview

This project implements an end-to-end Manufacturing Production & Quality Analytics platform using Databricks. The solution ingests raw manufacturing datasets, applies data quality validations, transforms records through a Medallion Architecture (Bronze, Silver, Gold), orchestrates processing using Databricks Workflows, and delivers business insights through interactive analytics dashboards.

The project demonstrates modern data engineering practices including automated ingestion, data quality management, Delta Lake storage, pipeline orchestration, and business reporting.

---

## Business Problem

Manufacturing organizations generate operational data from multiple systems including production activities, machine performance, quality inspections, and downtime tracking.

Because these datasets are stored independently, business users often spend significant time manually combining files to answer critical operational questions such as:

- How many units were produced?
- Which machines perform best?
- What are the primary causes of downtime?
- What is the product defect rate?
- Which factories contribute the highest output?

Additionally, source files frequently contain:

- Missing identifiers
- Duplicate records
- Invalid dates and timestamps
- Inconsistent text values
- Incorrect production quantities
- Invalid quality measurements

These issues reduce the reliability of operational reporting.

---

## Project Objectives

The solution aims to:

- Ingest manufacturing CSV datasets into Databricks
- Preserve raw source data
- Standardize and cleanse records
- Apply data quality validation rules
- Separate valid and rejected records
- Build business-ready Gold analytics tables
- Automate processing using Lakeflow SDP
- Schedule execution using Databricks Workflows
- Deliver insights through dashboards

---

## Architecture

### Medallion Architecture

```text
CSV Files
    │
    ▼
 Bronze Layer
 (Raw Data)
    │
    ▼
 Silver Layer
 (Validated Data)
    │
    ▼
 Gold Layer
 (Business Analytics)
    │
    ▼
 Databricks Workflow
    │
    ▼
 AI/BI Dashboard
```

### Technology Stack

| Component | Technology |
|------------|------------|
| Data Platform | Databricks |
| Processing Engine | PySpark |
| Storage Format | Delta Lake |
| Pipeline Framework | Lakeflow SDP |
| Architecture | Medallion Architecture |
| Orchestration | Databricks Workflows |
| Dashboarding | Databricks AI/BI Dashboard |
| Alternative Reporting | Power BI |

---

## Source Datasets

The project processes four manufacturing datasets.

### 1. machines.csv

Machine master data.

Key fields:

- machine_id
- machine_name
- factory_id
- factory_name
- production_line
- machine_type
- installation_date
- machine_status
- ideal_units_per_hour

---

### 2. production.csv

Production activity records.

Key fields:

- production_id
- production_date
- machine_id
- product_id
- product_name
- shift_name
- units_produced
- ideal_units
- production_start
- production_end

---

### 3. quality_inspections.csv

Quality inspection information.

Key fields:

- inspection_id
- production_id
- inspected_units
- defective_units
- good_units
- defect_type
- inspection_result

---

### 4. machine_downtime.csv

Machine downtime tracking.

Key fields:

- downtime_id
- production_id
- machine_id
- downtime_start
- downtime_end
- downtime_minutes
- downtime_reason
- maintenance_required

---

## Dataset Relationships

```text
Machines
   │
   └── machine_id
          │
          ▼
Production
   │
   └── production_id
          │
     ┌────┴────┐
     ▼         ▼
Quality     Downtime
```

Relationships:

- machines.machine_id → production.machine_id
- production.production_id → quality_inspections.production_id
- production.production_id → machine_downtime.production_id
- machines.machine_id → machine_downtime.machine_id

---

# Bronze Layer

The Bronze Layer stores raw source records exactly as received.

### Features

- Auto Loader ingestion using cloudFiles
- Source columns preserved as strings
- Raw values retained
- Metadata tracking
- Delta streaming tables

### Bronze Tables

| Source File | Bronze Table |
|------------|--------------|
| machines.csv | bronze_machines |
| production.csv | bronze_production |
| quality_inspections.csv | bronze_quality_inspections |
| machine_downtime.csv | bronze_machine_downtime |

### Added Metadata

- ingestion_timestamp
- source_file_name

---

# Silver Layer

The Silver Layer performs cleansing, standardization, and validation.

## Standardization

### Text Processing

- Trim whitespace
- Convert names to Title Case
- Convert shifts to Upper Case
- Standardize defect and downtime descriptions
- Convert maintenance flag to Boolean

---

## Validation Rules

### Machines

- Machine ID required
- Machine Name required
- Factory ID required
- Installation date valid
- Capacity non-negative
- Machine ID unique

### Production

- Production ID required
- Machine ID required
- Valid production date
- Non-negative quantities
- Valid timestamps
- End time greater than start time
- Unique production ID

### Quality Inspections

- Inspection ID required
- Production ID required
- Valid inspection date
- Inspected units > 0
- Defective units ≤ inspected units
- Good + Defective = Inspected
- Unique inspection ID

### Downtime

- Downtime ID required
- Machine ID required
- Valid timestamps
- End time greater than start time
- Non-negative downtime
- Valid Boolean values
- Unique downtime ID

---

## Silver Outputs

For every source:

1. Validated staging table
2. Valid records table
3. Rejected records table

### Tables Produced

| Valid Tables | Rejected Tables |
|--------------|----------------|
| silver_machines | silver_machines_rejected |
| silver_production | silver_production_rejected |
| silver_quality_inspections | silver_quality_inspections_rejected |
| silver_machine_downtime | silver_machine_downtime_rejected |

---

# Gold Layer

The Gold Layer contains business-ready analytics.

## Gold Tables

### gold_daily_production

Daily production performance.

Metrics:

- Total Units Produced
- Total Ideal Units
- Output Efficiency %
- Production Runs

---

### gold_machine_performance

Machine-level analytics.

Metrics:

- Units Produced
- Run Minutes
- Downtime Minutes
- Machine Performance %

---

### gold_quality_analysis

Quality analytics.

Metrics:

- Inspected Units
- Good Units
- Defective Units
- Defect Rate %

---

### gold_downtime_analysis

Downtime analytics.

Metrics:

- Downtime Minutes
- Downtime Events
- Downtime Reasons
- Maintenance Requirements

---

# Lakeflow SDP Pipeline

The entire solution is implemented within a single Lakeflow Spark Declarative Pipeline.

### Pipeline Responsibilities

- Bronze ingestion
- Silver transformation
- Validation handling
- Gold aggregation
- Dependency management

Lakeflow automatically resolves execution order based on table dependencies.

---

# Databricks Workflow

Workflow Name:

```text
manufacturing_analytics_workflow
```

### Workflow Steps

1. Execute Lakeflow SDP Pipeline
2. Run Validation Notebook
3. Verify Execution Status

### Benefits

- Automated scheduling
- Monitoring
- Dependency handling
- Operational reliability

---

# Dashboard Design

## Page 1: Production Overview

### KPIs

- Total Units Produced
- Total Ideal Units
- Output vs Ideal %
- Production Runs

### Visualizations

- Daily Production Trend
- Factory-wise Production
- Product-wise Production
- Category-wise Production

---

## Page 2: Machine Performance

### KPIs

- Total Machines
- Total Units Produced
- Total Run Minutes
- Total Downtime Minutes

### Visualizations

- Machine Production
- Performance %
- Production Line Performance
- Machine Downtime

---

## Page 3: Quality & Downtime

### KPIs

- Total Inspected Units
- Total Defective Units
- Total Good Units
- Defect Rate %

### Visualizations

- Defects by Product
- Defect Type Distribution
- Downtime by Reason
- Machine-wise Downtime

---

# Business Questions Answered

The dashboard provides answers to:

1. How many units were produced?
2. How does actual output compare with ideal production?
3. Which factory produced the highest output?
4. Which product category contributes the most production?
5. Which machine produced the highest output?
6. Which machine experiences the highest downtime?
7. What is the overall defect rate?
8. Which defect type occurs most often?
9. Which products have the highest defective units?
10. What are the major causes of downtime?
11. How many records were rejected?
12. How much source data was successfully processed?

---

# Project Deliverables

### Bronze Layer

- bronze_machines
- bronze_production
- bronze_quality_inspections
- bronze_machine_downtime

### Silver Layer

- silver_machines
- silver_machines_rejected
- silver_production
- silver_production_rejected
- silver_quality_inspections
- silver_quality_inspections_rejected
- silver_machine_downtime
- silver_machine_downtime_rejected

### Gold Layer

- gold_daily_production
- gold_machine_performance
- gold_quality_analysis
- gold_downtime_analysis

### Additional Components

- Lakeflow SDP Pipeline
- Databricks Workflow
- Validation Notebook
- AI/BI Dashboard

---

# Expected Outcomes

After implementation, the organization gains:

- Automated data ingestion
- Reliable manufacturing reporting
- Improved data quality
- Production efficiency monitoring
- Downtime visibility
- Quality management insights
- Scalable analytics architecture

---

## Final Workflow

```text
Machines CSV
Production CSV
Quality CSV
Downtime CSV
        │
        ▼
    Bronze Layer
        │
        ▼
    Silver Layer
(Valid + Rejected)
        │
        ▼
     Gold Layer
        │
        ▼
 Lakeflow SDP
        │
        ▼
Databricks Workflow
        │
        ▼
  AI/BI Dashboard
```

**This project demonstrates an end-to-end modern Data Engineering solution for Manufacturing Analytics using the Databricks Lakehouse Platform.**
