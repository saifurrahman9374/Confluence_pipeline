# MDU Resources - Confluence to Delta Pipeline for AI/BI Genie

## 🎯 Overview

This project implements a complete data pipeline for ingesting Confluence documentation from MDU Resources Group (a diversified energy company) into Databricks Delta Lake, making it queryable via AI/BI Genie using natural language.

### Business Context
**MDU Resources Group** operates:
- Electric utilities and power generation plants
- Natural gas distribution systems
- Pipeline and energy services
- Construction materials and contracting

This pipeline enables executives, analysts, and operations teams to ask natural language questions about their operational data, safety procedures, maintenance records, and documentation.

---

## 🏗️ Architecture

```
Confluence JSON Data
        ↓
    [Bronze Layer]
    Raw JSON ingestion
    (Auto Loader)
        ↓
    [Silver Layer]
    Normalized & enriched
    (DLT Pipeline)
        ↓
    [Gold Layer]
    Business metrics & KPIs
    (Aggregated tables)
        ↓
    AI/BI Genie
    Natural language queries
```

### Medallion Architecture Layers

#### 🥉 Bronze Layer
- **Purpose**: Raw data ingestion
- **Technology**: Auto Loader (incremental processing)
- **Format**: JSON files from Confluence
- **Tables**: `confluence_bronze`

#### 🥈 Silver Layer
- **Purpose**: Normalized, cleaned, and enriched data
- **Technology**: Delta Live Tables (DLT)
- **Quality**: Data validation and quality checks
- **Tables**:
  - `confluence_pages_silver` - All pages with metadata
  - `operational_reports_silver` - Extracted operational metrics
  - `safety_documents_silver` - Safety procedures
  - `maintenance_records_silver` - Equipment maintenance
  - `meeting_notes_silver` - Meeting documentation
  - `document_summary_silver` - Content analytics

#### 🥇 Gold Layer
- **Purpose**: Business-ready metrics for reporting
- **Technology**: Spark SQL aggregations
- **Optimization**: Pre-computed KPIs for fast queries
- **Tables**:
  - `facility_performance_metrics` - Operational KPIs
  - `safety_compliance_dashboard` - Safety metrics
  - `maintenance_schedule` - Equipment maintenance
  - `document_analytics` - Content trends
  - `executive_dashboard` - Executive summary
  - `facility_overview` - Comprehensive facility info

---

## 📋 Prerequisites

### Databricks Workspace Requirements
- **DBR Version**: 14.3 LTS or higher
- **Unity Catalog**: Enabled
- **Features Required**:
  - Delta Live Tables (DLT)
  - AI/BI Genie (formerly SQL Warehouse with Genie)
  - Cloud storage access (AWS S3, Azure ADLS, or GCS)

### Permissions Needed
- Create catalogs and schemas in Unity Catalog
- Create and run DLT pipelines
- Create and query SQL warehouses
- Read/write access to cloud storage

---

## 🚀 Getting Started

### Step 1: Workspace Setup

Run notebook **01_workspace_setup.py** to:
- Create Unity Catalog structure (`mdu_resources` catalog)
- Generate synthetic Confluence data (150+ realistic documents)
- Store data in cloud storage for ingestion

```sql
-- Catalog structure created:
mdu_resources/
├── confluence_bronze/   -- Raw data
├── confluence_silver/   -- Normalized data
└── confluence_gold/     -- Business metrics
```

**Run the notebook:**
```python
# In Databricks notebook
%run ./01_workspace_setup
```

**What you'll get:**
- 50 operational reports (power plants, pipelines)
- 30 safety procedures (OSHA compliance, PPE, emergency)
- 40 maintenance records (equipment tracking, schedules)
- 30 meeting notes (status updates, decisions)

---

### Step 2: Data Ingestion with Delta Live Tables

Create and run a **DLT Pipeline** using **02_data_ingestion_dlt.py**:

#### Create DLT Pipeline (UI Steps):
1. Go to **Workflows** → **Delta Live Tables**
2. Click **Create Pipeline**
3. Configure:
   - **Pipeline Name**: `mdu_confluence_ingestion`
   - **Product Edition**: Advanced or Pro
   - **Notebook**: `02_data_ingestion_dlt.py`
   - **Target Catalog**: `mdu_resources`
   - **Storage Location**: Your cloud storage path
   - **Pipeline Mode**: Triggered or Continuous
4. Click **Create**
5. Click **Start** to run the pipeline

#### Pipeline Configuration (JSON):
```json
{
  "name": "mdu_confluence_ingestion",
  "catalog": "mdu_resources",
  "target": "confluence_silver",
  "storage": "/mnt/dlt/mdu_confluence",
  "configuration": {
    "catalog_name": "mdu_resources",
    "raw_data_path": "/tmp/*/mdu_confluence/raw_confluence"
  },
  "clusters": [
    {
      "label": "default",
      "autoscale": {
        "min_workers": 1,
        "max_workers": 5
      }
    }
  ],
  "libraries": [
    {
      "notebook": {
        "path": "02_data_ingestion_dlt"
      }
    }
  ],
  "continuous": false
}
```

**What it does:**
- Ingests JSON files using Auto Loader (Bronze)
- Parses and normalizes content (Silver)
- Extracts metrics from text using regex
- Applies data quality checks
- Handles schema evolution

---

### Step 3: Create Gold Layer Metrics

Run notebook **03_operationalize.py** to:
- Aggregate Silver data into business metrics
- Create pre-computed KPIs for fast queries
- Add table/column comments for Genie
- Create convenience views for common queries

```python
# In Databricks notebook
%run ./03_operationalize
```

**What you'll get:**
- 9 Gold tables with business-ready metrics
- 4 convenience views for common queries
- Rich metadata for AI/BI Genie
- Optimized for sub-second query performance

---

### Step 4: Query with AI/BI Genie

1. **Enable Genie on the Gold Schema:**
   - Go to **SQL Warehouse** in Databricks
   - Navigate to `mdu_resources.confluence_gold` schema
   - Enable AI/BI Genie

2. **Start Asking Questions:**
   - Open AI/BI Genie interface
   - Use questions from **GENIE_QUESTIONS.md**
   - Examples:
     - "Show me the top performing facilities this year"
     - "Which equipment needs maintenance soon?"
     - "What is our average capacity factor?"

3. **Create Dashboards:**
   - Save frequently used queries
   - Build executive dashboards
   - Share with stakeholders

---

## 📊 Data Model

### Key Entities

#### Facilities
- **Power Plants**: Big Stone, Coyote Station, Heskett, Lewis & Clark
- **Pipelines**: Montana-Dakota, WBI Energy Transmission
- **Gas Distribution**: Cascade Natural Gas, Intermountain Gas

#### Metrics Tracked
- **Operations**: Capacity factor, generation, availability, outages
- **Safety**: Procedures, compliance status, incidents
- **Maintenance**: Schedules, costs, equipment availability
- **Documentation**: Content volume, trends, authors

### Relationships
```
Facilities
    ├─→ Operational Reports (performance metrics)
    ├─→ Maintenance Records (equipment tracking)
    ├─→ Safety Documents (procedures applicable)
    └─→ Meeting Notes (facility discussions)
```

---

## 🎯 Use Cases

### 1. Operations Performance Monitoring
**Persona**: Operations Manager

**Questions**:
- What is our fleet-wide capacity factor?
- Which plants are underperforming?
- Show me generation trends by month
- Compare forced outage hours across facilities

**Tables**: `facility_performance_metrics`, `facility_overview`

---

### 2. Safety Compliance Tracking
**Persona**: Safety Director

**Questions**:
- Which safety procedures are overdue for review?
- Show me our safety compliance status
- How many procedures reference OSHA?
- What is our incident rate by facility?

**Tables**: `safety_compliance_dashboard`, `safety_procedure_inventory`

---

### 3. Maintenance Planning
**Persona**: Maintenance Manager

**Questions**:
- Which equipment needs maintenance this week?
- What is our maintenance cost by equipment type?
- Show me equipment with low availability
- Compare MTBF across turbines

**Tables**: `maintenance_schedule`, `maintenance_summary_by_equipment`

---

### 4. Executive Reporting
**Persona**: VP of Operations

**Questions**:
- Show me our executive dashboard
- What are our year-to-date key metrics?
- Compare this quarter to last quarter
- Which facilities are rated "Excellent"?

**Tables**: `executive_dashboard`, `facility_overview`

---

## 📝 Sample Queries

### SQL (Traditional)
```sql
-- Top 5 performing facilities
SELECT 
    facility_name,
    facility_type,
    AVG(avg_capacity_factor_pct) as avg_capacity_factor,
    SUM(total_generation_mwh) as total_generation_ytd
FROM mdu_resources.confluence_gold.facility_performance_metrics
WHERE year = YEAR(CURRENT_DATE())
GROUP BY facility_name, facility_type
ORDER BY avg_capacity_factor DESC
LIMIT 5;
```

### Genie (Natural Language)
```
Show me the top 5 facilities by capacity factor this year
```
*(Genie automatically generates and executes the SQL above)*

---

## 🔧 Maintenance & Operations

### Refresh Schedules

#### Bronze → Silver (DLT Pipeline)
- **Mode**: Continuous or Scheduled
- **Recommended**: Run every 1-4 hours
- **Trigger**: New files in cloud storage

#### Silver → Gold
- **Mode**: Scheduled job
- **Recommended**: Run daily or after DLT pipeline
- **Trigger**: Databricks Job or Workflow

### Monitoring

**Check DLT Pipeline Health:**
```sql
SELECT * FROM event_log WHERE level = 'ERROR';
```

**Check Data Freshness:**
```sql
SELECT 
    MAX(last_updated) as last_gold_update
FROM mdu_resources.confluence_gold.executive_dashboard;
```

**Check Record Counts:**
```sql
SELECT 
    'Bronze' as layer, COUNT(*) as records 
FROM mdu_resources.confluence_bronze.confluence_bronze
UNION ALL
SELECT 
    'Silver', COUNT(*) 
FROM mdu_resources.confluence_silver.confluence_pages_silver
UNION ALL
SELECT 
    'Gold - Facility Performance', COUNT(*) 
FROM mdu_resources.confluence_gold.facility_performance_metrics;
```

---

## 🎨 Customization

### Adding New Document Types

1. **Update Workspace Setup** (01_workspace_setup.py):
   - Add document generation function
   - Include in `all_documents` list

2. **Update DLT Pipeline** (02_data_ingestion_dlt.py):
   - Create new Silver table with `@dlt.table`
   - Add data quality expectations

3. **Update Gold Layer** (03_operationalize.py):
   - Add aggregations for new metrics
   - Update views and dashboards

### Adding New Facilities

Update `FACILITIES` list in **01_workspace_setup.py**:
```python
FACILITIES.append({
    "name": "New Facility Name",
    "type": "Power Generation",
    "location": "State",
    "capacity_mw": 500
})
```

### Custom Metrics

Add to Gold layer (03_operationalize.py):
```python
custom_metrics = (
    silver_table
    .groupBy("dimension")
    .agg(
        avg("metric").alias("avg_metric"),
        sum("metric").alias("total_metric")
    )
)

custom_metrics.write.saveAsTable("confluence_gold.custom_metrics")
```

---

## 📈 Performance Optimization

### Query Performance
- **Gold tables**: Pre-aggregated for fast queries
- **Indexes**: Automatically managed by Delta Lake
- **Partitioning**: By year/month for time-based queries
- **Caching**: Genie caches frequent queries

### Cost Optimization
- Use **triggered** DLT mode instead of continuous
- Schedule Gold refresh during off-peak hours
- Set appropriate cluster sizing for workload
- Use **Serverless** SQL Warehouses for Genie

---

## 🐛 Troubleshooting

### Issue: DLT Pipeline Fails

**Check:**
```python
# In notebook
display(spark.table("event_log").where("level = 'ERROR'"))
```

**Common Fixes:**
- Verify storage paths are accessible
- Check Unity Catalog permissions
- Ensure raw data files exist
- Review schema evolution errors

### Issue: Genie Can't Find Tables

**Verify:**
```sql
SHOW TABLES IN mdu_resources.confluence_gold;
```

**Fixes:**
- Run REFRESH command on tables
- Check Unity Catalog grants
- Verify SQL Warehouse has access to catalog
- Ensure Genie is enabled on the schema

### Issue: No Data in Gold Tables

**Check Silver Layer:**
```sql
SELECT COUNT(*) 
FROM mdu_resources.confluence_silver.confluence_pages_silver;
```

**If empty:**
- Verify DLT pipeline ran successfully
- Check Bronze layer has data
- Review DLT data quality expectations

---

## 📚 Additional Resources

### Databricks Documentation
- [Delta Live Tables](https://docs.databricks.com/delta-live-tables/index.html)
- [Unity Catalog](https://docs.databricks.com/data-governance/unity-catalog/index.html)
- [AI/BI Genie](https://docs.databricks.com/sql/user/genie/index.html)
- [Auto Loader](https://docs.databricks.com/ingestion/auto-loader/index.html)

### MDU Resources
- [Company Website](https://www.mdu.com/)
- Corporate documentation and reports

---

## 🤝 Contributing

To extend this pipeline:

1. **Add new document types** in workspace setup
2. **Create Silver tables** in DLT pipeline
3. **Build Gold metrics** in operationalize notebook
4. **Add Genie questions** to GENIE_QUESTIONS.md
5. **Update README** with new use cases

---

## 📄 Files in This Project

```
mdu-confluence-pipeline/
├── 01_workspace_setup.py          # Generate synthetic data
├── 02_data_ingestion_dlt.py       # DLT pipeline (Bronze→Silver)
├── 03_operationalize.py           # Gold layer creation
├── GENIE_QUESTIONS.md             # Natural language questions
└── README.md                      # This file
```

---

## ✅ Success Criteria

After completing this pipeline, you should be able to:

- [x] Query 150+ synthetic Confluence documents
- [x] Ask natural language questions via Genie
- [x] View operational metrics for 8 facilities
- [x] Track 40+ equipment maintenance schedules
- [x] Monitor 15+ safety procedures
- [x] Generate executive dashboards
- [x] Answer questions in seconds, not hours

---

## 🎓 Learning Objectives

This project demonstrates:

1. **Medallion Architecture** - Bronze, Silver, Gold layers
2. **Delta Live Tables** - Declarative data pipelines
3. **Unity Catalog** - Data governance and lineage
4. **Auto Loader** - Incremental file ingestion
5. **AI/BI Genie** - Natural language to SQL
6. **Data Quality** - Expectations and validation
7. **Performance Optimization** - Pre-aggregation strategies

---

## 🚀 Next Steps

1. **Run the notebooks** in order (01 → 02 → 03)
2. **Enable Genie** on the Gold schema
3. **Try sample questions** from GENIE_QUESTIONS.md
4. **Create dashboards** for your use cases
5. **Customize** with your own data sources

---

## 📧 Support

For questions or issues:
- Review Databricks documentation
- Check troubleshooting section above
- Verify all prerequisites are met
- Review DLT pipeline event logs

---

**Built with ❤️ for MDU Resources using Databricks Lakehouse Platform**

*Last Updated: 2024*

