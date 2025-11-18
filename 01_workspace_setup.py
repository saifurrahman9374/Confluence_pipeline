# Databricks notebook source
# MAGIC %md
# MAGIC # MDU Resources - Confluence Data Pipeline: Workspace Setup
# MAGIC
# MAGIC ## Overview
# MAGIC This notebook sets up the workspace and generates synthetic Confluence data for MDU Resources Group.
# MAGIC
# MAGIC **MDU Resources Group** is a diversified energy company involved in:
# MAGIC - Electric utilities
# MAGIC - Natural gas distribution
# MAGIC - Pipeline and energy services
# MAGIC - Construction materials and contracting
# MAGIC
# MAGIC ## What This Notebook Does:
# MAGIC 1. Creates Unity Catalog structure (catalog, schemas)
# MAGIC 2. Generates realistic synthetic Confluence data including:
# MAGIC    - Operational reports
# MAGIC    - Safety procedures
# MAGIC    - Maintenance documentation
# MAGIC    - Equipment specifications
# MAGIC    - Regulatory compliance documents
# MAGIC    - Meeting notes and project updates
# MAGIC 3. Stores synthetic data in cloud storage for ingestion
# MAGIC
# MAGIC ## Prerequisites:
# MAGIC - Unity Catalog enabled workspace
# MAGIC - DBR 14.3 LTS or higher
# MAGIC - Appropriate permissions to create catalogs/schemas

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 1: Configuration & Setup

# COMMAND ----------

# Configuration
CATALOG_NAME = "mdu_resources"
BRONZE_SCHEMA = "confluence_bronze"
SILVER_SCHEMA = "confluence_silver"
GOLD_SCHEMA = "confluence_gold"

# Storage paths - Update these to your cloud storage
USERNAME = spark.sql("SELECT current_user()").collect()[0][0]
BASE_PATH = f"/Volumes/{CATALOG_NAME}/{BRONZE_SCHEMA}/mdu_confluence"
#BASE_PATH = f"/tmp/{USERNAME}/mdu_confluence"
RAW_DATA_PATH = f"{BASE_PATH}/raw_confluence"

print(f"Catalog: {CATALOG_NAME}")
print(f"Storage Path: {BASE_PATH}")
print(f"User: {USERNAME}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 2: Create Unity Catalog Structure

# COMMAND ----------

# Create catalog
spark.sql(f"CREATE CATALOG IF NOT EXISTS {CATALOG_NAME}")
spark.sql(f"USE CATALOG {CATALOG_NAME}")

print(f"✓ Created catalog: {CATALOG_NAME}")

# Create schemas
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {BRONZE_SCHEMA} COMMENT 'Raw Confluence JSON data'")
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {SILVER_SCHEMA} COMMENT 'Normalized and cleaned Confluence content'")
spark.sql(f"CREATE SCHEMA IF NOT EXISTS {GOLD_SCHEMA} COMMENT 'Business-ready metrics and aggregations'")

print(f"✓ Created schema: {BRONZE_SCHEMA}")
print(f"✓ Created schema: {SILVER_SCHEMA}")
print(f"✓ Created schema: {GOLD_SCHEMA}")

# Create Volume for data storage (Unity Catalog Volumes)
try:
    spark.sql(f"CREATE VOLUME IF NOT EXISTS {CATALOG_NAME}.{BRONZE_SCHEMA}.mdu_confluence")
    print(f"✓ Created volume: {CATALOG_NAME}.{BRONZE_SCHEMA}.mdu_confluence")
except Exception as e:
    print(f"⚠ Volume may already exist or Volumes not supported: {e}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 3: Generate Synthetic Confluence Data
# MAGIC
# MAGIC We'll create realistic Confluence pages representing different content types typical of an energy company.

# COMMAND ----------

from pyspark.sql.functions import *
from pyspark.sql.types import *
import json
from datetime import datetime, timedelta
import random
import builtins

# Set seed for reproducibility
random.seed(42)

# Preserve Python's built-in round function
py_round = builtins.round

# COMMAND ----------

# MAGIC %md
# MAGIC ### 3.1 Define Confluence Page Templates

# COMMAND ----------

# MDU Resources business units and facilities
BUSINESS_UNITS = [
    "Electric Utilities",
    "Natural Gas Distribution", 
    "Pipeline Services",
    "Energy Services",
    "Construction Materials"
]

FACILITIES = [
    {"name": "Big Stone Plant", "type": "Power Generation", "location": "South Dakota", "capacity_mw": 456},
    {"name": "Coyote Station", "type": "Power Generation", "location": "North Dakota", "capacity_mw": 427},
    {"name": "Heskett Station", "type": "Power Generation", "location": "North Dakota", "capacity_mw": 115},
    {"name": "Lewis & Clark Station", "type": "Power Generation", "location": "North Dakota", "capacity_mw": 50},
    {"name": "Montana-Dakota Pipeline", "type": "Natural Gas Pipeline", "location": "Multi-State", "length_miles": 1400},
    {"name": "Cascade Natural Gas", "type": "Gas Distribution", "location": "Washington/Oregon", "customers": 265000},
    {"name": "Intermountain Gas", "type": "Gas Distribution", "location": "Idaho", "customers": 390000},
    {"name": "WBI Energy Transmission", "type": "Pipeline", "location": "Montana/Wyoming", "length_miles": 2500}
]

EQUIPMENT_TYPES = [
    "Gas Turbine", "Steam Turbine", "Boiler", "Generator", "Transformer", 
    "Compressor Station", "Pipeline Valve", "SCADA System", "Substation", 
    "Distribution System", "Metering Station"
]

# COMMAND ----------

# MAGIC %md
# MAGIC ### 3.2 Generate Operational Reports

# COMMAND ----------

def generate_operational_reports(num_reports=50):
    """Generate synthetic operational report pages"""
    reports = []
    
    for i in range(num_reports):
        date = datetime.now() - timedelta(days=random.randint(1, 365))
        facility = random.choice(FACILITIES)
        
        # Generate realistic metrics
        if facility["type"] == "Power Generation":
            capacity_factor = py_round(random.uniform(75, 95), 2)
            generation_mwh = py_round(facility.get("capacity_mw", 100) * capacity_factor * 24 * 30 / 100, 2)
            forced_outage_hours = py_round(random.uniform(0, 48), 1)
            availability = py_round(random.uniform(92, 99.5), 2)
            
            body_content = f"""
# Monthly Operations Report - {facility['name']}
**Report Date:** {date.strftime('%Y-%m-%d')}  
**Facility:** {facility['name']} ({facility['location']})  
**Type:** {facility['type']}

## Executive Summary
{facility['name']} achieved a capacity factor of {capacity_factor}% for the reporting period, generating {generation_mwh:,} MWh of electricity. The facility maintained high reliability with {availability}% availability.

## Key Performance Indicators
- **Generation Capacity:** {facility['capacity_mw']} MW
- **Actual Generation:** {generation_mwh:,} MWh
- **Capacity Factor:** {capacity_factor}%
- **Plant Availability:** {availability}%
- **Forced Outage Hours:** {forced_outage_hours} hours
- **Equivalent Availability Factor:** {py_round(random.uniform(88, 96), 2)}%

## Operational Highlights
- All environmental compliance targets met
- Completed scheduled maintenance on Unit {random.randint(1, 3)}
- Heat rate performance: {random.randint(9500, 10500)} Btu/kWh
- Zero safety incidents recorded this period

## Maintenance Activities
- Routine turbine inspections completed
- Boiler tube inspection and cleaning
- Generator bearing lubrication
- SCADA system software updates

## Fuel Consumption
- Coal Consumption: {random.randint(45000, 65000)} tons
- Average Heat Content: {random.randint(8500, 9500)} Btu/lb
- Fuel Cost: ${random.randint(2500000, 3500000):,}

## Environmental Performance
- SO2 Emissions: {py_round(random.uniform(0.08, 0.15), 3)} lb/MMBtu (Limit: 0.20)
- NOx Emissions: {py_round(random.uniform(0.12, 0.18), 3)} lb/MMBtu (Limit: 0.25)
- CO2 Emissions: {random.randint(180000, 220000)} tons
- Water Usage: {random.randint(150, 200)} million gallons

## Upcoming Activities
- Q{random.randint(1,4)} scheduled outage planning
- Annual turbine inspection
- Emissions monitoring equipment calibration
"""
        else:
            throughput = py_round(random.uniform(50, 150), 2)
            incidents = random.randint(0, 2)
            
            body_content = f"""
# Operations Report - {facility['name']}
**Report Date:** {date.strftime('%Y-%m-%d')}  
**Facility:** {facility['name']}  
**Type:** {facility['type']}

## Summary
{facility['name']} maintained steady operations throughout the reporting period with {throughput} MMcf/day average throughput.

## Key Metrics
- **Daily Throughput:** {throughput} MMcf/day
- **System Pressure:** {random.randint(800, 1200)} psig
- **Incidents:** {incidents}
- **Availability:** {py_round(random.uniform(96, 99.8), 2)}%

## Operational Notes
- All compressor stations operating normally
- Scheduled maintenance completed on schedule
- Customer delivery obligations met 100%
- Pipeline integrity inspections on track

## Safety Performance
- Days since last incident: {random.randint(100, 500)}
- Safety observations submitted: {random.randint(20, 50)}
- Near-miss reports: {random.randint(0, 3)}
"""
        
        report = {
            "page_id": f"CONF-{10000 + i}",
            "space_key": "OPS",
            "title": f"{facility['name']} - Operations Report {date.strftime('%B %Y')}",
            "type": "page",
            "status": "current",
            "created_date": date.isoformat(),
            "modified_date": (date + timedelta(days=random.randint(0, 5))).isoformat(),
            "author": random.choice(["john.smith", "sarah.johnson", "mike.wilson", "lisa.anderson"]),
            "body": {
                "storage": {
                    "value": body_content,
                    "representation": "storage"
                }
            },
            "metadata": {
                "facility": facility["name"],
                "facility_type": facility["type"],
                "location": facility["location"],
                "business_unit": random.choice(BUSINESS_UNITS),
                "document_type": "Operational Report",
                "confidentiality": "Internal"
            },
            "labels": ["operations", "monthly-report", facility["type"].lower().replace(" ", "-")],
            "version": random.randint(1, 15)
        }
        
        reports.append(report)
    
    return reports

operational_reports = generate_operational_reports(50)
print(f"✓ Generated {len(operational_reports)} operational reports")

# COMMAND ----------

# MAGIC %md
# MAGIC ### 3.3 Generate Safety and Compliance Documents

# COMMAND ----------

def generate_safety_documents(num_docs=30):
    """Generate safety procedures and compliance documents"""
    documents = []
    
    safety_procedures = [
        "Confined Space Entry",
        "Hot Work Permits",
        "Lockout/Tagout (LOTO)",
        "Fall Protection",
        "Electrical Safety",
        "Personal Protective Equipment (PPE)",
        "Emergency Response",
        "Gas Detection and Monitoring",
        "Fire Prevention and Response",
        "Hazard Communication",
        "Pipeline Integrity Management",
        "Excavation and Trenching",
        "Vehicle and Equipment Safety",
        "Respiratory Protection",
        "Hearing Conservation"
    ]
    
    for i, procedure in enumerate(safety_procedures):
        date = datetime.now() - timedelta(days=random.randint(30, 730))
        
        body_content = f"""
# Safety Procedure: {procedure}
**Document ID:** SOP-{1000 + i}  
**Effective Date:** {date.strftime('%Y-%m-%d')}  
**Review Frequency:** Annual  
**Approved By:** Safety Director

## Purpose
This procedure establishes requirements for {procedure.lower()} activities at MDU Resources facilities to ensure employee safety and regulatory compliance.

## Scope
Applies to all MDU Resources employees, contractors, and visitors conducting {procedure.lower()} activities at company facilities.

## Regulatory References
- OSHA 29 CFR 1910
- OSHA 29 CFR 1926
- ANSI/ASME standards
- State and local regulations
- MDU Resources Corporate Safety Policy

## Responsibilities

### Employees
- Complete required training before performing work
- Follow all safety procedures and requirements
- Report unsafe conditions immediately
- Use required PPE and safety equipment

### Supervisors
- Ensure employees are trained and competent
- Conduct safety briefings before work begins
- Monitor compliance with procedures
- Investigate incidents and near-misses

### Safety Department
- Develop and maintain safety procedures
- Conduct audits and inspections
- Provide training and resources
- Track safety performance metrics

## Procedure Requirements

### Pre-Work Planning
1. Complete Job Safety Analysis (JSA)
2. Identify all hazards and required controls
3. Obtain necessary permits and approvals
4. Ensure all personnel are properly trained
5. Verify equipment and PPE availability

### Required Training
- Initial safety orientation
- Procedure-specific training
- Competency assessment
- Annual refresher training
- Documentation in safety management system

### Personal Protective Equipment
- Hard hat (ANSI Z89.1)
- Safety glasses with side shields
- Steel-toed boots
- High-visibility vest
- Procedure-specific PPE as required

### Hazard Controls
- Engineering controls (primary)
- Administrative controls
- Personal protective equipment (last resort)
- Continuous hazard monitoring

## Emergency Procedures
1. Stop work immediately if unsafe conditions arise
2. Notify supervisor and safety personnel
3. Evacuate area if necessary
4. Render first aid as appropriate
5. Call emergency services (911) if needed

## Incident Reporting
- Report all injuries, illnesses, and near-misses
- Complete incident investigation within 24 hours
- Implement corrective actions
- Update procedures as needed

## Documentation Requirements
- Training records (retain 3 years minimum)
- Permits and authorizations
- Inspection and audit reports
- Incident investigations
- Procedure review and approval

## Review and Revision
This procedure will be reviewed annually and updated as needed based on:
- Regulatory changes
- Incident investigations
- Industry best practices
- Employee feedback
- Audit findings

## Approval
**Reviewed:** {date.strftime('%Y-%m-%d')}  
**Next Review:** {(date + timedelta(days=365)).strftime('%Y-%m-%d')}  
**Document Owner:** Safety Director
"""
        
        document = {
            "page_id": f"CONF-{20000 + i}",
            "space_key": "SAFETY",
            "title": f"Safety Procedure - {procedure}",
            "type": "page",
            "status": "current",
            "created_date": date.isoformat(),
            "modified_date": (date + timedelta(days=random.randint(0, 180))).isoformat(),
            "author": "safety.director",
            "body": {
                "storage": {
                    "value": body_content,
                    "representation": "storage"
                }
            },
            "metadata": {
                "document_type": "Safety Procedure",
                "procedure_id": f"SOP-{1000 + i}",
                "confidentiality": "Internal",
                "regulatory_compliance": "OSHA, ANSI",
                "review_frequency": "Annual"
            },
            "labels": ["safety", "procedure", "compliance", "osha"],
            "version": random.randint(3, 12)
        }
        
        documents.append(document)
    
    return documents

safety_documents = generate_safety_documents(30)
print(f"✓ Generated {len(safety_documents)} safety documents")

# COMMAND ----------

# MAGIC %md
# MAGIC ### 3.4 Generate Equipment Maintenance Documentation

# COMMAND ----------

def generate_maintenance_docs(num_docs=40):
    """Generate equipment maintenance procedures and histories"""
    documents = []
    
    for i in range(num_docs):
        date = datetime.now() - timedelta(days=random.randint(1, 1095))
        facility = random.choice(FACILITIES)
        equipment = random.choice(EQUIPMENT_TYPES)
        equipment_id = f"{equipment.upper().replace(' ', '-')}-{random.randint(100, 999)}"
        
        last_maintenance = date - timedelta(days=random.randint(30, 90))
        next_maintenance = date + timedelta(days=random.randint(30, 180))
        
        body_content = f"""
# Equipment Maintenance Record: {equipment}
**Equipment ID:** {equipment_id}  
**Facility:** {facility['name']}  
**Location:** {facility['location']}  
**Last Updated:** {date.strftime('%Y-%m-%d')}

## Equipment Information
- **Type:** {equipment}
- **Manufacturer:** {random.choice(['GE', 'Siemens', 'ABB', 'Honeywell', 'Emerson', 'Schneider Electric'])}
- **Model:** {random.choice(['XR', 'GT', 'PS', 'DX'])}-{random.randint(1000, 9999)}
- **Serial Number:** SN-{random.randint(100000, 999999)}
- **Installation Date:** {(date - timedelta(days=random.randint(1825, 7300))).strftime('%Y-%m-%d')}
- **Warranty Expiration:** {(date + timedelta(days=random.randint(-365, 730))).strftime('%Y-%m-%d')}

## Maintenance Schedule
- **Last Preventive Maintenance:** {last_maintenance.strftime('%Y-%m-%d')}
- **Next Scheduled Maintenance:** {next_maintenance.strftime('%Y-%m-%d')}
- **Maintenance Frequency:** {random.choice(['Monthly', 'Quarterly', 'Semi-Annual', 'Annual'])}
- **Operating Hours:** {random.randint(10000, 80000)} hours

## Recent Maintenance Activities

### {last_maintenance.strftime('%Y-%m-%d')} - Preventive Maintenance
**Technician:** {random.choice(['Tech-001', 'Tech-002', 'Tech-003', 'Tech-004'])}  
**Duration:** {random.randint(2, 8)} hours  
**Work Performed:**
- Visual inspection completed
- Lubrication of bearings and moving parts
- Vibration analysis - within normal parameters
- Temperature readings - all normal
- Electrical connections inspected and tightened
- Control system diagnostics completed
- Replaced filters and consumables
- Updated CMMS records

**Findings:**
- Minor wear on component {random.randint(1, 10)} - monitoring
- Oil analysis shows normal condition
- No immediate concerns identified
- Equipment operating within specifications

**Parts Used:**
- Filter: Part #{random.randint(10000, 99999)} (Qty: {random.randint(1, 4)})
- Lubricant: {random.randint(5, 20)} gallons
- Gaskets: Part #{random.randint(10000, 99999)} (Qty: {random.randint(2, 6)})

**Labor Cost:** ${random.randint(500, 2000):,}  
**Parts Cost:** ${random.randint(200, 1500):,}  
**Total Cost:** ${random.randint(700, 3500):,}

## Performance Metrics
- **Availability:** {py_round(random.uniform(95, 99.5), 2)}%
- **Mean Time Between Failures (MTBF):** {random.randint(2000, 8000)} hours
- **Reliability Rating:** {random.choice(['Excellent', 'Good', 'Fair'])}

## Critical Spare Parts Inventory
- Bearings: {random.randint(2, 10)} units in stock
- Seals and gaskets: {random.randint(5, 20)} units in stock
- Control modules: {random.randint(1, 3)} units in stock
- Sensors: {random.randint(3, 12)} units in stock

## Safety Considerations
- Lockout/Tagout required before maintenance
- Confined space entry procedures may apply
- Hot work permit required for certain activities
- PPE requirements: Hard hat, safety glasses, gloves, steel-toed boots

## Contacts
- **Equipment Owner:** {facility['name']} Operations
- **Maintenance Supervisor:** {random.choice(['supervisor1', 'supervisor2', 'supervisor3'])}
- **Vendor Support:** 1-800-{random.randint(100, 999)}-{random.randint(1000, 9999)}
- **Emergency Contact:** On-call maintenance: {random.randint(100, 999)}-{random.randint(100, 999)}-{random.randint(1000, 9999)}

## Document History
- Created: {(date - timedelta(days=random.randint(365, 1825))).strftime('%Y-%m-%d')}
- Last Review: {date.strftime('%Y-%m-%d')}
- Next Review: {(date + timedelta(days=180)).strftime('%Y-%m-%d')}
"""
        
        document = {
            "page_id": f"CONF-{30000 + i}",
            "space_key": "MAINT",
            "title": f"Maintenance - {equipment} ({equipment_id}) - {facility['name']}",
            "type": "page",
            "status": "current",
            "created_date": date.isoformat(),
            "modified_date": (date + timedelta(days=random.randint(0, 30))).isoformat(),
            "author": random.choice(["maint.tech1", "maint.tech2", "maint.super"]),
            "body": {
                "storage": {
                    "value": body_content,
                    "representation": "storage"
                }
            },
            "metadata": {
                "facility": facility["name"],
                "equipment_type": equipment,
                "equipment_id": equipment_id,
                "document_type": "Maintenance Record",
                "confidentiality": "Internal",
                "last_maintenance": last_maintenance.isoformat(),
                "next_maintenance": next_maintenance.isoformat()
            },
            "labels": ["maintenance", "equipment", equipment.lower().replace(" ", "-")],
            "version": random.randint(5, 30)
        }
        
        documents.append(document)
    
    return documents

maintenance_docs = generate_maintenance_docs(40)
print(f"✓ Generated {len(maintenance_docs)} maintenance documents")

# COMMAND ----------

# MAGIC %md
# MAGIC ### 3.5 Generate Meeting Notes and Project Updates

# COMMAND ----------

def generate_meeting_notes(num_notes=30):
    """Generate meeting notes and project updates"""
    documents = []
    
    meeting_types = [
        "Weekly Operations Review",
        "Safety Committee Meeting",
        "Project Status Update",
        "Leadership Team Meeting",
        "Regulatory Compliance Review",
        "Budget Planning Session",
        "Emergency Response Drill Debrief",
        "Outage Planning Meeting"
    ]
    
    for i in range(num_notes):
        date = datetime.now() - timedelta(days=random.randint(1, 180))
        meeting_type = random.choice(meeting_types)
        
        attendees = random.sample([
            "John Smith (Operations VP)",
            "Sarah Johnson (Safety Director)",
            "Mike Wilson (Plant Manager)",
            "Lisa Anderson (Engineering Manager)",
            "Tom Davis (Maintenance Supervisor)",
            "Jennifer Brown (Compliance Officer)",
            "Robert Taylor (Project Manager)",
            "Emily White (Finance Manager)"
        ], k=random.randint(4, 7))
        
        body_content = f"""
# {meeting_type}
**Date:** {date.strftime('%Y-%m-%d %H:%M')}  
**Location:** {random.choice(['Conference Room A', 'Conference Room B', 'Virtual (Teams)', 'Operations Center'])}  
**Duration:** {random.randint(30, 120)} minutes

## Attendees
{chr(10).join(f"- {attendee}" for attendee in attendees)}

## Agenda
1. Review of action items from previous meeting
2. {random.choice(['Operations update', 'Safety performance review', 'Project status'])}
3. {random.choice(['Budget discussion', 'Regulatory updates', 'Maintenance planning'])}
4. Open discussion and next steps

## Key Discussion Points

### Operations Performance
- Generation output meeting targets across all facilities
- Big Stone Plant: {py_round(random.uniform(85, 95), 1)}% capacity factor
- Coyote Station: {py_round(random.uniform(80, 92), 1)}% capacity factor
- All environmental compliance targets being met

### Safety Performance
- {random.randint(0, 500)} days without lost-time incident
- {random.randint(15, 40)} safety observations submitted this period
- Completed quarterly safety training for {random.randint(50, 150)} employees
- Zero regulatory violations

### Action Items
1. **{attendees[0].split(' (')[0]}**: Follow up on equipment procurement by {(date + timedelta(days=14)).strftime('%Y-%m-%d')}
2. **{attendees[1].split(' (')[0]}**: Schedule Q{random.randint(1,4)} safety audit by {(date + timedelta(days=21)).strftime('%Y-%m-%d')}
3. **{attendees[2].split(' (')[0]}**: Submit maintenance budget proposal by {(date + timedelta(days=30)).strftime('%Y-%m-%d')}
4. **All**: Review updated procedures and provide feedback

### Decisions Made
- Approved capital expenditure request for ${random.randint(500000, 2000000):,}
- Scheduled facility outage for {(date + timedelta(days=random.randint(60, 120))).strftime('%B %Y')}
- Updated emergency response procedures based on recent drill

### Issues and Risks
- Supply chain delays on critical spare parts (monitoring)
- Weather forecast may impact scheduled maintenance
- Regulatory deadline approaching for {random.choice(['emissions', 'safety', 'environmental'])} reporting

## Next Meeting
**Date:** {(date + timedelta(days=7)).strftime('%Y-%m-%d')}  
**Time:** {random.choice(['09:00', '10:00', '13:00', '14:00'])} AM/PM  
**Location:** TBD

## Attachments
- Previous meeting minutes
- Operations report
- Safety metrics dashboard
- Budget spreadsheet
"""
        
        document = {
            "page_id": f"CONF-{40000 + i}",
            "space_key": "MEETINGS",
            "title": f"{meeting_type} - {date.strftime('%Y-%m-%d')}",
            "type": "page",
            "status": "current",
            "created_date": date.isoformat(),
            "modified_date": (date + timedelta(days=random.randint(0, 3))).isoformat(),
            "author": random.choice(["john.smith", "sarah.johnson", "mike.wilson"]),
            "body": {
                "storage": {
                    "value": body_content,
                    "representation": "storage"
                }
            },
            "metadata": {
                "meeting_type": meeting_type,
                "document_type": "Meeting Notes",
                "confidentiality": "Internal",
                "attendee_count": len(attendees)
            },
            "labels": ["meeting", "minutes", meeting_type.lower().replace(" ", "-")],
            "version": random.randint(1, 5)
        }
        
        documents.append(document)
    
    return documents

meeting_notes = generate_meeting_notes(30)
print(f"✓ Generated {len(meeting_notes)} meeting notes")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 4: Combine All Documents and Save to Storage

# COMMAND ----------

# Combine all documents
all_documents = (
    operational_reports + 
    safety_documents + 
    maintenance_docs + 
    meeting_notes
)

print(f"\n{'='*60}")
print(f"Total synthetic Confluence documents generated: {len(all_documents)}")
print(f"{'='*60}")
print(f"\nBreakdown by type:")
print(f"  - Operational Reports: {len(operational_reports)}")
print(f"  - Safety Documents: {len(safety_documents)}")
print(f"  - Maintenance Records: {len(maintenance_docs)}")
print(f"  - Meeting Notes: {len(meeting_notes)}")

# COMMAND ----------

# Convert to Spark DataFrame
from pyspark.sql.types import *

schema = StructType([
    StructField("page_id", StringType(), False),
    StructField("space_key", StringType(), False),
    StructField("title", StringType(), False),
    StructField("type", StringType(), False),
    StructField("status", StringType(), False),
    StructField("created_date", StringType(), False),
    StructField("modified_date", StringType(), False),
    StructField("author", StringType(), False),
    StructField("body", MapType(StringType(), MapType(StringType(), StringType())), False),
    StructField("metadata", MapType(StringType(), StringType()), False),
    StructField("labels", ArrayType(StringType()), False),
    StructField("version", IntegerType(), False)
])

# Create DataFrame
df = spark.createDataFrame(all_documents, schema=schema)

# Add ingestion metadata
df = df.withColumn("ingestion_timestamp", current_timestamp())
df = df.withColumn("source_system", lit("confluence"))
df = df.withColumn("data_quality_score", lit(100.0))

display(df.limit(5))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 5: Write Data to Cloud Storage (Simulating Confluence Export)

# COMMAND ----------

# Write as JSON files (simulating Confluence API export)
# Each document as a separate JSON file with date-based partitioning

df_with_partition = df.withColumn(
    "export_date", 
    to_date(col("created_date"))
)

# Write to storage
df_with_partition.write \
    .mode("overwrite") \
    .format("json") \
    .partitionBy("export_date") \
    .save(RAW_DATA_PATH)

print(f"✓ Synthetic Confluence data written to: {RAW_DATA_PATH}")

# Verify files were created
file_count = len(dbutils.fs.ls(RAW_DATA_PATH))
print(f"✓ Created partition directories: {file_count}")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 6: Display Sample Data Statistics

# COMMAND ----------

# Sample statistics
print("\n" + "="*80)
print("CONFLUENCE DATA GENERATION SUMMARY")
print("="*80)

stats_df = df.groupBy("metadata.document_type").agg(
    count("*").alias("document_count"),
    countDistinct("author").alias("unique_authors"),
    avg("version").alias("avg_version")
).orderBy(desc("document_count"))

display(stats_df)

# COMMAND ----------

# Space statistics
space_stats = df.groupBy("space_key").agg(
    count("*").alias("page_count")
).orderBy(desc("page_count"))

print("\nConfluence Spaces Summary:")
display(space_stats)

# COMMAND ----------

# Timeline distribution
timeline_df = df.withColumn("month", date_format(col("created_date"), "yyyy-MM"))
timeline_stats = timeline_df.groupBy("month").agg(
    count("*").alias("documents_created")
).orderBy("month")

print("\nDocument Creation Timeline:")
display(timeline_stats)

# COMMAND ----------

# MAGIC %md
# MAGIC ## Step 7: Validation and Quality Checks

# COMMAND ----------

# Data quality checks
print("\n" + "="*80)
print("DATA QUALITY VALIDATION")
print("="*80)

# Check for required fields
null_checks = df.select([
    count(when(col("page_id").isNull(), lit(1))).alias("null_page_id"),
    count(when(col("title").isNull(), lit(1))).alias("null_title"),
    count(when(col("author").isNull(), lit(1))).alias("null_author"),
    count(when(col("created_date").isNull(), lit(1))).alias("null_created_date")
])

print("\nNull Value Checks:")
display(null_checks)

# Check data completeness
total_records = df.count()
complete_records = df.filter(
    col("page_id").isNotNull() & 
    col("title").isNotNull() & 
    col("author").isNotNull() & 
    col("created_date").isNotNull()
).count()

print(f"\nData Completeness: {complete_records}/{total_records} ({100*complete_records/total_records:.1f}%)")

# COMMAND ----------

# MAGIC %md
# MAGIC ## Summary
# MAGIC
# MAGIC ✅ **Workspace Setup Complete!**
# MAGIC
# MAGIC ### What was created:
# MAGIC 1. Unity Catalog structure:
# MAGIC    - Catalog: `mdu_resources`
# MAGIC    - Schemas: `confluence_bronze`, `confluence_silver`, `confluence_gold`
# MAGIC
# MAGIC 2. Synthetic Confluence data:
# MAGIC    - **150 total documents** representing MDU Resources operations
# MAGIC    - Operational reports from power plants and pipeline facilities
# MAGIC    - Safety procedures and compliance documentation
# MAGIC    - Equipment maintenance records
# MAGIC    - Meeting notes and project updates
# MAGIC
# MAGIC 3. Data stored in: `{RAW_DATA_PATH}`
# MAGIC
# MAGIC ### Next Steps:
# MAGIC Run notebook **02_data_ingestion_dlt.py** to:
# MAGIC - Ingest raw JSON files using Auto Loader
# MAGIC - Create Bronze layer Delta tables
# MAGIC - Transform and normalize to Silver layer
# MAGIC
# MAGIC ---
# MAGIC **Ready for data pipeline ingestion!** 🚀

# COMMAND ----------

# Display configuration summary for next notebooks
config_summary = {
    "catalog": CATALOG_NAME,
    "bronze_schema": BRONZE_SCHEMA,
    "silver_schema": SILVER_SCHEMA,
    "gold_schema": GOLD_SCHEMA,
    "raw_data_path": RAW_DATA_PATH,
    "total_documents": len(all_documents),
    "storage_format": "json",
    "ready_for_ingestion": True
}

print("\n" + "="*80)
print("CONFIGURATION FOR NEXT NOTEBOOKS")
print("="*80)
for key, value in config_summary.items():
    print(f"{key}: {value}")
print("="*80)
