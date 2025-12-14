# Study Protocol
## Measuring Developers' Mental Models of Library Software Systems

**Version:** 1.0  
**Date:** December 2024  
**Researchers:** Huzefa Ismail Jadliwala, Karan Suhas Dhanawade

---

## Overview

This protocol describes the standardized procedure for conducting experimental sessions to investigate how function-level intent comments affect developers' mental models of library modules.

**Study Design:** Between-subjects controlled experiment  
**Conditions:** 2 (Variant A: No Comments vs. Variant B: Intent Comments)  
**Target Sample:** 20 participants (10 per condition)  
**Session Duration:** ~30-35 minutes per participant

---

## Pre-Session Preparation

### Materials Checklist

For **each** participant session, prepare the following materials:

**General Materials:**
- [ ] Informed consent form (2 copies: 1 for participant, 1 for records)
- [ ] Programming experience questionnaire
- [ ] Instruction sheet
- [ ] Warmup exercise sheet
- [ ] Block diagram template
- [ ] Component label sheet
- [ ] Pen or pencil
- [ ] Timer/stopwatch

**Condition-Specific Materials:**
- [ ] **Variant A** (No Comments): calc-lib code without intent comments
- [ ] **Variant B** (Intent Comments): calc-lib code with intent comments

**Researcher Materials:**
- [ ] Participant assignment list (randomized conditions)
- [ ] Scoring rubric
- [ ] Ground truth architecture document
- [ ] Session notes template

### Room Setup

- [ ] Quiet room with minimal distractions
- [ ] Individual workspace with desk/table
- [ ] Comfortable seating
- [ ] Good lighting
- [ ] No computer or internet access available
- [ ] Researcher seated at distance (not watching over shoulder)

### Randomization

Before data collection begins:
1. Generate random assignment of participant IDs to conditions
2. Ensure balance: aim for equal allocation (10 per condition)
3. Use blocked randomization if possible (blocks of 2-4)
4. Document the randomization scheme

---

## Session Procedure

### Phase 1: Introduction and Consent (5 minutes)

**Script:**

> "Hello! Thank you for participating in our study today. My name is [Researcher Name], and I'm conducting research on how developers understand software libraries.
> 
> Before we begin, I need to explain the study and obtain your informed consent. This will take about 5 minutes, and you're welcome to ask questions at any point."

**Steps:**
1. Hand participant the informed consent form
2. Read through (or have participant read) the key points:
   - Study purpose
   - What they'll do
   - Voluntary participation
   - Privacy protections
3. Answer any questions
4. If participant agrees, have them sign consent form
5. Provide participant with their copy
6. Assign and record Participant ID

**If participant declines:** Thank them politely and end session. Do not pressure or persuade.

---

### Phase 2: Programming Experience Questionnaire (5 minutes)

**Script:**

> "Great! Now I'd like you to complete a short questionnaire about your programming background. This helps us understand our participant sample. Please answer as accurately as you can. There are no right or wrong answers."

**Steps:**
1. Hand participant the questionnaire
2. Provide pen/pencil
3. Let participant complete independently
4. Collect completed questionnaire
5. Verify Participant ID is recorded

**Note:** Researcher remains available but does not watch participant fill out questionnaire.

---

### Phase 3: Warmup Exercise (5 minutes)

**Script:**

> "Before we start the main task, you'll complete a brief warmup exercise to get familiar with the block diagram format. This is just practice – it won't be scored."

**Steps:**
1. Hand participant warmup exercise sheet
2. Explain the simple email-lib scenario verbally
3. Give participant 2-3 minutes to complete practice diagram
4. Review their attempt together
5. Show the example solution
6. Clarify any confusion about:
   - Placing labels
   - Drawing arrows
   - Solid vs dashed notation

**Key Points to Emphasize:**
- Solid arrows = normal/success flow
- Dashed arrows = error/exception flow
- Use only provided labels
- It's okay to leave boxes empty

**Script for transition:**

> "Any questions before we move to the main task? Remember, in the main task, you can't ask me about the code itself, but you can always ask about the diagram format."

---

### Phase 4: Main Task - Code Reading and Diagram Construction (20 minutes)

#### Step 4a: Distribute Materials

**Script:**

> "Now you'll work with a small JavaScript library called calc-lib. You'll read the source code, then construct a block diagram showing its internal components and how they connect.
>
> Here are your materials:
> - The source code [hand appropriate variant A or B]
> - An instruction sheet explaining the task
> - A block diagram template
> - A sheet of component labels
>
> Please read the instruction sheet first, then begin reading the code. You have approximately 20 minutes total. Work at your own pace – if you finish early, that's fine."

**Steps:**
1. Hand participant the appropriate code variant (check randomization list!)
2. Hand instruction sheet
3. Hand block diagram template
4. Hand label sheet
5. Start timer (or note start time)

#### Step 4b: Monitoring

**Researcher Behavior During Task:**
- Sit at a distance, avoid watching over participant's shoulder
- Allow participant to work independently
- If participant has questions about **format/notation**: answer clearly
- If participant asks about **code interpretation**: politely redirect

**Response to Code Questions:**

> "I can't help you interpret the code itself – I want to see your own understanding. But I'm happy to clarify the task format or diagram notation if needed."

**Time Warnings:**
- At 15 minutes: "You have about 5 minutes remaining."
- At 19 minutes: "Please finish up in the next minute or so."
- At 20 minutes: "Time's up. Please complete your current thought and we'll wrap up."

#### Step 4c: Collection

**Script:**

> "Thank you! I'll collect your materials now."

**Steps:**
1. Collect completed block diagram
2. Collect label sheet
3. Collect code variant
4. Collect instruction sheet
5. Verify Participant ID is on diagram
6. Check completeness (don't evaluate quality yet)

---

### Phase 5: Debrief and Conclusion (2-3 minutes)

**Script:**

> "That's everything! Thank you so much for your participation. Let me tell you a bit more about what we're studying.
>
> [Explain study purpose in more detail if participant is interested]
>
> We're comparing two versions of the same code – one with detailed comments and one without – to see if comments help developers form more accurate mental models. Your diagram will be scored based on how well it matches the actual architecture of the library.
>
> Do you have any questions about the study or what happens next?"

**Steps:**
1. Answer any participant questions
2. Explain when/where results might be published (if asked)
3. Provide contact information if not already given
4. Thank participant warmly

**Optional:** If offering compensation (course credit, small payment), arrange now.

---

### Phase 6: Post-Session Documentation (5 minutes)

Immediately after participant leaves:

**Document the following:**
- [ ] Participant ID
- [ ] Condition (A or B)
- [ ] Session date and time
- [ ] Actual session duration
- [ ] Any deviations from protocol
- [ ] Any unusual events or observations
- [ ] Technical issues (if any)

**Store materials:**
- [ ] File consent form separately (with identifying info)
- [ ] Store questionnaire with Participant ID only
- [ ] Store diagram with Participant ID only
- [ ] Update participant tracking spreadsheet

---

## Quality Control

### During Data Collection

**Check after every 2-4 participants:**
- Are conditions balanced?
- Are materials complete and clear?
- Any recurring questions suggesting unclear instructions?
- Any deviations from protocol?

**If issues arise:**
- Document the issue
- Discuss with co-researcher
- Revise materials if needed (note version changes)
- Consider whether to exclude affected data

### Pilot Study (Before Main Collection)

**Conduct 2-3 pilot sessions to validate:**
1. **Timing:** Can participants complete tasks in 20 minutes?
2. **Clarity:** Are instructions understood without confusion?
3. **Materials:** Are code variants readable and comparable?
4. **Scoring:** Can rubric be applied reliably?

**After pilot:**
- Refine materials based on feedback
- Adjust time limits if needed
- Clarify ambiguous instructions
- Test inter-rater reliability on pilot diagrams

---

## Handling Special Situations

### Participant Wants to Withdraw

**Response:**

> "That's absolutely fine. You can stop at any time. Would you like me to destroy your materials, or are you okay with us using what you've completed so far?"

**Action:**
- Respect their decision completely
- If they request data deletion, destroy materials immediately
- Thank them for their time

### Participant Finishes Very Early (<10 minutes)

**Check:**
- Did they understand the task?
- Is diagram complete (components + arrows)?

**If incomplete:**

> "I notice your diagram looks pretty brief. Did you have a chance to think about the error case flow? You still have time if you'd like to add more detail."

**If they insist they're done:** Accept and proceed.

### Participant Runs Significantly Over Time (>25 minutes)

**Response:**

> "I know this is challenging, but we do need to wrap up soon. Why don't you complete the part you're working on now, and we'll call it there."

**Action:**
- Note actual time spent
- Collect materials
- Consider whether extreme timing suggests task difficulty issues

### Technical Issues (e.g., Materials Printing Error)

**Response:**
- Apologize for the inconvenience
- Decide whether to reschedule or continue with available materials
- Document the issue clearly
- Consider excluding data if materials were significantly compromised

---

## Data Management After Collection

### Immediate Post-Session

1. **Anonymization check:**
   - Remove any handwritten names
   - Ensure only Participant ID is present
   - Separate consent forms (stored with names) from data materials

2. **Digital backup:**
   - Scan all completed diagrams
   - Store scans in secure, encrypted folder
   - Name files: `P001_diagram.pdf`, `P002_diagram.pdf`, etc.

3. **Tracking:**
   - Update participant tracking spreadsheet
   - Mark session as complete
   - Note any issues

### After All Data Collected

1. **Scoring:**
   - Two independent scorers evaluate 20% of diagrams
   - Calculate inter-rater reliability
   - Resolve disagreements
   - Complete scoring of remaining diagrams

2. **Data entry:**
   - Enter scores into analysis spreadsheet
   - Double-check entries
   - Verify no missing data

3. **Storage:**
   - Store physical materials in locked cabinet
   - Backup digital files on university servers
   - Document data provenance

---

## Ethical Considerations

### Privacy Protection

- **Never** link personally identifiable information with research data
- Store consent forms (with signatures) separately from data materials
- Use Participant IDs consistently
- Destroy drafts or intermediate materials containing names

### Respect and Dignity

- Treat all participants with respect regardless of performance
- Never make participants feel inadequate for struggling with tasks
- Thank participants sincerely
- Respond to questions and concerns thoughtfully

### Data Protection (GDPR Compliance)

- Obtain explicit informed consent before data collection
- Provide clear information about data usage
- Honor requests for data deletion (before analysis begins)
- Store data securely for mandated retention period (10 years)
- Make anonymized data publicly available only as specified in consent

---

## Contingency Planning

### Low Recruitment

If <20 participants recruited after reasonable effort:
- Proceed with reduced sample (document limitation)
- Consider lowering target to 16 (8 per condition) as minimum
- Report actual power in results

### Unbalanced Conditions

If randomization yields imbalance (e.g., 7 vs 13):
- Use statistical methods appropriate for unequal n
- Report imbalance in limitations
- Consider whether to recruit additional participants for smaller group

### Protocol Violations

If major protocol violation occurs:
- Document incident thoroughly
- Discuss with co-researcher
- Decide whether to exclude affected data
- Report in methods section

---

## Researcher Training

Before conducting first session, researchers should:

1. **Memorize scripts:** Know what to say at each phase
2. **Practice timing:** Run through protocol multiple times
3. **Role-play:** Practice with colleague as "participant"
4. **Review rubric:** Understand scoring criteria thoroughly
5. **Test materials:** Ensure all materials print correctly and are organized

---

## Contact and Support

**For protocol questions during data collection:**
- Huzefa Ismail Jadliwala: huzefa-ismail.jadliwala@s2023.tu-chemnitz.de
- Karan Suhas Dhanawade: karan-suhas.dhanawade@s2023.tu-chemnitz.de

**For technical issues (repository, materials):**
- Check repository: https://github.com/Huzefa-Jadliwala/empirical-study
- Email researchers with issue description

---

*This protocol is designed to ensure standardized, ethical, and replicable data collection.*