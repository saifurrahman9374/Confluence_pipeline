# Databricks notebook source
# MAGIC %md
# MAGIC # MDU Resources - Confluence Data Ingestion with Delta Live Tables
# MAGIC
# MAGIC ## Overview
# MAGIC This Delta Live Tables (DLT) pipeline ingests Confluence data and transforms it through the Medallion architecture:
# MAGIC - **Bronze Layer**: Raw JSON ingestion using Auto Loader
# MAGIC - **Silver Layer**: Normalized, cleaned, and enriched data
# MAGIC
# MAGIC ## Pipeline Features:
# MAGIC - Auto Loader for incremental processing
# MAGIC - Schema evolution and inference
# MAGIC - Data quality expectations
# MAGIC - Automatic table creation and management
# MAGIC
# MAGIC ## Prerequisites:
# MAGIC - Run 01_workspace_setup.py first
# MAGIC - DLT pipeline configured in Databricks UI
# MAGIC - Unity Catalog enabled

# COMMAND ----------

# MAGIC %md
# MAGIC ## Configuration

# COMMAND ----------

import dlt
from pyspark.sql.functions import *
from pyspark.sql.types import *

# Configuration - these can be overridden by DLT pipeline settings
CATALOG_NAME = spark.conf.get("catalog_name", "mdu_resources")
RAW_DATA_PATH = spark.conf.get("raw_data_path", "/Volumes/mdu_resources/confluence_bronze/mdu_confluence/raw_confluence")
#RAW_DATA_PATH = spark.conf.get("raw_data_path", "/tmp/*/mdu_confluence/raw_confluence")

print(f"Catalog: {CATALOG_NAME}")
print(f"Raw Data Path: {RAW_DATA_PATH}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Bronze Layer: Raw Data Ingestion
# MAGIC
# MAGIC The Bronze layer ingests raw JSON files from cloud storage using Auto Loader.
# MAGIC This provides:
# MAGIC - Incremental processing
# MAGIC - Schema inference and evolution
# MAGIC - Exactly-once processing guarantees

# COMMAND ----------

@dlt.table(
    name="confluence_bronze",
    comment="Raw Confluence pages ingested from JSON files",
    table_properties={
        "quality": "bronze",
        "pipelines.autoOptimize.managed": "true"
    }
)
def confluence_bronze():
    """
    Bronze table: Raw Confluence data ingestion using Auto Loader
    """
    return (
        spark.readStream
        .format("cloudFiles")
        .option("cloudFiles.format", "json")
        .option("cloudFiles.inferColumnTypes", "true")
        .option("cloudFiles.schemaEvolutionMode", "addNewColumns")
        .option("cloudFiles.schemaLocation", f"{RAW_DATA_PATH}/_schema")
        .option("mergeSchema", "true")
        .load(RAW_DATA_PATH)
        .withColumn("bronze_ingestion_timestamp", current_timestamp())
        .withColumn("bronze_file_path", col("_metadata.file_path"))
    )

# COMMAND ----------

# MAGIC %md
# MAGIC ## Silver Layer: Normalized and Enriched Data
# MAGIC
# MAGIC The Silver layer transforms Bronze data into a clean, normalized format suitable for analysis.

# COMMAND ----------

# MAGIC %md
# MAGIC ### Silver Table 1: Confluence Pages (Main Content)

# COMMAND ----------

@dlt.table(
    name="confluence_pages_silver",
    comment="Normalized Confluence pages with extracted content and metadata",
    table_properties={
        "quality": "silver",
        "pipelines.autoOptimize.managed": "true"
    }
)
@dlt.expect_or_drop("valid_page_id", "page_id IS NOT NULL")
@dlt.expect_or_drop("valid_title", "title IS NOT NULL AND length(title) > 0")
@dlt.expect("recent_document", "created_date >= '2020-01-01'")
def confluence_pages_silver():
    """
    Silver table: Normalized Confluence pages with quality checks
    """
    return (
        dlt.read_stream("confluence_bronze")
        .select(
            col("page_id"),
            col("space_key"),
            col("title"),
            col("type"),
            col("status"),
            to_timestamp(col("created_date")).alias("created_timestamp"),
            to_timestamp(col("modified_date")).alias("modified_timestamp"),
            col("author"),
            # Extract body content
            col("body.storage.value").alias("body_content"),
            col("body.storage.representation").alias("content_representation"),
            # Metadata fields
            col("metadata.facility").alias("facility_name"),
            col("metadata.facility_type").alias("facility_type"),
            col("metadata.location").alias("location"),
            col("metadata.business_unit").alias("business_unit"),
            col("metadata.document_type").alias("document_type"),
            col("metadata.confidentiality").alias("confidentiality_level"),
            col("metadata.equipment_type").alias("equipment_type"),
            col("metadata.equipment_id").alias("equipment_id"),
            # Array fields
            col("labels"),
            col("version").cast("integer").alias("version_number"),
            # Source tracking
            col("source_system"),
            col("bronze_ingestion_timestamp"),
            current_timestamp().alias("silver_processing_timestamp")
        )
        # Add derived fields
        .withColumn("content_length", length(col("body_content")))
        .withColumn("word_count", 
            size(split(regexp_replace(col("body_content"), "[^a-zA-Z0-9\\s]", " "), "\\s+")))
        .withColumn("created_year", year(col("created_timestamp")))
        .withColumn("created_month", month(col("created_timestamp")))
        .withColumn("created_date", to_date(col("created_timestamp")))
        .withColumn("age_days", 
            datediff(current_date(), to_date(col("created_timestamp"))))
        .withColumn("is_recently_modified",
            datediff(col("modified_timestamp"), col("created_timestamp")) <= 7)
    )

# COMMAND ----------

# MAGIC %md
# MAGIC ### Silver Table 2: Operational Reports

# COMMAND ----------

@dlt.table(
    name="operational_reports_silver",
    comment="Extracted operational report metrics and KPIs",
    table_properties={
        "quality": "silver",
        "pipelines.autoOptimize.managed": "true"
    }
)
def operational_reports_silver():
    """
    Silver table: Operational reports with extracted metrics
    """
    base_df = dlt.read_stream("confluence_pages_silver")
    
    return (
        base_df
        .filter(col("document_type") == "Operational Report")
        .select(
            col("page_id"),
            col("title"),
            col("facility_name"),
            col("facility_type"),
            col("location"),
            col("created_timestamp").alias("report_date"),
            col("author"),
            col("body_content"),
            col("version_number"),
            # Extract metrics using regex patterns
            regexp_extract(col("body_content"), r"Capacity Factor:\*\*\s+([\d.]+)%", 1)
                .cast("double").alias("capacity_factor_pct"),
            regexp_extract(col("body_content"), r"Generation:\*\*\s+([\d,]+)\s+MWh", 1)
                .cast("string").alias("generation_mwh_raw"),
            regexp_extract(col("body_content"), r"Availability:\*\*\s+([\d.]+)%", 1)
                .cast("double").alias("availability_pct"),
            regexp_extract(col("body_content"), r"Forced Outage Hours:\*\*\s+([\d.]+)", 1)
                .cast("double").alias("forced_outage_hours"),
            regexp_extract(col("body_content"), r"Daily Throughput:\*\*\s+([\d.]+)\s+MMcf/day", 1)
                .cast("double").alias("throughput_mmcf_per_day"),
            regexp_extract(col("body_content"), r"System Pressure:\*\*\s+([\d,]+)\s+psig", 1)
                .cast("string").alias("system_pressure_psig_raw"),
            # Safety metrics
            regexp_extract(col("body_content"), r"Incidents:\*\*\s+(\d+)", 1)
                .cast("integer").alias("incident_count"),
            regexp_extract(col("body_content"), r"Days since last incident:\s+(\d+)", 1)
                .cast("integer").alias("days_since_incident"),
            col("silver_processing_timestamp")
        )
        # Clean numeric fields (remove commas)
        .withColumn("generation_mwh", 
            regexp_replace(col("generation_mwh_raw"), ",", "").cast("double"))
        .withColumn("system_pressure_psig",
            regexp_replace(col("system_pressure_psig_raw"), ",", "").cast("integer"))
        .drop("generation_mwh_raw", "system_pressure_psig_raw")
        # Add quality indicators
        .withColumn("has_generation_data", col("generation_mwh").isNotNull())
        .withColumn("has_availability_data", col("availability_pct").isNotNull())
        .withColumn("report_completeness_score",
            (
                when(col("capacity_factor_pct").isNotNull(), 1).otherwise(0) +
                when(col("generation_mwh").isNotNull(), 1).otherwise(0) +
                when(col("availability_pct").isNotNull(), 1).otherwise(0) +
                when(col("forced_outage_hours").isNotNull(), 1).otherwise(0)
            ) * 25
        )
    )

# COMMAND ----------

# MAGIC %md
# MAGIC ### Silver Table 3: Safety Documents

# COMMAND ----------

@dlt.table(
    name="safety_documents_silver",
    comment="Safety procedures and compliance documentation",
    table_properties={
        "quality": "silver",
        "pipelines.autoOptimize.managed": "true"
    }
)
def safety_documents_silver():
    """
    Silver table: Safety procedures with extracted metadata
    """
    return (
        dlt.read_stream("confluence_pages_silver")
        .filter(col("document_type") == "Safety Procedure")
        .select(
            col("page_id"),
            col("title"),
            col("created_timestamp"),
            col("modified_timestamp"),
            col("author"),
            col("body_content"),
            col("version_number"),
            col("labels"),
            # Extract safety-specific metadata
            regexp_extract(col("body_content"), r"Document ID:\*\*\s+(SOP-\d+)", 1)
                .alias("procedure_id"),
            regexp_extract(col("body_content"), r"Effective Date:\*\*\s+([\d-]+)", 1)
                .alias("effective_date"),
            regexp_extract(col("body_content"), r"Review Frequency:\*\*\s+(\w+)", 1)
                .alias("review_frequency"),
            regexp_extract(col("body_content"), r"Next Review:\*\*\s+([\d-]+)", 1)
                .alias("next_review_date"),
            # Check for key safety components
            col("body_content").contains("OSHA").alias("has_osha_reference"),
            col("body_content").contains("Emergency").alias("has_emergency_procedures"),
            col("body_content").contains("PPE").alias("has_ppe_requirements"),
            col("body_content").contains("Training").alias("has_training_requirements"),
            col("silver_processing_timestamp")
        )
        # Add derived fields
        .withColumn("procedure_category", 
            regexp_extract(col("title"), r"Safety Procedure - (.+)", 1))
        .withColumn("is_due_for_review",
            datediff(to_date(col("next_review_date")), current_date()) <= 30)
        .withColumn("safety_completeness_score",
            (
                when(col("has_osha_reference"), 25).otherwise(0) +
                when(col("has_emergency_procedures"), 25).otherwise(0) +
                when(col("has_ppe_requirements"), 25).otherwise(0) +
                when(col("has_training_requirements"), 25).otherwise(0)
            )
        )
    )

# COMMAND ----------

# MAGIC %md
# MAGIC ### Silver Table 4: Maintenance Records

# COMMAND ----------

@dlt.table(
    name="maintenance_records_silver",
    comment="Equipment maintenance records and schedules",
    table_properties={
        "quality": "silver",
        "pipelines.autoOptimize.managed": "true"
    }
)
def maintenance_records_silver():
    """
    Silver table: Equipment maintenance records with extracted details
    """
    return (
        dlt.read_stream("confluence_pages_silver")
        .filter(col("document_type") == "Maintenance Record")
        .select(
            col("page_id"),
            col("title"),
            col("facility_name"),
            col("location"),
            col("equipment_type"),
            col("equipment_id"),
            col("created_timestamp"),
            col("modified_timestamp"),
            col("author"),
            col("body_content"),
            col("version_number"),
            # Extract maintenance-specific data
            regexp_extract(col("body_content"), r"Last Preventive Maintenance:\*\*\s+([\d-]+)", 1)
                .alias("last_maintenance_date"),
            regexp_extract(col("body_content"), r"Next Scheduled Maintenance:\*\*\s+([\d-]+)", 1)
                .alias("next_maintenance_date"),
            regexp_extract(col("body_content"), r"Maintenance Frequency:\*\*\s+(\w+)", 1)
                .alias("maintenance_frequency"),
            regexp_extract(col("body_content"), r"Operating Hours:\*\*\s+([\d,]+)", 1)
                .cast("string").alias("operating_hours_raw"),
            regexp_extract(col("body_content"), r"Availability:\*\*\s+([\d.]+)%", 1)
                .cast("double").alias("equipment_availability_pct"),
            regexp_extract(col("body_content"), r"Mean Time Between Failures \(MTBF\):\*\*\s+([\d,]+)", 1)
                .cast("string").alias("mtbf_hours_raw"),
            regexp_extract(col("body_content"), r"Total Cost:\*\*\s+\$([^\s]+)", 1)
                .cast("string").alias("last_maintenance_cost_raw"),
            regexp_extract(col("body_content"), r"Manufacturer:\*\*\s+([^\n]+)", 1)
                .alias("manufacturer"),
            regexp_extract(col("body_content"), r"Installation Date:\*\*\s+([\d-]+)", 1)
                .alias("installation_date"),
            col("silver_processing_timestamp")
        )
        # Clean numeric fields
        .withColumn("operating_hours",
            regexp_replace(col("operating_hours_raw"), ",", "").cast("integer"))
        .withColumn("mtbf_hours",
            regexp_replace(col("mtbf_hours_raw"), ",", "").cast("integer"))
        .withColumn("last_maintenance_cost",
            regexp_replace(col("last_maintenance_cost_raw"), ",", "").cast("double"))
        .drop("operating_hours_raw", "mtbf_hours_raw", "last_maintenance_cost_raw")
        # Add derived fields
        .withColumn("days_until_next_maintenance",
            datediff(to_date(col("next_maintenance_date")), current_date()))
        .withColumn("is_maintenance_due_soon",
            datediff(to_date(col("next_maintenance_date")), current_date()) <= 14)
        .withColumn("equipment_age_days",
            datediff(current_date(), to_date(col("installation_date"))))
    )

# COMMAND ----------

# MAGIC %md
# MAGIC ### Silver Table 5: Meeting Notes

# COMMAND ----------

@dlt.table(
    name="meeting_notes_silver",
    comment="Meeting notes and project updates",
    table_properties={
        "quality": "silver",
        "pipelines.autoOptimize.managed": "true"
    }
)
def meeting_notes_silver():
    """
    Silver table: Meeting notes with extracted metadata
    """
    return (
        dlt.read_stream("confluence_pages_silver")
        .filter(col("document_type") == "Meeting Notes")
        .select(
            col("page_id"),
            col("title"),
            col("created_timestamp").alias("meeting_date"),
            col("author"),
            col("body_content"),
            col("version_number"),
            # Extract meeting details
            regexp_extract(col("body_content"), r"Location:\*\*\s+([^\n]+)", 1)
                .alias("meeting_location"),
            regexp_extract(col("body_content"), r"Duration:\*\*\s+(\d+)\s+minutes", 1)
                .cast("integer").alias("duration_minutes"),
            # Count action items and decisions
            size(split(col("body_content"), r"(?i)action item")).alias("action_item_count"),
            size(split(col("body_content"), r"(?i)decision")).alias("decision_count"),
            # Check for key meeting components
            col("body_content").contains("Attendees").alias("has_attendees"),
            col("body_content").contains("Action Items").alias("has_action_items"),
            col("body_content").contains("Next Meeting").alias("has_next_meeting"),
            col("silver_processing_timestamp")
        )
        # Extract meeting type from title
        .withColumn("meeting_type",
            regexp_extract(col("title"), r"(.+?)\s+-\s+[\d-]+", 1))
        .withColumn("meeting_completeness_score",
            (
                when(col("has_attendees"), 33).otherwise(0) +
                when(col("has_action_items"), 33).otherwise(0) +
                when(col("has_next_meeting"), 34).otherwise(0)
            )
        )
    )

# COMMAND ----------

# MAGIC %md
# MAGIC ### Silver Table 6: Document Summary (All Types)

# COMMAND ----------

@dlt.table(
    name="document_summary_silver",
    comment="Aggregated view of all Confluence documents with key metrics",
    table_properties={
        "quality": "silver",
        "pipelines.autoOptimize.managed": "true"
    }
)
def document_summary_silver():
    """
    Silver table: Summary view of all documents for easy querying
    """
    return (
        dlt.read_stream("confluence_pages_silver")
        .select(
            col("page_id"),
            col("space_key"),
            col("title"),
            col("document_type"),
            col("facility_name"),
            col("facility_type"),
            col("location"),
            col("business_unit"),
            col("author"),
            col("created_timestamp"),
            col("modified_timestamp"),
            col("version_number"),
            col("content_length"),
            col("word_count"),
            col("age_days"),
            col("is_recently_modified"),
            col("confidentiality_level"),
            col("labels"),
            # Categorize by age
            when(col("age_days") <= 30, "Recent (0-30 days)")
            .when(col("age_days") <= 90, "Moderate (31-90 days)")
            .when(col("age_days") <= 365, "Older (91-365 days)")
            .otherwise("Archive (1+ years)")
            .alias("age_category"),
            # Categorize by size
            when(col("word_count") < 500, "Short")
            .when(col("word_count") < 2000, "Medium")
            .otherwise("Long")
            .alias("content_size_category"),
            col("silver_processing_timestamp")
        )
    )

# COMMAND ----------

# MAGIC %md
# MAGIC ## Data Quality Monitoring

# COMMAND ----------

@dlt.table(
    name="data_quality_metrics",
    comment="Data quality metrics for monitoring pipeline health"
)
def data_quality_metrics():
    """
    Track data quality metrics across the pipeline
    """
    return (
        spark.sql("""
            SELECT
                current_timestamp() as metric_timestamp,
                'bronze_to_silver' as pipeline_stage,
                (SELECT COUNT(*) FROM LIVE.confluence_bronze) as bronze_count,
                (SELECT COUNT(*) FROM LIVE.confluence_pages_silver) as silver_count,
                (SELECT COUNT(DISTINCT document_type) FROM LIVE.confluence_pages_silver) as unique_document_types,
                (SELECT COUNT(DISTINCT facility_name) FROM LIVE.confluence_pages_silver) as unique_facilities,
                (SELECT AVG(content_length) FROM LIVE.confluence_pages_silver) as avg_content_length,
                (SELECT AVG(word_count) FROM LIVE.confluence_pages_silver) as avg_word_count
        """)
    )

# COMMAND ----------

# MAGIC %md
# MAGIC ## Pipeline Summary
# MAGIC
# MAGIC ### Bronze Layer:
# MAGIC - `confluence_bronze`: Raw JSON data from cloud storage
# MAGIC
# MAGIC ### Silver Layer:
# MAGIC 1. `confluence_pages_silver`: All normalized pages
# MAGIC 2. `operational_reports_silver`: Operational reports with extracted metrics
# MAGIC 3. `safety_documents_silver`: Safety procedures and compliance docs
# MAGIC 4. `maintenance_records_silver`: Equipment maintenance records
# MAGIC 5. `meeting_notes_silver`: Meeting notes and project updates
# MAGIC 6. `document_summary_silver`: Aggregated summary view
# MAGIC 7. `data_quality_metrics`: Quality monitoring
# MAGIC
# MAGIC ### Next Steps:
# MAGIC - Run this as a DLT pipeline in Databricks
# MAGIC - Monitor data quality metrics
# MAGIC - Proceed to notebook 03_operationalize.py for Gold layer creation
# MAGIC