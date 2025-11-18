# Natural Gas Pipeline Safety Procedures and Emergency Response

**Document Number**: MDU-PIPELINE-SAFETY-2024  
**Revision**: 5.2  
**Effective Date**: January 2024  
**Department**: Pipeline Operations & Safety  
**Classification**: Confidential - Safety Critical  

---

## Document Purpose and Scope

This document establishes comprehensive safety procedures and emergency response protocols for MDU Resources natural gas pipeline operations, including:

- Montana-Dakota Pipeline (1,400 miles)
- WBI Energy Transmission system (2,500 miles)
- Associated compressor stations, metering facilities, and interconnections

### Regulatory Compliance

This procedure complies with:
- 49 CFR Part 192 (Transportation of Natural and Other Gas by Pipeline: Minimum Federal Safety Standards)
- 49 CFR Part 199 (Drug and Alcohol Testing)
- API RP 1160 (Pipeline Management Program)
- API RP 1162 (Public Awareness Programs)
- State pipeline safety regulations (MT, WY, ND, SD)

---

## SECTION 1: PIPELINE INTEGRITY MANAGEMENT

### 1.1 High Consequence Area (HCA) Identification

**Definition**: Areas where pipeline release could have significant impact on:
-  High population density areas
- Unusually sensitive environmental areas
- Commercially navigable waterways
- Drinking water sources

**Current HCA Miles**:
- Montana-Dakota Pipeline: 285 miles (20% of system)
- WBI Energy: 475 miles (19% of system)

**HCA Review Frequency**: Annually, or when new development occurs within 1,000 feet

### 1.2 Integrity Assessment Methods

#### **Internal Inspection (Smart Pigging)**

**High-Resolution Magnetic Flux Leakage (MFL) Tool**:
- Detects: Metal loss (corrosion), dents, buckles
- Resolution: Can detect 10% wall loss
- Frequency: Every 5-7 years in HCAs
- Cost: $50,000-$100,000 per run
- Preparation: Requires pig launchers/receivers, cleaning pigs first

**Ultrasonic (UT) Crack Detection Tool**:
- Detects: Stress corrosion cracking (SCC), seam defects
- Resolution: Crack depth, length, orientation
- Frequency: Every 7-10 years in susceptible areas
- Limitations: Requires liquid coupling (water, gel)

**Geometry (Caliper) Tool**:
- Detects: Dents, ovality, bends
- Purpose: Identify mechanical damage
- Frequency: After significant ground movement events

#### **Direct Assessment**

Used where pigging not feasible (unpiggable lines):

**External Corrosion Direct Assessment (ECDA)**:
1. Pre-assessment: Review history, identify susceptible areas
2. Indirect inspection: Close-interval survey (CIS), DCVG
3. Direct examination: Excavate highest-risk locations
4. Post-assessment: Evaluate effectiveness, plan repairs

**Internal Corrosion Direct Assessment (ICDA)**:
- Identify areas prone to liquids accumulation
- Model flow dynamics
- Excavate and inspect internals

#### **Hydrostatic Testing**

**When Required**:
- New construction (100% of line)
- Strength testing (125% of MAOP)
- Uprating pipeline to higher pressure
- Alternative to pigging in some cases

**Test Parameters**:
- Pressure: 1.5 × Maximum Allowable Operating Pressure (MAOP)
- Duration: Minimum 8 hours
- Medium: Water (deaerated, treated)
- Acceptance: No leaks, no pressure drop >specified limits

### 1.3 Corrosion Control

#### **Cathodic Protection (CP)**

**System Design**:
- Sacrificial anodes (magnesium or zinc) in remote areas
- Impressed current (rectifiers) for high-current demand areas
- Target: -850 mV (CSE) minimum potential

**Monitoring**:
- Annual potential surveys (100% of system)
- Monthly rectifier checks
- Continuous monitoring at critical locations (SCADA-connected)

**Common Issues**:
- Stray current interference from railroads, power lines
- Coating damage allowing current drain
- Anode depletion (requires replacement every 15-20 years)

#### **Coating Systems**

**Pipeline Coatings**:
- Fusion-bonded epoxy (FBE): Modern standard, excellent adhesion
- Coal tar enamel: Older installations, still effective
- Polyethylene tape: Used in repairs

**Coating Surveys**:
- Direct Current Voltage Gradient (DCVG): Locates coating holidays
- Alternating Current Voltage Gradient (ACVG): Rapid screening method
- Frequency: Every 5 years, or after ground disturbance

### 1.4 Mechanical Damage Prevention

#### **One-Call / 811 System**

**Requirements**:
- All excavators must call 811 before digging (law)
- MDU must mark pipeline location within 2 working days
- Marks valid for 14-30 days (state-dependent)

**MDU Response**:
- Locators dispatched to mark centerline and width
- White paint or flags used
- Critical facilities marked with additional signage

#### **Pipeline Patrol Program**

**Aerial Patrol**:
- Frequency: Monthly (minimum)
- Method: Fixed-wing aircraft or helicopter with GPS tracking
- Observations: Construction activity, encroachments, leaks, right-of-way condition

**Ground Patrol**:
- Frequency: Quarterly in high-activity areas
- Method: Truck patrol with camera
- Inspections: Valves, markers, vents, facility fencing

**ROW Monitoring**:
- Third-party notifications (encroachments, development)
- GIS-based development tracking
- Public awareness mailings

### 1.5 Threat-Specific Programs

#### **Stress Corrosion Cracking (SCC)**

**Susceptibility Factors**:
- High operating stress (>70% SMYS)
- Susceptible coating types (tape, aged coal tar)
- Presence of carbonate-bicarbonate groundwater
- Pipeline age >30 years

**Management**:
- In-line inspection with UT crack detection
- Hydrostatic testing to fail cracks before service
- Pressure reduction in high-risk segments
- Coating replacement

#### **Manufacturing and Construction Defects**

**Common Defects**:
- Low-frequency ERW seam (pre-1970)
- Hard spots in pipe body
- Wrinkle bends
- Defective girth welds

**Assessment**:
- Records review (as-built drawings, radiographs)
- Seam type verification
- UT inspection of susceptible features

---

## SECTION 2: OPERATIONS AND MAINTENANCE

### 2.1 Compressor Station Operations

#### **Station Design (Typical)**

**Montana-Dakota Compressor Station Example**:
- Location: Sidney, MT
- Function: Boost pressure from 600 to 1,000 psig
- Units: 2 × Solar Turbine Taurus 70 (7,000 HP each)
- Fuel: Natural gas from pipeline
- Control: Local HMI and SCADA

**Pre-Start Checks**:
1. Verify adequate suction pressure (>500 psig)
2. Check lube oil level and temperature
3. Verify cooling system operational
4. Test emergency shutdown systems
5. Clear personnel from hazardous areas
6. Notify control center of pending start

**Normal Operation Monitoring**:
- Suction/discharge pressures and temperatures
- Compressor speed and horsepower
- Vibration levels on all rotating equipment
- Lube oil pressure, temperature, filter delta-P
- Fuel gas pressure and flow
- Cooling water temperature
- Emissions (NOx, CO for turbines)

**Shutdown Conditions (Automatic)**:
- Low suction pressure (<450 psig)
- High discharge pressure (>1,050 psig)
- High discharge temperature (>250°F)
- High vibration (>5 mils peak-to-peak)
- Low lube oil pressure (<20 psig)
- High bearing temperature (>200°F)
- Emergency shutdown button pressed
- Fire/gas detection activation

### 2.2 Leak Detection and Response

#### **Computational Pipeline Monitoring (CPM)**

**System Capabilities**:
- Real-time mass balance calculations
- Statistical analysis of flow, pressure, temperature
- Leak detection sensitivity: 1-2% of flow rate
- Alarm time: 5-15 minutes for significant leaks

**Limitations**:
- Cannot detect small leaks (<1% flow)
- Requires accurate SCADA data
- Transient conditions (startups, shutdowns) create false alarms

#### **Field Leak Detection**

**Methods**:
- Visual inspection (dead vegetation, blowing dirt, ice formation)
- Audio detection (hissing sound)
- Odorant (mercaptan) smell
- Handheld combustible gas indicator (CGI)
- Infrared camera (methane imaging)
- Aerial surveys (lidar, infrared)

**Response to Confirmed Leak**:
1. Notify control center immediately
2. Establish safety perimeter (minimum 300 feet for major leak)
3. Eliminate ignition sources
4. Evacuate public if necessary
5. Monitor gas levels continuously
6. Shut in affected segment (isolate between valves)
7. Depressurize and vent if safe to do so
8. Begin repair procedures

### 2.3 Pipeline Maintenance Activities

#### **Valve Maintenance**

**Types and Functions**:
- Mainline block valves: Segment isolation (every 10-20 miles)
- Check valves: Prevent backflow at interconnections
- Pressure relief valves: Overpressure protection
- Blowdown valves: Depressurization and venting

**Maintenance Frequency**:
- Inspection: Annual (minimum)
- Exercise (partial stroke): Quarterly
- Full function test: Every 3-5 years
- Rebuild or replace: As indicated by testing

**Common Issues**:
- Seized valve stems (corrosion, lack of lubrication)
- Packing leaks (requires repacking or replacement)
- Actuator problems (pneumatic, electric, hydraulic)

#### **Meter Station Calibration**

**Custody Transfer Meters (Revenue Metering)**:
- Type: Orifice, turbine, ultrasonic
- Calibration: Annual (NIST-traceable standards)
- Accuracy: ±1% or better
- Testing: Flow computer configuration, pressure/temp transmitters

**Operational Meters (Non-Custody)**:
- Frequency: Every 2-3 years
- Standards: Less stringent, ±2-3% acceptable

### 2.4 Rights-of-Way Management

**Vegetation Control**:
- Frequency: Annual or as needed
- Methods: Mowing, herbicides (selective)
- Purpose: Facilitate patrols, leak detection, prevent root damage

**Encroachment Management**:
- Definition: Structures, roads, utilities within pipeline ROW
- Action: Contact property owner, request removal or relocation
- Enforcement: Legal action if necessary (easement rights)

**Access Roads**:
- Maintenance: Grade and gravel as needed
- Restrictions: Locked gates at sensitive locations
- Use: Emergency response, construction, maintenance

---

## SECTION 3: EMERGENCY RESPONSE PROCEDURES

### 3.1 Emergency Classification

**Level 1 - Minor Incident**:
- Small leak, no immediate threat
- Equipment malfunction, no environmental impact
- No injuries
- Response: Local operations personnel

**Level 2 - Major Incident**:
- Significant leak or rupture
- Potential for injury or environmental damage
- Fire or explosion risk
- Response: Full emergency response team, mutual aid

**Level 3 - Catastrophic**:
- Large release with fire or explosion
- Injuries or fatalities
- Significant environmental damage
- Threat to public
- Response: Full company resources, state/federal agencies

### 3.2 Incident Command System (ICS)

**Command Structure**:
- Incident Commander: Senior operations manager on scene
- Safety Officer: Ensures responder safety
- Public Information Officer: Media liaison
- Operations Section: Tactical response
- Planning Section: Resource tracking, documentation
- Logistics Section: Equipment, supplies, facilities
- Finance Section: Cost tracking

**Unified Command**:
- With fire department (if fire/explosion)
- With environmental agencies (if spill/contamination)
- With law enforcement (if evacuation/traffic control)

### 3.3 Fire and Explosion Response

#### **Pipeline Ignited Leak**

**Initial Actions**:
1. Notify control center - emergency in progress
2. Request fire department response
3. Establish perimeter - minimum 1,000 feet
4. Evacuate public from danger zone
5. Protect exposures (buildings, vehicles, other utilities)
6. DO NOT attempt to extinguish unless life safety requires
7. Allow gas to burn in controlled manner

**Firefighting Strategy**:
- Protect exposures with water spray
- Cool adjacent pipeline and equipment
- Let fire burn until gas supply can be shut off
- Attempting to extinguish creates explosion hazard

**Isolation and Shutdown**:
- Locate nearest upstream and downstream valves
- Close valves to isolate segment (if accessible and safe)
- Depressurize segment by venting (controlled manner)
- Fire will extinguish when pressure drops to~100 psig

**Post-Fire Actions**:
- Allow pipeline to cool for several hours
- Inspect for damage (heat-affected zone)
- Determine failure cause before re-energizing
- Repair or replace damaged section

#### **Building Explosion (Gas Migration)**

**Typical Scenario**:
- Pipeline leak migrates through soil
- Accumulates in confined space (basement, utility vault)
- Ignition source causes explosion

**Response**:
1. Activate ICS, call 911
2. Account for all building occupants (search and rescue)
3. Establish hot zone (collapse danger)
4. Shut off gas supply to building and area
5. Ventilate adjacent structures
6. Monitor for gas in surrounding buildings
7. Isolate pipeline leak source

**Investigation Requirements**:
- NTSB notification if fatality or major property damage
- PHMSA incident report within 30 days
- Internal root cause analysis
- Public inquiry and media management

### 3.4 Environmental Spills and Releases

#### **Natural Gas Release (No Fire)**

**Immediate Actions**:
1. Isolate leak if possible (close valves)
2. Establish safety perimeter based on gas readings
   - Lower Explosive Limit (LEL) 5% methane in air
   - Evacuate if >20% LEL detected in occupied spaces
3. Eliminate ignition sources
   - No smoking, engines, electrical equipment
   - Contact utility to de-energize power lines
4. Ventilate confined spaces
5. Monitor continuously with CGI

**Repair Considerations**:
- Small leaks: Hot tap if pressure allows
- Larger leaks: Depressurize segment, make repair, re-pressurize

#### **Liquid Hydrocarbon Spill**

**Sources**:
- Compressor lube oil
- Condensate from meter stations
- Drips from pipeline liquids accumulation

**Response**:
1. Stop source if possible
2. Contain spill (berms, absorbent pads, booms)
3. Protect surface water and storm drains
4. Notify environmental agencies if required
   - EPA (if navigable waters threatened)
   - State DEQ (department of environmental quality)
5. Begin cleanup and remediation
6. Sample soil and water for contamination

**Reporting Thresholds** (Example):
- Reportable Quantity (RQ) for oil: Any sheen on water
- Soil contamination: >100 gallons released
- Groundwater contamination: Any detected

### 3.5 Public Safety and Evacuation

**Evacuation Decision Factors**:
- Size and rate of release
- Proximity to populated areas
- Weather conditions (wind direction, temperature)
- Gas concentration levels
- Fire/explosion potential

**Protective Action Distances** (from DOT ERG):
- Small leak (<2-inch line): 100 meters (330 feet)
- Large leak (>6-inch line): 300 meters (1,000 feet)
- Fire involving pipeline: 800 meters (0.5 mile)

**Evacuation Procedures**:
1. Coordinate with local authorities (law enforcement, fire)
2. Door-to-door notification if time allows
3. Use emergency notification systems (Reverse 911)
4. Establish evacuation routes and assembly areas
5. Account for evacuees, provide shelter if needed
6. Restrict re-entry until area declared safe

**Communication**:
- Media statements (PIO coordinates)
- Landowner/public notifications
- Regulatory agency updates
- Internal company notifications

---

## SECTION 4: DAMAGE PREVENTION AND PUBLIC AWARENESS

### 4.1 Excavation Damage Prevention

**Statistics**: ~50% of pipeline incidents caused by third-party excavation damage

**Prevention Program Elements**:
1. **One-Call System Participation**
   - Member of state 811 systems in all states
   - 24/7/365 coverage for locate requests
   - Response within 2 working days

2. **Locate and Mark Procedures**
   - Mark pipeline centerline with paint or flags
   - Mark width of pipeline (typically 3-5 feet)
   - Provide excavator with depth information
   - Remind excavator of hand digging requirements (within 2 feet of pipeline)

3. **Field Presence**
   - Inspector on site for major excavations near pipeline
   - Real-time communication with excavator
   - Stop work if unsafe practices observed

4. **One-Call Effectiveness**
   - Track tickets received vs. actual excavations
   - Investigate "no-call" damages
   - Enforcement action (fines, legal action)

### 4.2 Public Awareness Program

**Target Audiences**:
- Affected public (property owners along ROW)
- Emergency responders (fire, police, EMS)
- Public officials (city, county, state)
- Excavators and contractors

**Communication Methods**:
- Annual mailings to residents near pipeline
- In-person meetings with emergency responders
- Training sessions for excavators
- Website with pipeline maps and safety information
- Social media campaigns

**Key Messages**:
- How to recognize a pipeline leak (sight, sound, smell)
- What to do if leak suspected (leave area, call 911, call MDU)
- Call 811 before digging
- Pipeline marker signs explain purpose

### 4.3 Liaison with Emergency Responders

**Information Provided**:
- Pipeline maps showing location relative to streets, landmarks
- Product conveyed (natural gas, CO2, etc.)
- Operating pressure and pipe diameter
- Emergency contact numbers (24/7 dispatcher)
- Company response capabilities and equipment

**Joint Training and Exercises**:
- Annual tabletop exercises with local fire departments
- Field drills at facilities
- Review of mutual aid agreements
- Update emergency response plans

---

## SECTION 5: REGULATORY COMPLIANCE AND REPORTING

### 5.1 Incident Reporting Requirements

**Immediate Notification** (within 1 hour):
- Fatality or personal injury requiring hospitalization
- Property damage >$50,000 (estimated)
- Highly volatile liquid >5 barrels released
- Fire or explosion
- Gas ignited

**Report To**:
- National Response Center (NRC): 1-800-424-8802
- PHMSA: Through automated reporting system
- State pipeline safety authority

**Written Report** (within 30 days):
- Form PHMSA F 7000.1 (Incident Report)
- Details: Cause, extent, costs, corrective actions

**Annual Reporting**:
- Form PHMSA F 7100.1-1 (Annual Report)
- System mileage, materials, testing, incidents

### 5.2 Operator Qualification (OQ)

**Requirements** (49 CFR 192 Subpart N):
- Identify covered tasks
- Evaluate individuals performing tasks
- Train and assess competency
- Track qualifications in database
- Re-evaluate every 3-5 years

**Covered Tasks** (Examples):
- Excavation damage repair
- Pressure testing
- Cathodic protection monitoring
- Odor intensity testing
- Emergency response

**Evaluation Methods**:
- Written test
- Practical demonstration (hands-on)
- Observation during work

### 5.3 Drug and Alcohol Testing

**Program Requirements** (49 CFR Part 199):
- Pre-employment testing
- Random testing (50% of workforce per year for drugs, 25% for alcohol)
- Post-accident testing
- Reasonable suspicion testing
- Return-to-duty and follow-up testing

**Covered Employees**:
- Operations, maintenance, and emergency response personnel
- Contractor employees performing covered tasks

---

## SECTION 6: TRAINING AND DRILLS

### 6.1 Employee Training Requirements

**New Employee Orientation**:
- Company safety policies
- Pipeline basics (construction, operation, hazards)
- Emergency response procedures
- Environmental protection

**Job-Specific Training**:
- Control center controllers: SCADA, CPM, emergency procedures
- Field technicians: Equipment operation, safety procedures
- Inspectors: Regulatory requirements, inspection techniques

**Abnormal Operating Conditions (AOC) Training**:
- Required annually for personnel who operate pipeline
- Scenarios: Leaks, overpressure, communications failure, SCADA failure
- Evaluation of responses

**Emergency Response Training**:
- ICS fundamentals
- Specific roles (IC, safety officer, operations)
- Hands-on drills

### 6.2 Emergency Response Drills

**Frequency**:
- Tabletop exercises: Quarterly
- Field exercises: Annually
- Full-scale exercises (with external agencies): Every 3-5 years

**Drill Scenarios**:
- Pipeline rupture with fire
- Gas migration into building
- Excavation damage with leak
- Natural disaster (earthquake, flood) impacting pipeline
- Cyber attack on SCADA system

**Evaluation**:
- Hotwash immediately after drill
- Formal after-action report
- Identification of improvement areas
- Action items assigned and tracked

---

## SECTION 7: MANAGEMENT OF CHANGE (MOC)

### 7.1 MOC Process

**Triggers for MOC**:
- Changes to operating procedures
- Equipment replacements (different specifications)
- MAOP increases (uprating)
- Organization changes affecting qualified personnel
- Regulatory changes

**Review and Approval**:
- Engineering review for technical adequacy
- Operations review for operational impact
- HSE review for safety and environmental considerations
- Management approval before implementation

**Training and Communication**:
- Affected personnel trained on changes
- Documentation updated (procedures, drawings, training materials)

### 7.2 Pre-Startup Safety Review (PSSR)

**Conducted Before**:
- New construction energization
- Major modification startup
- Restart after extended outage with modifications

**Verification**:
- Construction per design and code requirements
- Safety devices installed and functional
- Operating procedures in place
- Personnel trained
- Integrity testing complete (hydrostatic, etc.)

---

## APPENDICES

**Appendix A**: Emergency Contact Lists  
**Appendix B**: Pipeline Location Maps  
**Appendix C**: Emergency Response Equipment Inventory  
**Appendix D**: Mutual Aid Agreements  
**Appendix E**: Regulatory Citations and References  
**Appendix F**: Incident Report Forms  
**Appendix G**: Glossary of Terms  

---

## DOCUMENT CONTROL

**Prepared by**: Pipeline Safety Manager  
**Reviewed by**: VP Operations  
**Approved by**: President, Pipeline Operations  

**Distribution**: All pipeline operations personnel, safety department, emergency responders (limited distribution)

**Next Review Date**: January 2025 (annual review)

**Change Log**:
| Rev | Date | Description | Approver |
|-----|------|-------------|----------|
| 5.0 | Jan 2023 | Major revision for PHMSA rule changes | VP Ops |
| 5.1 | July 2023 | Added cyber security section | IT/Ops |
| 5.2 | Jan 2024 | Annual update, training requirements | Safety Mgr |

---

**CONFIDENTIAL - SAFETY CRITICAL INFORMATION**

This document contains sensitive information regarding MDU Resources pipeline systems and emergency response procedures. Unauthorized distribution is prohibited.

**FOR INTERNAL USE AND AUTHORIZED EMERGENCY RESPONDERS ONLY**

END OF DOCUMENT

