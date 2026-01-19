import csv
import statistics

# Read the CSV file
with open('mental_model_study_data.csv', 'r') as f:
    reader = csv.DictReader(f)
    data = list(reader)

# Separate by condition
no_comment = [row for row in data if row['Condition'] == 'No-Comment']
intent_comment = [row for row in data if row['Condition'] == 'Intent-Comment']

# Extract total scores
no_comment_scores = [int(row['TotalScore']) for row in no_comment]
intent_comment_scores = [int(row['TotalScore']) for row in intent_comment]

# Calculate statistics
def calc_stats(scores):
    return {
        'mean': statistics.mean(scores),
        'median': statistics.median(scores),
        'stdev': statistics.stdev(scores),
        'min': min(scores),
        'max': max(scores),
        'q1': statistics.quantiles(scores, n=4)[0],
        'q3': statistics.quantiles(scores, n=4)[2]
    }

nc_stats = calc_stats(no_comment_scores)
ic_stats = calc_stats(intent_comment_scores)

print("=" * 60)
print("ACTUAL STATISTICS FROM YOUR DATA")
print("=" * 60)
print(f"\nNo-Comment Condition (n={len(no_comment)}):")
print(f"  Mean: {nc_stats['mean']:.2f}")
print(f"  Median: {nc_stats['median']:.2f}")
print(f"  SD: {nc_stats['stdev']:.2f}")
print(f"  Range: {nc_stats['min']} - {nc_stats['max']}")
print(f"  Q1: {nc_stats['q1']:.2f}, Q3: {nc_stats['q3']:.2f}")

print(f"\nIntent-Comment Condition (n={len(intent_comment)}):")
print(f"  Mean: {ic_stats['mean']:.2f}")
print(f"  Median: {ic_stats['median']:.2f}")
print(f"  SD: {ic_stats['stdev']:.2f}")
print(f"  Range: {ic_stats['min']} - {ic_stats['max']}")
print(f"  Q1: {ic_stats['q1']:.2f}, Q3: {ic_stats['q3']:.2f}")

improvement = ((ic_stats['mean'] - nc_stats['mean']) / nc_stats['mean']) * 100
print(f"\nImprovement: {improvement:.1f}%")

print("\n" + "=" * 60)
print("LATEX CODE FOR BOXPLOT WITH YOUR ACTUAL DATA:")
print("=" * 60)
print("""
\\begin{figure*}[htbp]
\\centering
\\begin{tikzpicture}
\\begin{axis}[
    boxplot/draw direction=y,
    ylabel={Mental Model Accuracy Score},
    xlabel={Condition},
    xtick={1,2},
    xticklabels={No-Comment, Intent-Comment},
    ymin=4, ymax=13,
    width=12cm,
    height=7cm,
    grid=major,
    grid style={dashed,gray!30},
    boxplot={
        draw position={1},
    }
]

% No-Comment condition boxplot""")
print(f"""\\addplot+[
    boxplot prepared={{
        median={nc_stats['median']:.1f},
        upper quartile={nc_stats['q3']:.1f},
        lower quartile={nc_stats['q1']:.1f},
        upper whisker={nc_stats['max']},
        lower whisker={nc_stats['min']}
    }},
    fill=gray!50,
    draw=black,
] coordinates {{}};

% Intent-Comment condition boxplot""")
print(f"""\\addplot+[
    boxplot prepared={{
        median={ic_stats['median']:.1f},
        upper quartile={ic_stats['q3']:.1f},
        lower quartile={ic_stats['q1']:.1f},
        upper whisker={ic_stats['max']},
        lower whisker={ic_stats['min']},
        draw position=2
    }},
    fill=green!50,
    draw=black,
] coordinates {{}};

\\end{{axis}}
\\end{{tikzpicture}}
\\caption{{Distribution of mental model accuracy scores by condition. Intent-comment condition shows higher median and reduced variability.}}
\\label{{fig:boxplot}}
\\end{{figure*}}
""")

print("\n" + "=" * 60)
print("UPDATE YOUR TABLES WITH THESE VALUES:")
print("=" * 60)
print(f"\nTable 2 (Descriptive Statistics):")
print(f"No-Comment:   Mean (SD) = {nc_stats['mean']:.2f} ({nc_stats['stdev']:.2f})")
print(f"              Median = {nc_stats['median']:.2f}")
print(f"              Range = {nc_stats['min']}--{nc_stats['max']}")
print(f"\nIntent-Comment: Mean (SD) = {ic_stats['mean']:.2f} ({ic_stats['stdev']:.2f})")
print(f"                Median = {ic_stats['median']:.2f}")
print(f"                Range = {ic_stats['min']}--{ic_stats['max']}")

# Component identification rates
print(f"\n\nTable 3 (Component Identification Rates %):")
components = ['InputReader', 'ShapeChecker', 'GroupSolver', 'OperatorChooser', 
              'Compute', 'Printer', 'Logger']
for comp in components:
    nc_rate = sum(1 for row in no_comment if row[comp] == '1') / len(no_comment) * 100
    ic_rate = sum(1 for row in intent_comment if row[comp] == '1') / len(intent_comment) * 100
    comp_name = ''.join([' ' + c if c.isupper() else c for c in comp]).strip()
    print(f"{comp_name:20} {nc_rate:5.0f}%    {ic_rate:5.0f}%")

# Decoy rates
print(f"\n\nTable 4 (Decoy Inclusion Rates %):")
decoys = ['Cache_Decoy', 'NetworkClient_Decoy', 'Auth_Decoy']
for decoy in decoys:
    nc_rate = sum(1 for row in no_comment if row[decoy] == '1') / len(no_comment) * 100
    ic_rate = sum(1 for row in intent_comment if row[decoy] == '1') / len(intent_comment) * 100
    decoy_name = decoy.replace('_Decoy', '').replace('NetworkClient', 'Network Client')
    print(f"{decoy_name:20} {nc_rate:5.0f}%    {ic_rate:5.0f}%")

avg_decoys_nc = statistics.mean([int(row['DecoysIncluded']) for row in no_comment])
avg_decoys_ic = statistics.mean([int(row['DecoysIncluded']) for row in intent_comment])
sd_decoys_nc = statistics.stdev([int(row['DecoysIncluded']) for row in no_comment])
sd_decoys_ic = statistics.stdev([int(row['DecoysIncluded']) for row in intent_comment])
print(f"{'Avg per participant':20} {avg_decoys_nc:.2f} ({sd_decoys_nc:.2f})    {avg_decoys_ic:.2f} ({sd_decoys_ic:.2f})")

# Flow accuracy
print(f"\n\nTable 5 (Flow Accuracy):")
avg_success_nc = statistics.mean([int(row['SuccessFlowCorrect']) for row in no_comment])
avg_success_ic = statistics.mean([int(row['SuccessFlowCorrect']) for row in intent_comment])
avg_error_nc = statistics.mean([int(row['ErrorFlowCorrect']) for row in no_comment])
avg_error_ic = statistics.mean([int(row['ErrorFlowCorrect']) for row in intent_comment])
avg_incorrect_nc = statistics.mean([int(row['IncorrectArrows']) for row in no_comment])
avg_incorrect_ic = statistics.mean([int(row['IncorrectArrows']) for row in intent_comment])

print(f"Success flow:        {avg_success_nc:.2f}      {avg_success_ic:.2f}      (max 6)")
print(f"Error flow:          {avg_error_nc:.2f}      {avg_error_ic:.2f}      (max 3)")
print(f"Incorrect arrows:    {avg_incorrect_nc:.2f}      {avg_incorrect_ic:.2f}")

print("\n" + "=" * 60)