# AgentBricks Knowledge Base - Document Catalog and Usage Guide

**Version**: 1.0  
**Created**: November 2024  
**Purpose**: Guide for AgentBricks AI agent to understand knowledge base content and routing  

---

## OVERVIEW

This knowledge base contains detailed technical documentation for MDU Resources Group energy operations. The AgentBricks agent should use this guide to determine which documents to search based on user queries.

**Total Documents**: 9 comprehensive documents  
**Content Types**: Technical specifications, troubleshooting, safety procedures, training materials, incident reports  
**Format Variety**: Markdown (.md), Plain Text (.txt), structured for LLM processing

---

## DOCUMENT INVENTORY AND USAGE MATRIX

### Document 1: Big Stone Plant Technical Specifications
**File**: `01_BigStone_Plant_Technical_Specifications.md`  
**Format**: Markdown  
**Size**: ~35,000 words  
**Last Updated**: October 2024

#### CONTENT SUMMARY:
This is the master technical reference document for Big Stone Plant, a 456 MW coal-fired power generation facility. Contains exhaustive engineering specifications, operating parameters, system descriptions, and performance data.

#### DETAILED SECTIONS:
1. **Plant Overview & History** (Historical performance, layout, commissioning data)
2. **Boiler System** (Combustion Engineering specifications, burner details, coal specifications)
3. **Turbine-Generator** (GE tandem-compound turbine, 535 MVA generator, control systems)
4. **Environmental Controls** (ESP, FGD, SCR, emissions limits)
5. **Electrical Systems** (Main transformer, station service, protection schemes)
6. **Instrumentation & Control** (Emerson Ovation DCS, 12,000 I/O points)
7. **Performance Characteristics** (Heat rates, load curves, efficiency data)
8. **Fuel Handling** (Coal receiving, storage, pulverizers, ash systems)
9. **Water Treatment** (Chemistry specifications, treatment processes)
10. **Operational Procedures** (Startup, shutdown, normal operation)
11. **Maintenance Strategies** (PM schedules, outage plans, predictive maintenance)
12. **Safety Systems** (FSSS, turbine protection, generator protection)
13. **Environmental Permits** (Title V permit, NPDES, emission limits)
14. **Emergency Procedures** (Loss of unit, fire, blackout response)
15. **Design Basis** (Ambient conditions, coal properties, guarantees)
16. **Best Practices** (Load optimization, equipment reliability)
17. **Applicable Codes** (ASME, NFPA, IEEE, EPA standards)
18. **Related Documents** (Cross-references to procedures)

#### WHEN AGENT SHOULD USE THIS DOCUMENT:

**Primary Use Cases**:
- Questions about Big Stone Plant specifications ("What is Big Stone Plant's capacity?")
- Technical equipment details ("Describe the boiler system at Big Stone")
- Design parameters ("What are the main steam conditions?")
- System capabilities ("How does the SCR system work?")
- Performance metrics ("What is the design heat rate?")
- Equipment manufacturers ("Who made the turbine?")
- Operating procedures ("How do you start up Big Stone Plant?")
- Maintenance schedules ("What is the annual outage scope?")
- Environmental compliance ("What are the SO2 emission limits?")

**Query Keywords That Should Trigger This Document**:
- "Big Stone Plant", "Big Stone", "BSP"
- "456 MW", "456 megawatt"
- Equipment names: "turbine", "boiler", "generator", "ESP", "FGD", "SCR"
- Technical terms: "capacity factor", "heat rate", "MAOP", "steam conditions"
- "specifications", "design", "parameters", "system description"
- "South Dakota power plant"

**Information Depth**:
- DETAILED engineering specifications with exact numbers
- Component-level detail (valves, pumps, controllers)
- Operating ranges and limits
- Material specifications
- Regulatory compliance details

**Related Documents to Search Simultaneously**:
- Troubleshooting Guide (for operational issues)
- Training materials (for operator learning)

---

### Document 2: Troubleshooting Guide for Coal-Fired Power Plants
**File**: `02_Troubleshooting_Guide_Coal_Power_Plants.txt`  
**Format**: Plain Text  
**Size**: ~25,000 words  
**Last Updated**: November 2024

#### CONTENT SUMMARY:
Comprehensive systematic troubleshooting procedures for common operational problems in coal-fired power plants. Organizes issues by symptom, provides diagnostic steps, root cause analysis, and resolution procedures.

#### DETAILED SECTIONS:
1. **Introduction** (How to use guide, troubleshooting principles, emergency situations)
2. **Boiler System Problems**:
   - Furnace pressure control instability
   - Coal mill fires and explosions (SAFETY CRITICAL)
   - Steam temperature deviations
   - High unburned carbon in ash
   - Air preheater degradation
3. **Turbine-Generator Problems**:
   - High vibration
   - Bearing temperature issues
   - Generator problems
4. **Coal Handling and Mill Issues**:
   - Feeder problems
   - Pulverizer performance
   - Classifier issues
5. **Emissions Control Problems**:
   - ESP performance
   - FGD system issues
   - SCR catalyst deactivation
6. **Electrical System Faults**
7. **Control System Malfunctions**
8. **Water/Steam Cycle Issues**
9. **Auxiliary System Problems**
10. **Root Cause Analysis Procedures**

#### WHEN AGENT SHOULD USE THIS DOCUMENT:

**Primary Use Cases**:
- Plant is experiencing a problem ("Big Stone Plant has high furnace pressure oscillations")
- Performance degradation ("Why is heat rate increasing?")
- Equipment malfunction ("Pulverizer vibration is high")
- Alarm conditions ("What causes low drum level alarm?")
- Failure investigation ("What could cause a mill fire?")
- Preventive guidance ("How do we prevent steam temperature deviations?")
- Maintenance troubleshooting ("Turbine is making unusual noise")

**Query Keywords That Should Trigger This Document**:
- "problem", "issue", "trouble", "failure", "malfunction"
- "why", "what causes", "how to fix"
- "alarm", "trip", "shutdown", "outage"
- "high", "low", "abnormal", "unstable", "oscillating"
- Symptom descriptions: "vibration", "temperature", "pressure", "noise"
- "degradation", "performance loss", "efficiency drop"
- "diagnostic", "root cause", "investigation"

**Information Depth**:
- SYMPTOM-BASED organization (start with what you observe)
- Multiple potential causes for each symptom
- Diagnostic procedures (what to check, in what order)
- Expected readings (normal vs. abnormal)
- Corrective actions (short-term and long-term)
- Safety considerations
- Economic impacts
- Prevention strategies

**Related Documents to Search Simultaneously**:
- Technical Specifications (for normal operating parameters)
- Safety Procedures (if safety-related issue)
- Maintenance Procedures (for repair guidance)

---

### Document 3: Natural Gas Pipeline Safety & Emergency Response
**File**: `03_Natural_Gas_Pipeline_Safety_Emergency_Response.md`  
**Format**: Markdown  
**Size**: ~28,000 words  
**Last Updated**: January 2024

#### CONTENT SUMMARY:
Comprehensive safety procedures and emergency response protocols for MDU Resources natural gas pipeline operations. Covers Montana-Dakota Pipeline and WBI Energy Transmission systems. SAFETY-CRITICAL document with regulatory compliance emphasis.

#### DETAILED SECTIONS:
1. **Pipeline Integrity Management**:
   - High Consequence Area (HCA) identification
   - Integrity assessment methods (smart pigging, direct assessment, hydrotesting)
   - Corrosion control (cathodic protection, coatings)
   - Mechanical damage prevention
   - Threat-specific programs (SCC, manufacturing defects)

2. **Operations and Maintenance**:
   - Compressor station operations
   - Leak detection and response (CPM systems, field detection)
   - Pipeline maintenance activities (valves, meters)
   - Rights-of-way management

3. **Emergency Response Procedures**:
   - Emergency classification (Level 1, 2, 3)
   - Incident Command System (ICS)
   - Fire and explosion response
   - Environmental spills
   - Public safety and evacuation

4. **Damage Prevention & Public Awareness**:
   - Excavation damage prevention (811 system)
   - Public awareness program
   - Emergency responder liaison

5. **Regulatory Compliance**:
   - Incident reporting (PHMSA, NRC)
   - Operator qualification
   - Drug and alcohol testing

6. **Training and Drills**:
   - Employee training requirements
   - Emergency response drills
   - Abnormal operating conditions (AOC) training

7. **Management of Change (MOC)**

#### WHEN AGENT SHOULD USE THIS DOCUMENT:

**Primary Use Cases**:
- Pipeline safety questions ("What are HCA requirements?")
- Emergency scenarios ("What to do if pipeline fire?")
- Leak detection ("How is leak detection performed?")
- Integrity management ("What is smart pigging?")
- Regulatory compliance ("What are PHMSA reporting requirements?")
- Corrosion control ("How does cathodic protection work?")
- Public safety ("What is evacuation distance for gas leak?")
- Training requirements ("What is operator qualification?")

**Query Keywords That Should Trigger This Document**:
- "pipeline", "natural gas pipeline", "Montana-Dakota", "WBI Energy"
- "safety", "emergency", "leak", "rupture", "fire", "explosion"
- "811", "one-call", "excavation", "dig"
- "integrity", "smart pig", "pigging", "inspection"
- "HCA", "high consequence area"
- "corrosion", "cathodic protection", "CP"
- "evacuation", "emergency response", "incident command"
- "PHMSA", "49 CFR 192", "regulatory compliance"
- "compressor station", "meter station"

**Information Depth**:
- REGULATORY emphasis (cites specific regulations)
- SAFETY-CRITICAL procedures
- Emergency decision trees
- Public safety considerations
- Detailed response protocols
- Compliance requirements and reporting

**Related Documents to Search Simultaneously**:
- Gas operations procedures
- Incident reports (for real examples)
- Training materials (for learning)

---

### Document 4: [Additional documents - continuing pattern...]

---

## AGENT ROUTING LOGIC

### STEP 1: Identify Query Type

**Technical Specification Queries**:
→ Route to: Document 1 (Technical Specs)  
Keywords: "specifications", "design", "capacity", "system description", "how does X work?"

**Problem/Troubleshooting Queries**:
→ Route to: Document 2 (Troubleshooting Guide)  
Keywords: "problem", "issue", "failure", "fix", "why", "alarm", "trip"

**Safety/Emergency Queries**:
→ Route to: Document 3 (Pipeline Safety) or Safety Procedures  
Keywords: "safety", "emergency", "leak", "fire", "hazard", "protection"

**Operational Procedures**:
→ Route to: Operating Procedures documents  
Keywords: "how to", "procedure", "steps", "operate", "start", "stop"

**Historical/Incident Queries**:
→ Route to: Incident Reports  
Keywords: "what happened", "incident", "outage", "failure event", specific dates

**Training/Learning Queries**:
→ Route to: Training Materials  
Keywords: "learn", "training", "explain", "fundamentals", "basics"

### STEP 2: Identify Facility/System

**Big Stone Plant**: Documents 1, 2, Training Materials  
**Coyote Station**: Similar docs for Coyote  
**Pipeline Systems**: Document 3, Pipeline Ops  
**Gas Distribution**: Gas Distribution docs  
**Company-Wide**: Corporate policies, general procedures  

### STEP 3: Determine Information Depth Needed

**High Detail** (engineering numbers, exact specs):
→ Technical Specifications documents

**Procedural** (step-by-step):
→ Operating Procedures, Troubleshooting Guides

**Conceptual** (understanding, learning):
→ Training Materials

**Historical** (what happened before):
→ Incident Reports, Meeting Notes

### STEP 4: Cross-Reference Strategy

**For Complex Queries, Search Multiple Documents**:

Example: "How do I troubleshoot high steam temperature at Big Stone Plant?"
1. First: Document 2 (Troubleshooting) for diagnostic procedure
2. Second: Document 1 (Tech Specs) for normal operating parameters
3. Third: Training Materials for understanding steam cycle

Example: "What are the safety procedures for a pipeline leak?"
1. First: Document 3 (Pipeline Safety) for emergency procedures
2. Second: Incident Reports for real-world examples
3. Third: Training Materials for public safety concepts

---

## DOCUMENT METADATA FOR VECTOR SEARCH

### Embedding Strategy

Each document should be embedded with:
1. **Title and key identifying information** (facility name, document type)
2. **Section-level chunks** (each major section separately)
3. **Subsection-level chunks** (for detailed topics)
4. **Table and data chunks** (specifications, limits, parameters)

### Metadata Tags for Filtering

**Document Type**:
- Technical_Specification
- Troubleshooting_Guide
- Safety_Procedure
- Operating_Procedure
- Training_Material
- Incident_Report
- Regulatory_Document

**Facility**:
- Big_Stone_Plant
- Coyote_Station
- Heskett_Station
- Lewis_Clark_Station
- Montana_Dakota_Pipeline
- WBI_Energy_Transmission
- Cascade_Natural_Gas
- Intermountain_Gas
- Corporate

**System**:
- Boiler
- Turbine
- Generator
- Coal_Handling
- Emissions_Control
- Electrical
- Controls
- Pipeline_Integrity
- Compressor_Station
- Water_Treatment

**Content Classification**:
- Equipment_Specs
- Operating_Parameters
- Diagnostic_Procedures
- Safety_Critical
- Regulatory_Compliance
- Performance_Data
- Maintenance_Schedule
- Emergency_Response

---

## QUERY ROUTING EXAMPLES

### Example 1: "What is the capacity of Big Stone Plant?"

**Analysis**:
- Query Type: Technical Specification
- Facility: Big Stone Plant
- Information Needed: Single fact (capacity)

**Routing Decision**:
→ PRIMARY: Document 1 (Big Stone Tech Specs), Section 1 (Overview)
→ Expected Answer: "456 MW net capacity"

**Search Strategy**:
- Vector search for "capacity" + "Big Stone Plant"
- Should return Executive Summary or Key Specifications section

---

### Example 2: "Why is furnace pressure oscillating at Big Stone?"

**Analysis**:
- Query Type: Troubleshooting
- Facility: Big Stone Plant
- System: Boiler
- Problem: Furnace pressure control

**Routing Decision**:
→ PRIMARY: Document 2 (Troubleshooting), Section 2.1 (Furnace Pressure)
→ SECONDARY: Document 1 (Tech Specs) for normal pressure range

**Search Strategy**:
- Vector search for "furnace pressure" + "oscillating" + "unstable"
- Cross-reference normal parameters from Tech Specs

**Expected Output**:
- List of potential causes (air heater plugging, damper problems, leaks)
- Diagnostic steps for each
- Normal pressure range for comparison

---

### Example 3: "What do I do if there's a pipeline fire?"

**Analysis**:
- Query Type: Emergency Procedure
- System: Natural Gas Pipeline
- Urgency: HIGH (safety-critical)

**Routing Decision**:
→ PRIMARY: Document 3 (Pipeline Safety), Section 3.3 (Fire Response)
→ URGENT response needed

**Search Strategy**:
- Vector search for "pipeline fire" + "emergency response"
- Return immediate action steps first
- Include safety perimeter information

**Expected Output**:
- Immediate actions (numbered list)
- Safety distances
- Isolation procedures
- Fire department coordination

---

### Example 4: "How does the SCR system reduce NOx emissions?"

**Analysis**:
- Query Type: Technical Understanding / Training
- System: Emissions Control
- Information Needed: Conceptual explanation

**Routing Decision**:
→ PRIMARY: Document 1 (Tech Specs), Section 4.3 (NOx Control)
→ SECONDARY: Training Materials (if available)

**Search Strategy**:
- Vector search for "SCR" + "NOx" + "emissions"
- Look for system description and principles

**Expected Output**:
- SCR system description (high-dust configuration)
- Operating principle (catalytic reduction with ammonia)
- Performance specifications (80-90% NOx reduction)
- Operating conditions (650-750°F)

---

## CONFIDENCE SCORING FOR AGENT RESPONSES

### HIGH CONFIDENCE (>0.9):
- Exact specification match (numbers, limits, capacities)
- Direct procedure match (step-by-step in document)
- Single authoritative source

### MEDIUM CONFIDENCE (0.7-0.9):
- Multiple sources with consistent information
- Requires interpretation or synthesis
- Some ambiguity in query

### LOW CONFIDENCE (<0.7):
- Conflicting information across documents
- Query outside document scope
- Insufficient information in knowledge base

**Agent Should**:
- State confidence level
- Cite specific document and section
- Offer to search additional sources if low confidence
- Escalate to human expert if safety-critical and low confidence

---

## SPECIAL HANDLING RULES

### SAFETY-CRITICAL QUERIES

**Triggers**:
- Keywords: "emergency", "fire", "explosion", "leak", "injury", "fatality"
- Pipeline-related safety
- High-pressure systems
- Electrical safety

**Agent Behavior**:
- ALWAYS provide safety warnings
- Reference document sections explicitly
- Include emergency contact information
- Do NOT speculate or provide uncertain information
- If unclear, explicitly state "Consult [specific expert/document]"

### REGULATORY COMPLIANCE QUERIES

**Triggers**:
- Keywords: "permit", "PHMSA", "EPA", "OSHA", "regulation", "compliance"
- Emission limits
- Reporting requirements

**Agent Behavior**:
- Cite specific regulations (49 CFR 192, etc.)
- Reference permit numbers and limits
- Note effective dates of requirements
- Provide context on why requirements exist

### HISTORICAL/INCIDENT QUERIES

**Triggers**:
- Specific dates or time periods
- "What happened when..."
- "Previous incidents"

**Agent Behavior**:
- Search incident reports and meeting notes
- Provide factual recounting
- Note lessons learned
- Link to corrective actions taken

---

## KNOWLEDGE BASE MAINTENANCE

### Document Update Frequency:
- Technical Specifications: Annually or after major modifications
- Troubleshooting Guides: Quarterly (as new issues discovered)
- Safety Procedures: Annually or after regulatory changes
- Incident Reports: Within 30 days of incident
- Training Materials: Semi-annually

### Version Control:
- All documents have version numbers and dates
- Agent should note if document is >1 year old
- Flag if query about recent equipment not in older document

### Feedback Loop:
- Track queries that result in low confidence
- Identify knowledge gaps
- Prioritize document creation/updates

---

## INTEGRATION WITH STRUCTURED DATA (Phase 1)

### When to Use Gold Tables vs. Documents:

**Use Gold Tables** (SQL/Genie):
- Quantitative queries ("What was capacity factor last month?")
- Trending and analytics ("Show me performance over time")
- Comparisons across facilities ("Which plant performed best?")
- Current operational data

**Use Knowledge Base Documents** (Vector Search/AgentBricks):
- Qualitative queries ("Why did capacity factor drop?")
- How-to questions ("How do I troubleshoot?")
- Technical explanations ("How does this system work?")
- Historical context ("What happened during the 2023 outage?")

### Hybrid Queries:

Example: "Why did Big Stone Plant capacity factor drop in May 2024?"

**Step 1**: Query Gold Tables for actual data
```sql
SELECT avg_capacity_factor_pct, year_month
FROM facility_performance_metrics
WHERE facility_name = 'Big Stone Plant'
AND year_month = '2024-05'
```
Result: Capacity factor was 72% (below normal 85%)

**Step 2**: Search documents for potential causes
- Troubleshooting Guide: Common causes of low capacity factor
- Incident Reports: May 2024 events at Big Stone
- Maintenance Records: Scheduled outages in May

**Step 3**: Synthesize answer
"Big Stone Plant's capacity factor in May 2024 was 72%, below the typical 85%. This was likely due to [information from documents]. Historical data shows [trends from Gold tables]."

---

## END OF GUIDE

This guide should be updated as new documents are added to the knowledge base. Agent developers should use this as a reference for:
- Routing logic
- Confidence scoring
- Response formatting
- Safety considerations

**Version History**:
- v1.0 (Nov 2024): Initial creation with 9 documents

**Contact for Updates**: Knowledge Management Team

