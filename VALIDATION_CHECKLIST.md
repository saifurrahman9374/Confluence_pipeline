# MDU Resources Confluence Pipeline - Validation & Testing Checklist

## ✅ Pre-Deployment Validation

Use this checklist to ensure the pipeline is correctly configured before production deployment.

---

## 📋 Environment Setup

### Databricks Workspace
- [ ] Databricks workspace URL accessible
- [ ] DBR version 14.3 LTS or higher available
- [ ] Workspace has Unity Catalog enabled
- [ ] SQL Warehouse with Genie feature enabled
- [ ] Cloud storage access configured (S3/ADLS/GCS)

### Permissions
- [ ] Can create catalogs in Unity Catalog
- [ ] Can create and run DLT pipelines
- [ ] Can create SQL warehouses
- [ ] Can read/write to designated cloud storage
- [ ] Can create jobs/workflows

---

## 📂 File Upload Validation

- [ ] `01_workspace_setup.py` uploaded to workspace
- [ ] `02_data_ingestion_dlt.py` uploaded to workspace
- [ ] `03_operationalize.py` uploaded to workspace
- [ ] All notebooks are in same folder or accessible path
- [ ] README.md and documentation files accessible

---

## 🧪 Step-by-Step Testing

### Test 1: Workspace Setup (01_workspace_setup.py)

**Run the notebook and verify:**

- [ ] Catalog `mdu_resources` created
  ```sql
  SHOW CATALOGS LIKE 'mdu_resources';
  -- Expected: 1 row returned
  ```

- [ ] Three schemas created
  ```sql
  SHOW SCHEMAS IN mdu_resources;
  -- Expected: confluence_bronze, confluence_silver, confluence_gold
  ```

- [ ] Raw data files created
  ```python
  files = dbutils.fs.ls("/tmp/*/mdu_confluence/raw_confluence")
  assert len(files) > 0, "No files generated"
  ```

- [ ] Document counts are correct
  - 50 operational reports
  - 30 safety documents
  - 40 maintenance records
  - 30 meeting notes
  - **Total: 150 documents**

- [ ] No errors in notebook execution
- [ ] All cells completed successfully
- [ ] Output shows: "✓ Synthetic Confluence data written"

**Expected final output:**
```
Total synthetic Confluence documents generated: 150
Breakdown by type:
  - Operational Reports: 50
  - Safety Documents: 30
  - Maintenance Records: 40
  - Meeting Notes: 30
```

---

### Test 2: DLT Pipeline (02_data_ingestion_dlt.py)

**Create DLT Pipeline:**
- [ ] Pipeline created in Databricks UI
- [ ] Pipeline name: `mdu_confluence_ingestion`
- [ ] Catalog set to: `mdu_resources`
- [ ] Target schema: `confluence_silver`
- [ ] Notebook path configured correctly
- [ ] Pipeline mode set (Triggered or Continuous)

**Run Pipeline and verify:**

- [ ] Pipeline starts without errors
- [ ] All tables created in Silver schema
- [ ] Check Bronze table:
  ```sql
  SELECT COUNT(*) FROM mdu_resources.confluence_bronze.confluence_bronze;
  -- Expected: 150 rows
  ```

- [ ] Check Silver main table:
  ```sql
  SELECT COUNT(*) FROM mdu_resources.confluence_silver.confluence_pages_silver;
  -- Expected: 150 rows
  ```

- [ ] Check specialized Silver tables:
  ```sql
  -- Operational reports
  SELECT COUNT(*) FROM mdu_resources.confluence_silver.operational_reports_silver;
  -- Expected: ~50 rows
  
  -- Safety documents
  SELECT COUNT(*) FROM mdu_resources.confluence_silver.safety_documents_silver;
  -- Expected: ~30 rows
  
  -- Maintenance records
  SELECT COUNT(*) FROM mdu_resources.confluence_silver.maintenance_records_silver;
  -- Expected: ~40 rows
  
  -- Meeting notes
  SELECT COUNT(*) FROM mdu_resources.confluence_silver.meeting_notes_silver;
  -- Expected: ~30 rows
  ```

- [ ] Data quality expectations passed
- [ ] No records dropped due to quality checks
- [ ] Pipeline shows "Completed" status
- [ ] Review pipeline event log for warnings/errors

**Check data quality:**
```sql
-- Verify no nulls in required fields
SELECT 
    COUNT(*) as total,
    COUNT(page_id) as with_page_id,
    COUNT(title) as with_title,
    COUNT(body_content) as with_content
FROM mdu_resources.confluence_silver.confluence_pages_silver;
-- Expected: all counts equal (150)
```

---

### Test 3: Gold Layer Creation (03_operationalize.py)

**Run the notebook and verify:**

- [ ] All Gold tables created
  ```sql
  SHOW TABLES IN mdu_resources.confluence_gold;
  -- Expected: 9 tables + 4 views
  ```

- [ ] Check individual Gold tables:
  
  **Facility Performance Metrics:**
  ```sql
  SELECT COUNT(*) FROM mdu_resources.confluence_gold.facility_performance_metrics;
  -- Expected: Multiple rows (depends on facilities × months)
  ```
  
  **Safety Compliance:**
  ```sql
  SELECT COUNT(*) FROM mdu_resources.confluence_gold.safety_compliance_dashboard;
  -- Expected: Multiple rows
  ```
  
  **Maintenance Schedule:**
  ```sql
  SELECT COUNT(*) FROM mdu_resources.confluence_gold.maintenance_schedule;
  -- Expected: ~40 rows (1 per equipment)
  ```
  
  **Executive Dashboard:**
  ```sql
  SELECT * FROM mdu_resources.confluence_gold.executive_dashboard;
  -- Expected: 1 row with summary metrics
  ```
  
  **Facility Overview:**
  ```sql
  SELECT COUNT(*) FROM mdu_resources.confluence_gold.facility_overview;
  -- Expected: 8 rows (8 facilities)
  ```

- [ ] Table comments added
  ```sql
  DESCRIBE EXTENDED mdu_resources.confluence_gold.facility_performance_metrics;
  -- Check "Comment" field is populated
  ```

- [ ] Column comments added
  ```sql
  DESCRIBE mdu_resources.confluence_gold.facility_performance_metrics;
  -- Check individual column comments
  ```

- [ ] Views created successfully
  ```sql
  SELECT * FROM mdu_resources.confluence_gold.top_performing_facilities LIMIT 5;
  SELECT * FROM mdu_resources.confluence_gold.urgent_maintenance_needed LIMIT 5;
  SELECT * FROM mdu_resources.confluence_gold.safety_procedures_needing_review LIMIT 5;
  SELECT * FROM mdu_resources.confluence_gold.recent_operational_performance LIMIT 5;
  ```

- [ ] No errors in notebook execution
- [ ] All cells completed successfully

**Data validation queries:**
```sql
-- Check for reasonable metric values
SELECT 
    facility_name,
    AVG(avg_capacity_factor_pct) as avg_cf,
    SUM(total_generation_mwh) as total_gen
FROM mdu_resources.confluence_gold.facility_performance_metrics
GROUP BY facility_name;
-- Verify capacity factors are between 0-100%
-- Verify generation values are positive

-- Check date consistency
SELECT 
    MIN(year) as earliest_year,
    MAX(year) as latest_year,
    COUNT(DISTINCT facility_name) as unique_facilities
FROM mdu_resources.confluence_gold.facility_performance_metrics;
-- Verify dates are reasonable
```

---

### Test 4: AI/BI Genie Integration

**Setup Genie:**
- [ ] SQL Warehouse has Genie enabled
- [ ] Connect to `mdu_resources.confluence_gold` schema
- [ ] Genie interface loads without errors

**Test Basic Queries:**

1. **Simple Query:**
   - [ ] Input: "Show me all facilities"
   - [ ] Expected: List of 8 facilities
   - [ ] Verify: Query executes in <5 seconds

2. **Aggregation Query:**
   - [ ] Input: "What is our average capacity factor this year?"
   - [ ] Expected: Single number (should be 70-95%)
   - [ ] Verify: Result makes sense

3. **Filtering Query:**
   - [ ] Input: "Which equipment needs maintenance soon?"
   - [ ] Expected: List of equipment with maintenance_priority = HIGH/URGENT/OVERDUE
   - [ ] Verify: Results include equipment_id, facility, days_until_maintenance

4. **Comparison Query:**
   - [ ] Input: "Compare capacity factors across all power plants"
   - [ ] Expected: Table with facility names and capacity factors
   - [ ] Verify: All power generation facilities included

5. **Time-based Query:**
   - [ ] Input: "Show me generation trends by month this year"
   - [ ] Expected: Month-by-month breakdown
   - [ ] Verify: Data for recent months

**Test Advanced Queries (from GENIE_QUESTIONS.md):**
- [ ] Run 5-10 sample questions from the guide
- [ ] Verify each produces meaningful results
- [ ] Check query response times (<10 seconds)
- [ ] Validate data accuracy

---

## 🔍 Data Quality Checks

### Completeness
```sql
-- Check record counts match expectations
SELECT 
    'Bronze' as layer,
    (SELECT COUNT(*) FROM mdu_resources.confluence_bronze.confluence_bronze) as count
UNION ALL
SELECT 
    'Silver - Pages',
    (SELECT COUNT(*) FROM mdu_resources.confluence_silver.confluence_pages_silver)
UNION ALL
SELECT 
    'Silver - Operational',
    (SELECT COUNT(*) FROM mdu_resources.confluence_silver.operational_reports_silver)
UNION ALL
SELECT 
    'Gold - Facility Perf',
    (SELECT COUNT(*) FROM mdu_resources.confluence_gold.facility_performance_metrics);

-- All counts should be > 0
```

### Accuracy
```sql
-- Verify facility names are consistent
SELECT DISTINCT facility_name 
FROM mdu_resources.confluence_gold.facility_overview
ORDER BY facility_name;
-- Expected: 8 facilities (Big Stone, Coyote, Heskett, Lewis & Clark, etc.)

-- Verify metric ranges are reasonable
SELECT 
    MIN(avg_capacity_factor_pct) as min_cf,
    MAX(avg_capacity_factor_pct) as max_cf,
    AVG(avg_capacity_factor_pct) as avg_cf
FROM mdu_resources.confluence_gold.facility_performance_metrics;
-- Expected: min > 0, max < 100, avg between 70-95
```

### Freshness
```sql
-- Check last update timestamps
SELECT 
    'Facility Performance' as table_name,
    MAX(last_updated) as last_update
FROM mdu_resources.confluence_gold.facility_performance_metrics
UNION ALL
SELECT 
    'Executive Dashboard',
    MAX(last_updated)
FROM mdu_resources.confluence_gold.executive_dashboard;
-- Should show recent timestamps (within last hour if just run)
```

---

## 🎯 Performance Validation

### Query Performance
```sql
-- Test query speed on Gold tables
-- All queries should complete in <5 seconds

-- Query 1: Simple aggregation
SELECT COUNT(*) FROM mdu_resources.confluence_gold.facility_overview;

-- Query 2: Filtered aggregation  
SELECT facility_name, AVG(avg_capacity_factor_pct)
FROM mdu_resources.confluence_gold.facility_performance_metrics
WHERE year = YEAR(CURRENT_DATE())
GROUP BY facility_name;

-- Query 3: Complex join
SELECT f.*, m.equipment_count, m.maintenance_due_soon
FROM mdu_resources.confluence_gold.facility_overview f
LEFT JOIN (
    SELECT facility_name, SUM(equipment_count) as equipment_count,
           SUM(maintenance_due_soon_count) as maintenance_due_soon
    FROM mdu_resources.confluence_gold.maintenance_summary_by_equipment
    GROUP BY facility_name
) m ON f.facility_name = m.facility_name;
```

### Pipeline Performance
- [ ] Bronze → Silver pipeline completes in <5 minutes
- [ ] Gold table creation completes in <2 minutes
- [ ] No excessive memory usage
- [ ] No spill to disk during aggregations

---

## 🔒 Security & Governance Validation

### Unity Catalog
- [ ] Catalog ownership set correctly
- [ ] Schema permissions configured
- [ ] Table permissions appropriate
- [ ] Lineage information available
  ```sql
  -- Check lineage in Unity Catalog UI
  -- Navigate to any Gold table
  -- Verify lineage shows: Bronze → Silver → Gold
  ```

### Audit Logging
- [ ] All table accesses logged in Unity Catalog
- [ ] Query history available
- [ ] User access tracked

### Data Classification
- [ ] Confidentiality levels set on sensitive tables
- [ ] PII fields identified (if any)
- [ ] Retention policies defined (optional)

---

## 📊 Dashboard & Visualization Testing

### Create Test Dashboard
- [ ] Create new SQL dashboard in Databricks
- [ ] Add widgets for:
  - Executive summary (executive_dashboard)
  - Top facilities (top_performing_facilities view)
  - Maintenance alerts (urgent_maintenance_needed view)
  - Safety status (safety_compliance_dashboard)
- [ ] Verify all widgets load data
- [ ] Check refresh times (<5 seconds)
- [ ] Share dashboard with test user

---

## 🐛 Error Testing

### Intentional Errors
Test error handling by:

1. **Missing Data:**
   - [ ] Delete some raw files
   - [ ] Run DLT pipeline
   - [ ] Verify: Pipeline continues, logs missing files

2. **Schema Changes:**
   - [ ] Add new field to synthetic data
   - [ ] Run pipeline
   - [ ] Verify: Schema evolution handles new column

3. **Bad Data:**
   - [ ] Add malformed JSON to storage
   - [ ] Run pipeline
   - [ ] Verify: Quality checks catch bad records

4. **Genie Ambiguous Query:**
   - [ ] Ask vague question: "Show me data"
   - [ ] Verify: Genie asks clarifying questions

---

## 📝 Documentation Validation

- [ ] README.md is complete and accurate
- [ ] QUICKSTART.md steps work as written
- [ ] GENIE_QUESTIONS.md samples execute successfully
- [ ] PROJECT_SUMMARY.md reflects actual implementation
- [ ] All file paths and names are correct
- [ ] No broken links in documentation

---

## ✅ Pre-Production Checklist

Before handing off to users:

### Technical
- [ ] All notebooks run without errors
- [ ] All DLT pipelines complete successfully
- [ ] All Gold tables populated with data
- [ ] Genie queries return accurate results
- [ ] Performance meets requirements (<5s queries)
- [ ] No security vulnerabilities

### Documentation
- [ ] User guide created (README.md complete)
- [ ] Quick start guide available (QUICKSTART.md)
- [ ] Sample questions documented (GENIE_QUESTIONS.md)
- [ ] Architecture documented (PROJECT_SUMMARY.md)

### Training
- [ ] Key users trained on Genie interface
- [ ] Analysts trained on Gold table structure
- [ ] Admins trained on pipeline maintenance
- [ ] Documentation reviewed with stakeholders

### Support
- [ ] Support contact established
- [ ] Escalation path defined
- [ ] Monitoring alerts configured
- [ ] Backup/recovery plan documented

---

## 🎯 Success Criteria

Project is ready for production when:

- ✅ All validation tests pass
- ✅ Query performance meets SLA (<5s for 95% of queries)
- ✅ Data quality checks pass (>99% completeness)
- ✅ User acceptance testing completed
- ✅ Documentation signed off
- ✅ Training completed for all user groups
- ✅ Monitoring and alerting active

---

## 📊 Validation Summary Report

Use this template to document validation results:

```
MDU RESOURCES CONFLUENCE PIPELINE - VALIDATION REPORT
Date: [DATE]
Validator: [NAME]

ENVIRONMENT:
- Workspace URL: _______________
- DBR Version: _______________
- Unity Catalog: ☐ Enabled ☐ Disabled
- Genie Enabled: ☐ Yes ☐ No

TEST RESULTS:
- Workspace Setup: ☐ Pass ☐ Fail
- DLT Pipeline: ☐ Pass ☐ Fail  
- Gold Layer: ☐ Pass ☐ Fail
- Genie Integration: ☐ Pass ☐ Fail
- Data Quality: ☐ Pass ☐ Fail
- Performance: ☐ Pass ☐ Fail
- Security: ☐ Pass ☐ Fail

RECORD COUNTS:
- Bronze: _____ (expected: 150)
- Silver Pages: _____ (expected: 150)
- Gold Facilities: _____ (expected: 8)

QUERY PERFORMANCE:
- Avg Query Time: _____ seconds
- Max Query Time: _____ seconds

ISSUES FOUND:
[List any issues or concerns]

RECOMMENDATIONS:
[List any recommendations for improvement]

SIGN-OFF:
Ready for Production: ☐ Yes ☐ No
Validator Signature: _____________
Date: _____________
```

---

## 🚀 Post-Validation Next Steps

Once validation passes:

1. **Deploy to Production**
   - [ ] Schedule DLT pipeline refresh
   - [ ] Set up Gold layer refresh job
   - [ ] Configure monitoring alerts

2. **User Rollout**
   - [ ] Grant access to Gold schema
   - [ ] Distribute GENIE_QUESTIONS.md
   - [ ] Schedule training sessions

3. **Monitoring**
   - [ ] Set up daily health checks
   - [ ] Monitor query patterns
   - [ ] Track user adoption

4. **Optimization**
   - [ ] Review slow queries
   - [ ] Optimize table structures
   - [ ] Add indexes if needed

---

**Validation Status**: ☐ In Progress ☐ Complete ☐ Failed  
**Approved For Production**: ☐ Yes ☐ No

*Use this checklist to ensure complete validation before production deployment*

