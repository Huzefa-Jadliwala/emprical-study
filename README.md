# Measuring Developers' Mental Models of Library Software Systems

## Study Overview

This repository contains all experimental materials for an empirical study investigating how function-level intent comments affect developers' mental models of library-like modules.

**Research Question:** How do function-level intent comments, compared to uncommented code, influence the accuracy of developers' mental models of a library-like module?

## Study Design

- **Type:** Between-subjects controlled experiment
- **Conditions:** 2 (No Comments vs. Intent Comments)
- **Target Sample:** 20 participants (10 per condition)
- **Duration:** ~30 minutes per session
- **Task:** Construct block diagram of internal components and control flows

## Repository Structure

```
empirical-study/
├── README.md                                    # This file
├── code-variants/                               # Source code materials
│   ├── variant-a-no-comments/                   # Condition A
│   └── variant-b-intent-comments/               # Condition B
├── questionnaires/                              # Pre-task questionnaire
├── diagram-materials/                           # Block diagram templates
├── instructions/                                # Participant instructions
├── ground-truth/                                # Reference architecture & scoring
└── documentation/                               # Study protocol
```

## Materials Description

### Code Variants
Two versions of a small JavaScript arithmetic expression evaluator (`calc-lib`):
- **Variant A:** Implementation without function-level intent comments
- **Variant B:** Identical implementation with intent comments describing purpose, inputs, outputs, and error conditions

### Experimental Instruments
- **Programming Experience Questionnaire:** Captures participant background
- **Block Diagram Template:** Fixed layout for externalizing mental models
- **Label Sheet:** 10 component names (7 real + 3 decoys)
- **Instruction Sheet:** Task description and guidelines

### Ground Truth
- **Architecture Diagram:** Reference model with 7 components and flows
- **Scoring Rubric:** Point system for evaluating diagram accuracy

## Using These Materials

### For Replication
1. Print all materials from the respective folders
2. Randomly assign participants to Variant A or B
3. Follow the protocol in `documentation/study-protocol.pdf`
4. Score diagrams using `ground-truth/scoring-rubric.pdf`

### For Review
All materials are provided in ready-to-use PDF format. Source code variants are in JavaScript and can be tested with Node.js.

## Authors

- **Huzefa Ismail Jadliwala** - huzefa-ismail.jadliwala@s2023.tu-chemnitz.de
- **Karan Suhas Dhanawade** - karan-suhas.dhanawade@s2023.tu-chemnitz.de

*MSc. in Web Engineering, TU Chemnitz*

## License

This work is licensed under CC-BY 4.0. You are free to use, share, and adapt these materials with attribution.

## Citation

If you use these materials, please cite:

```
Jadliwala, H. I., & Dhanawade, K. S. (2024). Measuring Developers' Mental 
Models of Library Software Systems: The Effect of Function-Level Intent Comments. 
TU Chemnitz. https://github.com/Huzefa-Jadliwala/empirical-study
```

## Contact

For questions about this study or materials, please contact the authors via email.