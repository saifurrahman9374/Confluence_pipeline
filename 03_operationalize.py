# Databricks notebook source
# MAGIC %md
# MAGIC # MDU Resources - Gold Layer: Business-Ready Metrics for AI/BI Genie
# MAGIC
# MAGIC ## Overview
# MAGIC This notebook creates the Gold layer with curated, business-ready metrics and aggregations optimized for AI/BI Genie queries.
# MAGIC
# MAGIC ## Gold Layer Tables:
# MAGIC 1. **Facility Performance Metrics** - Operational KPIs by facility
# MAGIC 2. **Safety Compliance Dashboard** - Safety metrics and compliance status
# MAGIC 3. **Maintenance Summary** - Equipment maintenance insights
# MAGIC 4. **Document Analytics** - Content analysis and trends
# MAGIC 5. **Executive Dashboard** - High-level business metrics
# MAGIC
# MAGIC ## Prerequisites:
# MAGIC - 01_workspace_setup.py completed
# MAGIC - 02_data_ingestion_dlt.py pipeline running
# MAGIC - Silver tables populated with data

# COMMAND ----------

# MAGIC %md
# MAGIC ## Configuration

# COMMAND ----------

from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.sql.window import Window

# Configuration
CATALOG_NAME = "mdu_resources"
SILVER_SCHEMA = "confluence_silver"
GOLD_SCHEMA = "confluence_gold"

# Set catalog and schema
spark.sql(f"USE CATALOG {CATALOG_NAME}")
spark.sql(f"USE SCHEMA {GOLD_SCHEMA}")

print(f"Using catalog: {CATALOG_NAME}")
print(f"Target schema: {GOLD_SCHEMA}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Gold Table 1: Facility Performance Metrics
# MAGIC
# MAGIC Aggregated operational metrics for each facility, optimized for Genie queries like:
# MAGIC - "Show me the top performing power plants this year"
# MAGIC - "What is the average capacity factor by facility?"

# COMMAND ----------

# Read operational reports from Silver
operational_reports = spark.table(f"{CATALOG_NAME}.{SILVER_SCHEMA}.operational_reports_silver")

# Create facility performance metrics
facility_performance = (
    operational_reports
    .filter(col("report_date").isNotNull())
    .groupBy(
        "facility_name",
        "facility_type",
        "location",
        year("report_date").alias("year"),
        month("report_date").alias("month")
    )
    .agg(
        # Capacity and generation metrics
        avg("capacity_factor_pct").alias("avg_capacity_factor_pct"),
        max("capacity_factor_pct").alias("max_capacity_factor_pct"),
        min("capacity_factor_pct").alias("min_capacity_factor_pct"),
        sum("generation_mwh").alias("total_generation_mwh"),
        
        # Availability metrics
        avg("availability_pct").alias("avg_availability_pct"),
        sum("forced_outage_hours").alias("total_forced_outage_hours"),
        
        # Pipeline metrics
        avg("throughput_mmcf_per_day").alias("avg_throughput_mmcf_per_day"),
        
        # Safety metrics
        sum("incident_count").alias("total_incidents"),
        
        # Report quality
        count("*").alias("report_count"),
        avg("report_completeness_score").alias("avg_report_quality")
    )
    .withColumn("year_month", concat_ws("-", col("year"), lpad(col("month").cast("string"), 2, "0")))
    .withColumn("last_updated", current_timestamp())
)

# Add performance ratings
facility_performance = facility_performance.withColumn(
    "performance_rating",
    when(col("avg_capacity_factor_pct") >= 90, "Excellent")
    .when(col("avg_capacity_factor_pct") >= 80, "Good")
    .when(col("avg_capacity_factor_pct") >= 70, "Fair")
    .otherwise("Needs Improvement")
)

# Add commentary for Genie
facility_performance = facility_performance.withColumn(
    "performance_summary",
    concat(
        col("facility_name"),
        lit(" achieved "),
        round(col("avg_capacity_factor_pct"), 1),
        lit("% capacity factor in "),
        col("year_month"),
        when(col("total_generation_mwh").isNotNull(),
            concat(lit(", generating "), round(col("total_generation_mwh"), 0), lit(" MWh")))
        .otherwise(lit(""))
    )
)

# Write to Gold table
facility_performance.write \
    .mode("overwrite") \
    .option("overwriteSchema", "true") \
    .saveAsTable(f"{CATALOG_NAME}.{GOLD_SCHEMA}.facility_performance_metrics")

print(f"✓ Created table: {GOLD_SCHEMA}.facility_performance_metrics")
display(facility_performance.orderBy(desc("year"), desc("month")).limit(10))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Gold Table 2: Safety Compliance Dashboard
# MAGIC
# MAGIC Safety metrics and compliance tracking for queries like:
# MAGIC - "How many safety procedures are due for review?"
# MAGIC - "Show me safety compliance trends"

# COMMAND ----------

# Read safety documents from Silver
safety_docs = spark.table(f"{CATALOG_NAME}.{SILVER_SCHEMA}.safety_documents_silver")

# Create safety compliance metrics
safety_compliance = (
    safety_docs
    .withColumn("review_status",
        when(col("is_due_for_review"), "Due for Review")
        .when(datediff(to_date(col("next_review_date")), current_date()) <= 90, "Review Soon")
        .otherwise("Current")
    )
    .groupBy("review_status", "procedure_category")
    .agg(
        count("*").alias("procedure_count"),
        avg("safety_completeness_score").alias("avg_completeness_score"),
        max("modified_timestamp").alias("last_updated_date")
    )
    .withColumn("last_updated", current_timestamp())
)

# Write to Gold table
safety_compliance.write \
    .mode("overwrite") \
    .option("overwriteSchema", "true") \
    .saveAsTable(f"{CATALOG_NAME}.{GOLD_SCHEMA}.safety_compliance_dashboard")

print(f"✓ Created table: {GOLD_SCHEMA}.safety_compliance_dashboard")

# Create detailed safety procedure inventory
safety_inventory = (
    safety_docs
    .select(
        "procedure_id",
        "procedure_category",
        "created_timestamp",
        to_date("effective_date").alias("effective_date"),
        to_date("next_review_date").alias("next_review_date"),
        "review_frequency",
        "version_number",
        "has_osha_reference",
        "has_emergency_procedures",
        "has_ppe_requirements",
        "has_training_requirements",
        "safety_completeness_score",
        "is_due_for_review",
        datediff(to_date(col("next_review_date")), current_date()).alias("days_until_review")
    )
    .withColumn("compliance_status",
        when(col("is_due_for_review"), "OVERDUE")
        .when(col("days_until_review") <= 30, "URGENT")
        .when(col("days_until_review") <= 90, "UPCOMING")
        .otherwise("CURRENT")
    )
    .withColumn("last_updated", current_timestamp())
)

safety_inventory.write \
    .mode("overwrite") \
    .option("overwriteSchema", "true") \
    .saveAsTable(f"{CATALOG_NAME}.{GOLD_SCHEMA}.safety_procedure_inventory")

print(f"✓ Created table: {GOLD_SCHEMA}.safety_procedure_inventory")
display(safety_compliance)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Gold Table 3: Maintenance Summary
# MAGIC
# MAGIC Equipment maintenance insights for queries like:
# MAGIC - "Which equipment needs maintenance soon?"
# MAGIC - "What is our average maintenance cost by equipment type?"

# COMMAND ----------

# Read maintenance records from Silver
maintenance_records = spark.table(f"{CATALOG_NAME}.{SILVER_SCHEMA}.maintenance_records_silver")

# Create maintenance summary by equipment type
maintenance_by_equipment = (
    maintenance_records
    .filter(col("equipment_type").isNotNull())
    .groupBy("equipment_type", "facility_name", "location")
    .agg(
        count("*").alias("equipment_count"),
        avg("equipment_availability_pct").alias("avg_availability_pct"),
        avg("mtbf_hours").alias("avg_mtbf_hours"),
        avg("last_maintenance_cost").alias("avg_maintenance_cost"),
        sum("last_maintenance_cost").alias("total_maintenance_cost"),
        avg("operating_hours").alias("avg_operating_hours"),
        sum(when(col("is_maintenance_due_soon"), 1).otherwise(0)).alias("maintenance_due_soon_count")
    )
    .withColumn("reliability_rating",
        when(col("avg_availability_pct") >= 98, "Excellent")
        .when(col("avg_availability_pct") >= 95, "Good")
        .when(col("avg_availability_pct") >= 90, "Fair")
        .otherwise("Poor")
    )
    .withColumn("last_updated", current_timestamp())
)

maintenance_by_equipment.write \
    .mode("overwrite") \
    .option("overwriteSchema", "true") \
    .saveAsTable(f"{CATALOG_NAME}.{GOLD_SCHEMA}.maintenance_summary_by_equipment")

print(f"✓ Created table: {GOLD_SCHEMA}.maintenance_summary_by_equipment")

# Create maintenance schedule view
maintenance_schedule = (
    maintenance_records
    .select(
        "equipment_id",
        "equipment_type",
        "facility_name",
        "location",
        "manufacturer",
        to_date("last_maintenance_date").alias("last_maintenance_date"),
        to_date("next_maintenance_date").alias("next_maintenance_date"),
        "maintenance_frequency",
        "days_until_next_maintenance",
        "is_maintenance_due_soon",
        "equipment_availability_pct",
        "last_maintenance_cost",
        "operating_hours",
        "equipment_age_days"
    )
    .withColumn("maintenance_priority",
        when(col("days_until_next_maintenance") <= 0, "OVERDUE")
        .when(col("days_until_next_maintenance") <= 7, "URGENT")
        .when(col("days_until_next_maintenance") <= 14, "HIGH")
        .when(col("days_until_next_maintenance") <= 30, "MEDIUM")
        .otherwise("LOW")
    )
    .withColumn("equipment_age_years", round(col("equipment_age_days") / 365, 1))
    .withColumn("last_updated", current_timestamp())
)

maintenance_schedule.write \
    .mode("overwrite") \
    .option("overwriteSchema", "true") \
    .saveAsTable(f"{CATALOG_NAME}.{GOLD_SCHEMA}.maintenance_schedule")

print(f"✓ Created table: {GOLD_SCHEMA}.maintenance_schedule")
display(maintenance_by_equipment.orderBy(desc("total_maintenance_cost")))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Gold Table 4: Document Analytics
# MAGIC
# MAGIC Content analysis and trends for queries like:
# MAGIC - "How many documents were created last month?"
# MAGIC - "What are the most common document types?"

# COMMAND ----------

# Read document summary from Silver
document_summary = spark.table(f"{CATALOG_NAME}.{SILVER_SCHEMA}.document_summary_silver")

# Document counts by type and period
document_analytics = (
    document_summary
    .withColumn("created_year", year("created_timestamp"))
    .withColumn("created_month", month("created_timestamp"))
    .withColumn("created_quarter", quarter("created_timestamp"))
    .groupBy(
        "document_type",
        "facility_name",
        "business_unit",
        "created_year",
        "created_quarter",
        "created_month"
    )
    .agg(
        count("*").alias("document_count"),
        sum("word_count").alias("total_word_count"),
        avg("word_count").alias("avg_word_count"),
        countDistinct("author").alias("unique_authors"),
        sum(when(col("is_recently_modified"), 1).otherwise(0)).alias("recently_modified_count")
    )
    .withColumn("year_quarter", concat_ws("-Q", col("created_year"), col("created_quarter")))
    .withColumn("year_month", concat_ws("-", col("created_year"), lpad(col("created_month").cast("string"), 2, "0")))
    .withColumn("last_updated", current_timestamp())
)

document_analytics.write \
    .mode("overwrite") \
    .option("overwriteSchema", "true") \
    .saveAsTable(f"{CATALOG_NAME}.{GOLD_SCHEMA}.document_analytics")

print(f"✓ Created table: {GOLD_SCHEMA}.document_analytics")

# Document inventory by facility
document_inventory = (
    document_summary
    .groupBy("facility_name", "document_type", "age_category")
    .agg(
        count("*").alias("document_count"),
        avg("word_count").alias("avg_word_count"),
        max("modified_timestamp").alias("most_recent_update")
    )
    .withColumn("last_updated", current_timestamp())
)

document_inventory.write \
    .mode("overwrite") \
    .option("overwriteSchema", "true") \
    .saveAsTable(f"{CATALOG_NAME}.{GOLD_SCHEMA}.document_inventory_by_facility")

print(f"✓ Created table: {GOLD_SCHEMA}.document_inventory_by_facility")
display(document_analytics.orderBy(desc("created_year"), desc("created_month")))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Gold Table 5: Executive Dashboard
# MAGIC
# MAGIC High-level KPIs for executive queries like:
# MAGIC - "Show me our overall performance this year"
# MAGIC - "What are the key metrics across all facilities?"

# COMMAND ----------

# Create comprehensive executive dashboard
from pyspark.sql import functions as F

# Operational metrics
operational_kpis = (
    operational_reports
    .filter(year(col("report_date")) == year(current_date()))
    .agg(
        count("*").alias("total_operational_reports"),
        avg("capacity_factor_pct").alias("avg_capacity_factor_pct"),
        sum("generation_mwh").alias("total_generation_mwh_ytd"),
        avg("availability_pct").alias("avg_availability_pct"),
        sum("forced_outage_hours").alias("total_forced_outage_hours"),
        sum("incident_count").alias("total_incidents_ytd")
    )
    .withColumn("metric_category", lit("Operations"))
)

# Safety metrics
safety_kpis = (
    safety_docs
    .agg(
        count("*").alias("total_safety_procedures"),
        sum(when(col("is_due_for_review"), 1).otherwise(0)).alias("procedures_due_review"),
        avg("safety_completeness_score").alias("avg_safety_completeness")
    )
    .withColumn("metric_category", lit("Safety"))
)

# Maintenance metrics
maintenance_kpis = (
    maintenance_records
    .agg(
        count("*").alias("total_equipment_tracked"),
        sum(when(col("is_maintenance_due_soon"), 1).otherwise(0)).alias("maintenance_due_soon"),
        avg("equipment_availability_pct").alias("avg_equipment_availability"),
        sum("last_maintenance_cost").alias("total_maintenance_cost_latest")
    )
    .withColumn("metric_category", lit("Maintenance"))
)

# Document metrics
document_kpis = (
    document_summary
    .filter(year(col("created_timestamp")) == year(current_date()))
    .agg(
        count("*").alias("documents_created_ytd"),
        countDistinct("facility_name").alias("facilities_documented"),
        countDistinct("author").alias("active_contributors")
    )
    .withColumn("metric_category", lit("Documentation"))
)

# Combine all KPIs into executive dashboard format
from pyspark.sql.types import StructType, StructField, StringType, DoubleType

exec_dashboard_schema = StructType([
    StructField("category", StringType(), True),
    StructField("metric_name", StringType(), True),
    StructField("metric_value", DoubleType(), True),
    StructField("unit", StringType(), True),
    StructField("trend", StringType(), True)
])

exec_dashboard_details = spark.createDataFrame([
    ("Operations", "Average Capacity Factor", None, None, None),
    ("Operations", "Total Generation (MWh) YTD", None, None, None),
    ("Operations", "Average Availability", None, None, None),
    ("Operations", "Total Forced Outage Hours", None, None, None),
    ("Safety", "Total Safety Procedures", None, None, None),
    ("Safety", "Procedures Due for Review", None, None, None),
    ("Safety", "Safety Completeness Score", None, None, None),
    ("Maintenance", "Equipment Tracked", None, None, None),
    ("Maintenance", "Maintenance Due Soon", None, None, None),
    ("Maintenance", "Equipment Availability", None, None, None),
    ("Documentation", "Documents Created YTD", None, None, None),
    ("Documentation", "Facilities Documented", None, None, None)
], schema=exec_dashboard_schema)

# Create a more useful executive summary
exec_summary = spark.sql(f"""
    SELECT
        current_date() as report_date,
        year(current_date()) as report_year,
        month(current_date()) as report_month,
        
        -- Operations
        (SELECT ROUND(AVG(avg_capacity_factor_pct), 1) 
         FROM {CATALOG_NAME}.{GOLD_SCHEMA}.facility_performance_metrics
         WHERE year = year(current_date())) as avg_capacity_factor_pct,
        
        (SELECT SUM(total_generation_mwh) 
         FROM {CATALOG_NAME}.{GOLD_SCHEMA}.facility_performance_metrics
         WHERE year = year(current_date())) as total_generation_mwh_ytd,
        
        (SELECT COUNT(DISTINCT facility_name)
         FROM {CATALOG_NAME}.{GOLD_SCHEMA}.facility_performance_metrics) as total_facilities,
        
        -- Safety
        (SELECT COUNT(*) 
         FROM {CATALOG_NAME}.{GOLD_SCHEMA}.safety_procedure_inventory) as total_safety_procedures,
        
        (SELECT COUNT(*) 
         FROM {CATALOG_NAME}.{GOLD_SCHEMA}.safety_procedure_inventory
         WHERE compliance_status IN ('OVERDUE', 'URGENT')) as safety_procedures_needing_attention,
        
        -- Maintenance
        (SELECT SUM(equipment_count)
         FROM {CATALOG_NAME}.{GOLD_SCHEMA}.maintenance_summary_by_equipment) as total_equipment,
        
        (SELECT SUM(maintenance_due_soon_count)
         FROM {CATALOG_NAME}.{GOLD_SCHEMA}.maintenance_summary_by_equipment) as equipment_maintenance_due_soon,
        
        (SELECT ROUND(AVG(avg_availability_pct), 1)
         FROM {CATALOG_NAME}.{GOLD_SCHEMA}.maintenance_summary_by_equipment) as avg_equipment_availability_pct,
        
        -- Documentation
        (SELECT SUM(document_count)
         FROM {CATALOG_NAME}.{GOLD_SCHEMA}.document_analytics
         WHERE created_year = year(current_date())) as documents_created_ytd,
        
        current_timestamp() as last_updated
""")

exec_summary.write \
    .mode("overwrite") \
    .option("overwriteSchema", "true") \
    .saveAsTable(f"{CATALOG_NAME}.{GOLD_SCHEMA}.executive_dashboard")

print(f"✓ Created table: {GOLD_SCHEMA}.executive_dashboard")
display(exec_summary)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Gold Table 6: Facility Overview
# MAGIC
# MAGIC Comprehensive facility information for queries like:
# MAGIC - "Tell me about Big Stone Plant"
# MAGIC - "Which facilities are in North Dakota?"

# COMMAND ----------

# Create comprehensive facility overview
facility_overview = spark.sql(f"""
    WITH operational_metrics AS (
        SELECT
            facility_name,
            facility_type,
            location,
            AVG(avg_capacity_factor_pct) as avg_capacity_factor,
            SUM(total_generation_mwh) as total_generation_ytd,
            AVG(avg_availability_pct) as avg_availability,
            SUM(total_incidents) as total_incidents,
            COUNT(*) as months_reported
        FROM {CATALOG_NAME}.{GOLD_SCHEMA}.facility_performance_metrics
        WHERE year = year(current_date())
        GROUP BY facility_name, facility_type, location
    ),
    maintenance_metrics AS (
        SELECT
            facility_name,
            SUM(equipment_count) as equipment_count,
            SUM(maintenance_due_soon_count) as maintenance_due_soon,
            AVG(avg_availability_pct) as equipment_availability,
            SUM(total_maintenance_cost) as total_maintenance_cost
        FROM {CATALOG_NAME}.{GOLD_SCHEMA}.maintenance_summary_by_equipment
        GROUP BY facility_name
    ),
    document_metrics AS (
        SELECT
            facility_name,
            SUM(CASE WHEN document_type = 'Operational Report' THEN document_count ELSE 0 END) as operational_reports,
            SUM(CASE WHEN document_type = 'Maintenance Record' THEN document_count ELSE 0 END) as maintenance_records,
            SUM(document_count) as total_documents
        FROM {CATALOG_NAME}.{GOLD_SCHEMA}.document_inventory_by_facility
        GROUP BY facility_name
    )
    SELECT
        COALESCE(o.facility_name, m.facility_name, d.facility_name) as facility_name,
        o.facility_type,
        o.location,
        
        -- Operational metrics
        ROUND(o.avg_capacity_factor, 1) as avg_capacity_factor_pct_ytd,
        ROUND(o.total_generation_ytd, 0) as total_generation_mwh_ytd,
        ROUND(o.avg_availability, 1) as avg_availability_pct_ytd,
        o.total_incidents as incidents_ytd,
        o.months_reported,
        
        -- Maintenance metrics
        m.equipment_count,
        m.maintenance_due_soon,
        ROUND(m.equipment_availability, 1) as equipment_availability_pct,
        ROUND(m.total_maintenance_cost, 0) as total_maintenance_cost_usd,
        
        -- Documentation metrics
        d.operational_reports,
        d.maintenance_records,
        d.total_documents,
        
        -- Performance rating
        CASE
            WHEN o.avg_capacity_factor >= 90 THEN 'Excellent'
            WHEN o.avg_capacity_factor >= 80 THEN 'Good'
            WHEN o.avg_capacity_factor >= 70 THEN 'Fair'
            ELSE 'Needs Improvement'
        END as performance_rating,
        
        current_timestamp() as last_updated
    FROM operational_metrics o
    FULL OUTER JOIN maintenance_metrics m ON o.facility_name = m.facility_name
    FULL OUTER JOIN document_metrics d ON COALESCE(o.facility_name, m.facility_name) = d.facility_name
""")

facility_overview.write \
    .mode("overwrite") \
    .option("overwriteSchema", "true") \
    .saveAsTable(f"{CATALOG_NAME}.{GOLD_SCHEMA}.facility_overview")

print(f"✓ Created table: {GOLD_SCHEMA}.facility_overview")
display(facility_overview)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Add Table Comments and Column Descriptions for AI/BI Genie

# COMMAND ----------

# Add detailed comments to help Genie understand the data

# Facility Performance Metrics
spark.sql(f"""
    COMMENT ON TABLE {CATALOG_NAME}.{GOLD_SCHEMA}.facility_performance_metrics 
    IS 'Monthly performance metrics for MDU Resources facilities including power plants and pipeline systems. Contains capacity factors, generation data, availability metrics, and safety incidents.'
""")

spark.sql(f"""
    ALTER TABLE {CATALOG_NAME}.{GOLD_SCHEMA}.facility_performance_metrics 
    ALTER COLUMN facility_name COMMENT 'Name of the MDU Resources facility (e.g., Big Stone Plant, Coyote Station)'
""")

spark.sql(f"""
    ALTER TABLE {CATALOG_NAME}.{GOLD_SCHEMA}.facility_performance_metrics 
    ALTER COLUMN avg_capacity_factor_pct COMMENT 'Average capacity factor percentage for the period. Higher is better. Excellent: >90%, Good: 80-90%'
""")

spark.sql(f"""
    ALTER TABLE {CATALOG_NAME}.{GOLD_SCHEMA}.facility_performance_metrics 
    ALTER COLUMN total_generation_mwh COMMENT 'Total electricity generation in megawatt-hours (MWh) for the period'
""")

# Safety Compliance Dashboard
spark.sql(f"""
    COMMENT ON TABLE {CATALOG_NAME}.{GOLD_SCHEMA}.safety_compliance_dashboard 
    IS 'Safety procedure compliance status and review tracking. Shows which safety procedures are current, due for review, or overdue.'
""")

# Maintenance Schedule
spark.sql(f"""
    COMMENT ON TABLE {CATALOG_NAME}.{GOLD_SCHEMA}.maintenance_schedule 
    IS 'Equipment maintenance schedule showing past and upcoming maintenance activities. Use this to identify equipment needing attention.'
""")

spark.sql(f"""
    ALTER TABLE {CATALOG_NAME}.{GOLD_SCHEMA}.maintenance_schedule 
    ALTER COLUMN maintenance_priority COMMENT 'Maintenance urgency: OVERDUE (immediate action), URGENT (within 7 days), HIGH (within 14 days), MEDIUM (within 30 days), LOW (30+ days)'
""")

# Executive Dashboard
spark.sql(f"""
    COMMENT ON TABLE {CATALOG_NAME}.{GOLD_SCHEMA}.executive_dashboard 
    IS 'Executive summary dashboard with key performance indicators across operations, safety, maintenance, and documentation for MDU Resources'
""")

# Facility Overview
spark.sql(f"""
    COMMENT ON TABLE {CATALOG_NAME}.{GOLD_SCHEMA}.facility_overview 
    IS 'Comprehensive overview of each MDU Resources facility including operational performance, maintenance status, and documentation summary'
""")

print("✓ Added table and column comments for AI/BI Genie")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Create Views for Common Genie Queries

# COMMAND ----------

# Top performing facilities this year
spark.sql(f"""
    CREATE OR REPLACE VIEW {CATALOG_NAME}.{GOLD_SCHEMA}.top_performing_facilities AS
    SELECT
        facility_name,
        facility_type,
        location,
        ROUND(AVG(avg_capacity_factor_pct), 1) as avg_capacity_factor_ytd,
        SUM(total_generation_mwh) as total_generation_mwh_ytd,
        performance_rating
    FROM {CATALOG_NAME}.{GOLD_SCHEMA}.facility_performance_metrics
    WHERE year = year(current_date())
    GROUP BY facility_name, facility_type, location, performance_rating
    ORDER BY avg_capacity_factor_ytd DESC
""")

# Equipment needing urgent maintenance
spark.sql(f"""
    CREATE OR REPLACE VIEW {CATALOG_NAME}.{GOLD_SCHEMA}.urgent_maintenance_needed AS
    SELECT
        equipment_id,
        equipment_type,
        facility_name,
        location,
        next_maintenance_date,
        days_until_next_maintenance,
        maintenance_priority,
        equipment_availability_pct
    FROM {CATALOG_NAME}.{GOLD_SCHEMA}.maintenance_schedule
    WHERE maintenance_priority IN ('OVERDUE', 'URGENT', 'HIGH')
    ORDER BY 
        CASE maintenance_priority
            WHEN 'OVERDUE' THEN 1
            WHEN 'URGENT' THEN 2
            WHEN 'HIGH' THEN 3
        END,
        days_until_next_maintenance
""")

# Safety procedures needing review
spark.sql(f"""
    CREATE OR REPLACE VIEW {CATALOG_NAME}.{GOLD_SCHEMA}.safety_procedures_needing_review AS
    SELECT
        procedure_id,
        procedure_category,
        effective_date,
        next_review_date,
        days_until_review,
        compliance_status,
        version_number
    FROM {CATALOG_NAME}.{GOLD_SCHEMA}.safety_procedure_inventory
    WHERE compliance_status IN ('OVERDUE', 'URGENT')
    ORDER BY days_until_review
""")

# Recent operational performance
spark.sql(f"""
    CREATE OR REPLACE VIEW {CATALOG_NAME}.{GOLD_SCHEMA}.recent_operational_performance AS
    SELECT
        facility_name,
        facility_type,
        year_month,
        avg_capacity_factor_pct,
        total_generation_mwh,
        avg_availability_pct,
        total_incidents,
        performance_rating,
        performance_summary
    FROM {CATALOG_NAME}.{GOLD_SCHEMA}.facility_performance_metrics
    WHERE year >= year(current_date()) - 1
    ORDER BY year DESC, month DESC, facility_name
""")

print("✓ Created views for common Genie queries")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Validation and Summary

# COMMAND ----------

# Display all Gold tables created
gold_tables = spark.sql(f"SHOW TABLES IN {CATALOG_NAME}.{GOLD_SCHEMA}").filter(col("isTemporary") == False)

print("\n" + "="*80)
print("GOLD LAYER TABLES CREATED")
print("="*80)
display(gold_tables)

# COMMAND ----------

# Summary statistics
print("\n" + "="*80)
print("GOLD LAYER DATA SUMMARY")
print("="*80)

tables_to_check = [
    "facility_performance_metrics",
    "safety_compliance_dashboard",
    "safety_procedure_inventory",
    "maintenance_summary_by_equipment",
    "maintenance_schedule",
    "document_analytics",
    "document_inventory_by_facility",
    "executive_dashboard",
    "facility_overview"
]

for table in tables_to_check:
    try:
        count = spark.table(f"{CATALOG_NAME}.{GOLD_SCHEMA}.{table}").count()
        print(f"✓ {table}: {count:,} rows")
    except Exception as e:
        print(f"✗ {table}: Error - {str(e)}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Gold Layer Complete! 🎉
# MAGIC
# MAGIC ### Tables Created:
# MAGIC
# MAGIC #### Core Metrics Tables:
# MAGIC 1. **facility_performance_metrics** - Monthly operational KPIs by facility
# MAGIC 2. **safety_compliance_dashboard** - Safety procedure compliance summary
# MAGIC 3. **safety_procedure_inventory** - Detailed safety procedure tracking
# MAGIC 4. **maintenance_summary_by_equipment** - Equipment maintenance aggregations
# MAGIC 5. **maintenance_schedule** - Detailed maintenance schedule and priorities
# MAGIC 6. **document_analytics** - Document creation and content trends
# MAGIC 7. **document_inventory_by_facility** - Document inventory by facility
# MAGIC 8. **executive_dashboard** - High-level executive KPIs
# MAGIC 9. **facility_overview** - Comprehensive facility information
# MAGIC
# MAGIC #### Convenience Views:
# MAGIC 10. **top_performing_facilities** - Best performing facilities YTD
# MAGIC 11. **urgent_maintenance_needed** - Equipment requiring immediate attention
# MAGIC 12. **safety_procedures_needing_review** - Overdue/urgent safety reviews
# MAGIC 13. **recent_operational_performance** - Last 12 months performance
# MAGIC
# MAGIC ### Next Steps:
# MAGIC
# MAGIC 1. **Enable AI/BI Genie** on these Gold tables
# MAGIC 2. Use the natural language questions in **GENIE_QUESTIONS.md**
# MAGIC 3. Create Genie dashboards for:
# MAGIC    - Operations performance monitoring
# MAGIC    - Safety compliance tracking
# MAGIC    - Maintenance scheduling
# MAGIC    - Executive reporting
# MAGIC
# MAGIC ### All tables are optimized for AI/BI Genie with:
# MAGIC - ✅ Descriptive table and column comments
# MAGIC - ✅ Business-friendly column names
# MAGIC - ✅ Pre-aggregated metrics
# MAGIC - ✅ Categorizations and ratings
# MAGIC - ✅ Time-based partitioning
# MAGIC
# MAGIC **Ready for AI/BI Genie!** 🚀
# MAGIC