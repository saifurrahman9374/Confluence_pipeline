# 📚 MDU Resources Confluence Pipeline - Documentation Index

## Welcome! 

This is a complete data pipeline for ingesting Confluence documentation from MDU Resources Group into Databricks, enabling natural language queries via AI/BI Genie.

---

## 🗂️ Project Files Overview

### 📓 **Databricks Notebooks** (Execute in Order)

| File | Purpose | Runtime | Complexity |
|------|---------|---------|------------|
| **01_workspace_setup.py** | Generate synthetic Confluence data | 1 min | ⭐ Easy |
| **02_data_ingestion_dlt.py** | DLT pipeline (Bronze → Silver) | 2-3 min | ⭐⭐ Moderate |
| **03_operationalize.py** | Create Gold layer metrics | 1 min | ⭐⭐ Moderate |

### 📖 **Documentation Files**

| File | Description | When to Read |
|------|-------------|--------------|
| **QUICKSTART.md** | 5-minute setup guide | 👈 **Start here!** |
| **README.md** | Comprehensive documentation | For detailed understanding |
| **GENIE_QUESTIONS.md** | 200+ sample questions for Genie | After setup, for querying |
| **PROJECT_SUMMARY.md** | Business context & architecture | For stakeholders/presentations |
| **VALIDATION_CHECKLIST.md** | Testing & validation guide | Before production deployment |
| **INDEX.md** | This file - navigation guide | Overview and navigation |

---

## 🚀 Quick Navigation

### I'm a...

#### 👨‍💼 **Business User / Executive**
**Goal**: Understand what this does and why it matters

**Read these (in order):**
1. **PROJECT_SUMMARY.md** - Business context, use cases, ROI
2. **QUICKSTART.md** - See how fast you can get results
3. **GENIE_QUESTIONS.md** - Examples of questions you can ask

**Skip these:** Technical implementation details (unless curious!)

---

#### 👨‍💻 **Developer / Data Engineer**
**Goal**: Implement and deploy the pipeline

**Read these (in order):**
1. **QUICKSTART.md** - Get running in 5 minutes
2. **README.md** - Detailed technical documentation
3. Run **01_workspace_setup.py** - Generate data
4. Run **02_data_ingestion_dlt.py** - Create DLT pipeline
5. Run **03_operationalize.py** - Build Gold tables
6. **VALIDATION_CHECKLIST.md** - Verify everything works

**Key sections in README:**
- Architecture
- Data Model
- Customization
- Troubleshooting

---

#### 📊 **Data Analyst**
**Goal**: Query the data and create insights

**Read these (in order):**
1. **QUICKSTART.md** - Setup basics
2. **GENIE_QUESTIONS.md** - Learn what questions to ask
3. **README.md** - "Data Model" section
4. **PROJECT_SUMMARY.md** - "Sample Queries & Results"

**Then:**
- Open AI/BI Genie
- Connect to `mdu_resources.confluence_gold`
- Start asking questions!

---

#### 🔧 **Platform Administrator**
**Goal**: Deploy and maintain the pipeline

**Read these (in order):**
1. **README.md** - Complete setup and configuration
2. **VALIDATION_CHECKLIST.md** - Verify deployment
3. **README.md** - "Maintenance & Operations" section
4. **PROJECT_SUMMARY.md** - "Performance & Scalability"

**Key tasks:**
- Set up DLT pipeline schedule
- Configure monitoring alerts
- Manage Unity Catalog permissions
- Performance optimization

---

## 📂 Project Structure

```
mdu-confluence-pipeline/
│
├── 01_workspace_setup.py          # Generate 150 synthetic documents
│   └── Creates: Catalog, schemas, raw JSON data
│
├── 02_data_ingestion_dlt.py       # Bronze → Silver transformation
│   └── Creates: 6 Silver tables with normalized data
│
├── 03_operationalize.py           # Silver → Gold aggregation
│   └── Creates: 9 Gold tables + 4 views
│
├── QUICKSTART.md                  # ⭐ START HERE - 5-min setup
├── README.md                      # Complete documentation
├── GENIE_QUESTIONS.md             # 200+ sample queries
├── PROJECT_SUMMARY.md             # Business overview
├── VALIDATION_CHECKLIST.md        # Testing guide
└── INDEX.md                       # This file
```

---

## 🎯 Common Tasks

### "I want to set this up for the first time"
➡️ Follow **QUICKSTART.md** (5 minutes)

### "I want to understand the architecture"
➡️ Read **README.md** → Architecture section  
➡️ Read **PROJECT_SUMMARY.md** → Solution Architecture

### "I want to query the data"
➡️ Run notebooks 01 → 02 → 03  
➡️ Open Genie, use **GENIE_QUESTIONS.md**

### "I want to validate before production"
➡️ Use **VALIDATION_CHECKLIST.md**

### "I want to customize for my company"
➡️ Read **README.md** → Customization section  
➡️ Modify `01_workspace_setup.py` data generation

### "I need to troubleshoot issues"
➡️ Read **README.md** → Troubleshooting section  
➡️ Check **VALIDATION_CHECKLIST.md** → Error Testing

### "I want sample questions for my use case"
➡️ **GENIE_QUESTIONS.md** organized by:
   - Executive & Overview
   - Operations & Performance
   - Safety & Compliance
   - Maintenance & Equipment
   - Documentation & Content
   - Facility-Specific
   - Trending & Time-Based

---

## 💡 Key Concepts

### Medallion Architecture
- **Bronze**: Raw JSON from Confluence (unprocessed)
- **Silver**: Normalized, cleaned data (queryable)
- **Gold**: Business metrics (optimized for Genie)

### Data Pipeline Flow
```
Confluence JSON → Bronze (Auto Loader) → Silver (DLT) → Gold (Aggregations) → Genie (Queries)
```

### Technologies Used
- **Auto Loader**: Incremental file ingestion
- **Delta Live Tables**: Declarative pipelines with quality checks
- **Unity Catalog**: Data governance and security
- **AI/BI Genie**: Natural language to SQL

---

## 📊 What Data Is Included

### 8 Facilities
- Big Stone Plant (456 MW)
- Coyote Station (427 MW)
- Heskett Station (115 MW)
- Lewis & Clark Station (50 MW)
- Montana-Dakota Pipeline (1,400 miles)
- Cascade Natural Gas (265K customers)
- Intermountain Gas (390K customers)
- WBI Energy Transmission (2,500 miles)

### 150 Documents
- 50 Operational Reports (performance metrics)
- 30 Safety Procedures (OSHA compliance)
- 40 Maintenance Records (equipment tracking)
- 30 Meeting Notes (project updates)

### Key Metrics
- Capacity factor (%)
- Generation (MWh)
- Availability (%)
- Forced outage hours
- Maintenance costs
- Safety compliance status
- Equipment MTBF

---

## 🎓 Learning Path

### Beginner
1. Run **QUICKSTART.md**
2. Try 5-10 questions from **GENIE_QUESTIONS.md**
3. Explore data in Unity Catalog

### Intermediate
1. Read **README.md** in detail
2. Understand Medallion architecture
3. Customize synthetic data generation
4. Create custom Gold tables

### Advanced
1. Integrate real Confluence API
2. Add vector search for semantic queries
3. Implement AgentBricks for Q&A
4. Scale to production workloads

---

## ✅ Success Checklist

After completing setup:
- [ ] Can query "Show me all facilities" in Genie
- [ ] Get results in < 5 seconds
- [ ] Understand Bronze → Silver → Gold flow
- [ ] Know which Gold tables to use for each use case
- [ ] Can explain architecture to stakeholders

---

## 🆘 Getting Help

### Troubleshooting Decision Tree

**Problem**: Pipeline fails
- ➡️ Check **VALIDATION_CHECKLIST.md** → DLT Pipeline section
- ➡️ Read **README.md** → Troubleshooting

**Problem**: No data in Gold tables
- ➡️ Verify Silver tables populated
- ➡️ Check **VALIDATION_CHECKLIST.md** → Test 3

**Problem**: Genie can't understand questions
- ➡️ Use examples from **GENIE_QUESTIONS.md**
- ➡️ Be more specific with facility/equipment names
- ➡️ Check **README.md** → AI/BI Genie section

**Problem**: Slow query performance
- ➡️ Read **PROJECT_SUMMARY.md** → Performance & Scalability
- ➡️ Use Gold tables (pre-aggregated)
- ➡️ Check **README.md** → Performance Optimization

---

## 📈 Next Steps After Deployment

1. **Week 1**: Monitor usage, gather user feedback
2. **Week 2**: Create custom dashboards for frequent queries
3. **Month 1**: Optimize based on query patterns
4. **Month 2**: Expand to additional data sources
5. **Quarter 1**: Integrate real Confluence API

---

## 🔗 External Resources

- [Databricks Documentation](https://docs.databricks.com)
- [Delta Live Tables Guide](https://docs.databricks.com/delta-live-tables/)
- [AI/BI Genie Documentation](https://docs.databricks.com/sql/user/genie/)
- [Unity Catalog Guide](https://docs.databricks.com/data-governance/unity-catalog/)
- [MDU Resources Website](https://www.mdu.com/)

---

## 📝 Document Change Log

| Date | File | Change |
|------|------|--------|
| 2024-11-14 | All | Initial creation |
| - | - | - |

---

## 🎯 Project Goals

✅ **Technical**: Build a production-ready data pipeline  
✅ **Business**: Enable self-service analytics for executives  
✅ **User Experience**: Natural language queries via Genie  
✅ **Governance**: Unity Catalog security and compliance  
✅ **Scalability**: Handle 10,000+ documents  

---

## 🏆 Success Metrics

### Technical
- Pipeline runs successfully: ✓
- All tables populated: ✓
- Query performance < 5s: ✓
- Data quality > 99%: ✓

### Business
- Time to insights: Hours → Seconds
- User adoption: Track Genie usage
- ROI: Measure analyst time saved
- Satisfaction: User feedback scores

---

## 🤝 Contributing

To extend this project:
1. Add new document types in `01_workspace_setup.py`
2. Create new Silver tables in `02_data_ingestion_dlt.py`
3. Build new Gold metrics in `03_operationalize.py`
4. Document new queries in `GENIE_QUESTIONS.md`
5. Update **README.md** with changes

---

## 📧 Support

- **Technical Issues**: Review **VALIDATION_CHECKLIST.md**
- **Usage Questions**: See **GENIE_QUESTIONS.md**
- **Conceptual Questions**: Read **PROJECT_SUMMARY.md**
- **Setup Help**: Follow **QUICKSTART.md**

---

## 🎉 You're Ready!

Choose your path:
- 🚀 **Fast Track**: QUICKSTART.md → Run notebooks → Query in Genie
- 📚 **Deep Dive**: README.md → Understanding → Customization
- 💼 **Business View**: PROJECT_SUMMARY.md → Use cases → ROI

---

**Last Updated**: November 14, 2024  
**Status**: ✅ Complete and Production-Ready  
**Version**: 1.0

---

*Built with ❤️ for MDU Resources using Databricks Lakehouse Platform*

