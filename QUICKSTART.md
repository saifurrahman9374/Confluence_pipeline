# MDU Resources Confluence Pipeline - Quick Start Guide

## 🚀 5-Minute Setup

This guide gets you from zero to querying with AI/BI Genie in just a few steps.

---

## Prerequisites Checklist

- [ ] Databricks workspace with DBR 14.3 LTS or higher
- [ ] Unity Catalog enabled
- [ ] Delta Live Tables available
- [ ] SQL Warehouse with Genie enabled
- [ ] Permissions to create catalogs and run pipelines

---

## Step 1: Upload Notebooks (2 minutes)

1. **Download or clone** this repository
2. **Upload to Databricks**:
   - Go to Workspace → Your folder
   - Click "Import"
   - Upload all `.py` files:
     - `01_workspace_setup.py`
     - `02_data_ingestion_dlt.py`
     - `03_operationalize.py`

---

## Step 2: Run Workspace Setup (1 minute)

1. Open `01_workspace_setup.py`
2. Click **"Run All"**
3. Wait for completion (~30-60 seconds)

**What it does:**
- Creates `mdu_resources` catalog
- Generates 150+ synthetic documents
- Stores data in cloud storage

**Success indicators:**
```
✓ Created catalog: mdu_resources
✓ Generated 50 operational reports
✓ Generated 30 safety documents
✓ Generated 40 maintenance documents
✓ Generated 30 meeting notes
```

---

## Step 3: Create DLT Pipeline (1 minute)

### Option A: Using UI

1. Go to **Workflows** → **Delta Live Tables**
2. Click **"Create Pipeline"**
3. Fill in:
   - **Name**: `mdu_confluence_ingestion`
   - **Notebook**: Select `02_data_ingestion_dlt.py`
   - **Catalog**: `mdu_resources`
   - **Target Schema**: `confluence_silver`
   - **Storage**: `/mnt/dlt/mdu_confluence`
4. Click **"Create"**
5. Click **"Start"**

### Option B: Using API/CLI

```bash
databricks pipelines create \
  --name "mdu_confluence_ingestion" \
  --catalog "mdu_resources" \
  --target "confluence_silver" \
  --notebook-path "/path/to/02_data_ingestion_dlt"
```

**Wait for pipeline to complete** (~2-3 minutes)

---

## Step 4: Create Gold Layer (1 minute)

1. Open `03_operationalize.py`
2. Click **"Run All"**
3. Wait for completion (~30-60 seconds)

**Success indicators:**
```
✓ Created table: facility_performance_metrics
✓ Created table: safety_compliance_dashboard
✓ Created table: maintenance_schedule
✓ Created table: executive_dashboard
✓ Added table and column comments for AI/BI Genie
```

---

## Step 5: Query with Genie! (30 seconds)

1. Go to **SQL Workspace**
2. Open **AI/BI Genie**
3. Connect to schema: `mdu_resources.confluence_gold`
4. Try these questions:

```
Show me all facilities

What is our average capacity factor this year?

Which equipment needs maintenance soon?

Show me the top performing power plants
```

---

## 🎉 You're Done!

You now have a fully functional data pipeline with:
- ✅ 150+ synthetic documents
- ✅ Medallion architecture (Bronze → Silver → Gold)
- ✅ 9 business-ready Gold tables
- ✅ AI/BI Genie enabled for natural language queries

---

## Quick Validation

Run these queries in SQL to verify:

```sql
-- Check catalog exists
SHOW CATALOGS LIKE 'mdu_resources';

-- Check tables
SHOW TABLES IN mdu_resources.confluence_gold;

-- Check data
SELECT COUNT(*) FROM mdu_resources.confluence_gold.facility_overview;
-- Expected: 8 rows (8 facilities)

-- Check recent data
SELECT * FROM mdu_resources.confluence_gold.executive_dashboard;
-- Expected: 1 row with summary metrics
```

---

## Sample Genie Queries

Copy and paste these into Genie:

**Executive View:**
```
Show me the executive dashboard
```

**Operations:**
```
Compare capacity factors across all power plants this year
```

**Safety:**
```
Which safety procedures are due for review?
```

**Maintenance:**
```
List all equipment with urgent maintenance priorities
```

**Facilities:**
```
Tell me about Big Stone Plant
```

---

## Troubleshooting

### Issue: "Catalog not found"
**Fix:** Re-run notebook `01_workspace_setup.py`

### Issue: "Table not found"
**Fix:** Verify DLT pipeline completed successfully, then re-run `03_operationalize.py`

### Issue: "No data in tables"
**Fix:** Check DLT pipeline logs for errors. Verify Bronze layer has data:
```sql
SELECT COUNT(*) FROM mdu_resources.confluence_bronze.confluence_bronze;
```

### Issue: "Genie can't understand my question"
**Fix:** 
- Be more specific ("Big Stone Plant" not just "Big Stone")
- Use table column names from schema
- Refer to GENIE_QUESTIONS.md for examples

---

## Next Steps

1. **Explore the data** - Browse Unity Catalog tables
2. **Try more questions** - See GENIE_QUESTIONS.md for 100+ examples
3. **Create dashboards** - Save frequently used queries
4. **Customize** - Add your own data sources
5. **Share** - Give stakeholders access to Gold tables

---

## Key Tables for Genie

| Table | Best For | Example Question |
|-------|----------|------------------|
| `executive_dashboard` | High-level KPIs | "Show me our executive summary" |
| `facility_performance_metrics` | Operations | "Which facilities performed best last quarter?" |
| `facility_overview` | Facility info | "Tell me about Coyote Station" |
| `maintenance_schedule` | Maintenance | "What maintenance is due this week?" |
| `safety_procedure_inventory` | Safety | "Which procedures are overdue?" |

---

## Architecture Recap

```
Confluence JSON
    ↓ (01_workspace_setup.py)
Bronze Layer
    ↓ (02_data_ingestion_dlt.py - Auto Loader)
Silver Layer
    ↓ (03_operationalize.py - Aggregations)
Gold Layer
    ↓ (AI/BI Genie)
Natural Language Queries
```

---

## Performance Tips

- **Gold tables** are optimized for sub-second queries
- **Pre-aggregated metrics** reduce computation time
- **Table comments** help Genie understand your data
- **Views** provide shortcuts to common queries

---

## Common Questions

**Q: Can I use my own Confluence data?**  
A: Yes! Replace synthetic data generation with Confluence API calls in `01_workspace_setup.py`

**Q: How often should I refresh the pipeline?**  
A: Bronze→Silver: Every 1-4 hours. Silver→Gold: Daily or on-demand

**Q: Can I add more facilities or document types?**  
A: Yes! Update the configuration in `01_workspace_setup.py` and re-run

**Q: How much does this cost?**  
A: Depends on cluster size and query frequency. Use Serverless for cost optimization

---

## Support Resources

- **Full Documentation**: See README.md
- **Sample Questions**: See GENIE_QUESTIONS.md
- **Databricks Docs**: [docs.databricks.com](https://docs.databricks.com)
- **DLT Guide**: [Delta Live Tables Docs](https://docs.databricks.com/delta-live-tables/)

---

**Ready to explore your data with AI? Start asking questions in Genie! 🚀**

