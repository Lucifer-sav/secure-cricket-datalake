import os
import json
import csv
import random

BASE_DIR = "/Users/vinayam/.gemini/antigravity/scratch/secure-cricket-statistics-data-lake/data"
RAW_DIR = os.path.join(BASE_DIR, "raw_matches")
SCORECARDS_DIR = os.path.join(BASE_DIR, "scorecards")
REPORTS_DIR = os.path.join(BASE_DIR, "curated_reports")

os.makedirs(RAW_DIR, exist_ok=True)
os.makedirs(SCORECARDS_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)

# 1. Generate IND vs AUS T20 2026 Ball by Ball CSV
ind_batters = ["Rohit Sharma", "Virat Kohli", "Suryakumar Yadav", "Hardik Pandya", "Rishabh Pant", "Axar Patel", "Ravindra Jadeja"]
aus_bowlers = ["Mitchell Starc", "Pat Cummins", "Josh Hazlewood", "Adam Zampa", "Glenn Maxwell"]

ball_by_ball_rows = [
    ["match_id", "inning", "over", "ball", "batter", "bowler", "non_striker", "batter_runs", "extra_runs", "total_runs", "is_wicket", "dismissal_type", "player_dismissed"]
]

match_id = "CRIC-T20-2026-001"
cumulative_runs = 0
wickets = 0

# Simulate 20 overs (120 legal deliveries)
for over in range(1, 21):
    bowler = aus_bowlers[(over - 1) % len(aus_bowlers)]
    for ball in range(1, 7):
        batter = ind_batters[min(wickets, len(ind_batters) - 1)]
        non_striker = ind_batters[min(wickets + 1, len(ind_batters) - 1)]
        
        # Weighted outcomes
        r = random.random()
        if r < 0.35:
            b_runs, e_runs, is_w = 0, 0, 0
        elif r < 0.65:
            b_runs, e_runs, is_w = 1, 0, 0
        elif r < 0.78:
            b_runs, e_runs, is_w = 2, 0, 0
        elif r < 0.88:
            b_runs, e_runs, is_w = 4, 0, 0
        elif r < 0.95:
            b_runs, e_runs, is_w = 6, 0, 0
        else:
            b_runs, e_runs, is_w = 0, 0, 1
            
        tot = b_runs + e_runs
        dismissal = "caught" if is_w else ""
        dismissed = batter if is_w else ""
        
        if is_w and wickets < len(ind_batters) - 1:
            wickets += 1
            
        ball_by_ball_rows.append([
            match_id, 1, over, ball, batter, bowler, non_striker, b_runs, e_runs, tot, is_w, dismissal, dismissed
        ])

csv_path = os.path.join(RAW_DIR, "IND_vs_AUS_T20_2026_ball_by_ball.csv")
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(ball_by_ball_rows)

# 2. Generate CSK vs MI IPL 2026 Ball by Ball CSV
csk_batters = ["Ruturaj Gaikwad", "Devon Conway", "Shivam Dube", "MS Dhoni", "Ravindra Jadeja", "Moeen Ali"]
mi_bowlers = ["Jasprit Bumrah", "Gerald Coetzee", "Piyush Chawla", "Hardik Pandya", "Nuwan Thushara"]

csk_mi_rows = [
    ["match_id", "inning", "over", "ball", "batter", "bowler", "non_striker", "batter_runs", "extra_runs", "total_runs", "is_wicket", "dismissal_type", "player_dismissed"]
]
match_id_2 = "IPL-2026-FINAL-001"
wickets = 0
for over in range(1, 21):
    bowler = mi_bowlers[(over - 1) % len(mi_bowlers)]
    for ball in range(1, 7):
        batter = csk_batters[min(wickets, len(csk_batters) - 1)]
        non_striker = csk_batters[min(wickets + 1, len(csk_batters) - 1)]
        r = random.random()
        b_runs = random.choice([0, 1, 2, 4, 6]) if r > 0.1 else 0
        is_w = 1 if r < 0.08 and wickets < len(csk_batters) - 1 else 0
        if is_w: wickets += 1
        csk_mi_rows.append([match_id_2, 1, over, ball, batter, bowler, non_striker, b_runs, 0, b_runs, is_w, "bowled" if is_w else "", batter if is_w else ""])

with open(os.path.join(RAW_DIR, "IPL_Final_CSK_vs_MI_2026_ball_by_ball.csv"), "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerows(csk_mi_rows)

# 3. Generate Scorecards JSON
scorecards = {
    "CRIC-T20-2026-001": {
        "match_id": "CRIC-T20-2026-001",
        "title": "ICC T20 World Cup Super 8: India vs Australia",
        "venue": "Melbourne Cricket Ground, Melbourne",
        "date": "2026-10-18",
        "format": "T20 International",
        "toss": "Australia won the toss and elected to field",
        "winner": "India won by 24 runs",
        "player_of_match": "Virat Kohli (76 off 48 balls)",
        "first_innings": {
            "team": "India",
            "total_score": "194/5",
            "overs": "20.0",
            "run_rate": 9.70,
            "batting": [
                {"player": "Rohit Sharma (c)", "dismissal": "c Maxwell b Starc", "runs": 38, "balls": 21, "fours": 4, "sixes": 2, "strike_rate": 180.95},
                {"player": "Virat Kohli", "dismissal": "c Warner b Cummins", "runs": 76, "balls": 48, "fours": 7, "sixes": 3, "strike_rate": 158.33},
                {"player": "Suryakumar Yadav", "dismissal": "c & b Zampa", "runs": 44, "balls": 24, "fours": 5, "sixes": 2, "strike_rate": 183.33},
                {"player": "Hardik Pandya", "dismissal": "not out", "runs": 22, "balls": 15, "fours": 2, "sixes": 1, "strike_rate": 146.67},
                {"player": "Rishabh Pant (wk)", "dismissal": "run out (Hazlewood)", "runs": 10, "balls": 9, "fours": 1, "sixes": 0, "strike_rate": 111.11},
                {"player": "Axar Patel", "dismissal": "not out", "runs": 4, "balls": 3, "fours": 0, "sixes": 0, "strike_rate": 133.33}
            ],
            "bowling": [
                {"player": "Mitchell Starc", "overs": 4.0, "maidens": 0, "runs": 42, "wickets": 1, "economy": 10.50},
                {"player": "Pat Cummins (c)", "overs": 4.0, "maidens": 0, "runs": 36, "wickets": 1, "economy": 9.00},
                {"player": "Josh Hazlewood", "overs": 4.0, "maidens": 0, "runs": 32, "wickets": 0, "economy": 8.00},
                {"player": "Adam Zampa", "overs": 4.0, "maidens": 0, "runs": 38, "wickets": 1, "economy": 9.50},
                {"player": "Glenn Maxwell", "overs": 4.0, "maidens": 0, "runs": 46, "wickets": 0, "economy": 11.50}
            ]
        },
        "second_innings": {
            "team": "Australia",
            "total_score": "170/8",
            "overs": "20.0",
            "run_rate": 8.50,
            "batting": [
                {"player": "Travis Head", "dismissal": "c Jadeja b Bumrah", "runs": 54, "balls": 34, "fours": 6, "sixes": 2, "strike_rate": 158.82},
                {"player": "David Warner", "dismissal": "b Arshdeep", "runs": 18, "balls": 14, "fours": 2, "sixes": 1, "strike_rate": 128.57},
                {"player": "Mitchell Marsh", "dismissal": "c Pant b Kuldeep", "runs": 28, "balls": 20, "fours": 3, "sixes": 1, "strike_rate": 140.00},
                {"player": "Glenn Maxwell", "dismissal": "c Kohli b Bumrah", "runs": 20, "balls": 16, "fours": 1, "sixes": 1, "strike_rate": 125.00},
                {"player": "Marcus Stoinis", "dismissal": "b Axar", "runs": 12, "balls": 10, "fours": 1, "sixes": 0, "strike_rate": 120.00},
                {"player": "Tim David", "dismissal": "c Pandya b Bumrah", "runs": 15, "balls": 11, "fours": 1, "sixes": 1, "strike_rate": 136.36},
                {"player": "Pat Cummins", "dismissal": "run out (Jadeja)", "runs": 9, "balls": 8, "fours": 0, "sixes": 0, "strike_rate": 112.50},
                {"player": "Mitchell Starc", "dismissal": "not out", "runs": 8, "balls": 5, "fours": 1, "sixes": 0, "strike_rate": 160.00},
                {"player": "Adam Zampa", "dismissal": "not out", "runs": 1, "balls": 2, "fours": 0, "sixes": 0, "strike_rate": 50.00}
            ],
            "bowling": [
                {"player": "Jasprit Bumrah", "overs": 4.0, "maidens": 1, "runs": 21, "wickets": 3, "economy": 5.25},
                {"player": "Arshdeep Singh", "overs": 4.0, "maidens": 0, "runs": 35, "wickets": 1, "economy": 8.75},
                {"player": "Kuldeep Yadav", "overs": 4.0, "maidens": 0, "runs": 34, "wickets": 1, "economy": 8.50},
                {"player": "Axar Patel", "overs": 4.0, "maidens": 0, "runs": 38, "wickets": 1, "economy": 9.50},
                {"player": "Hardik Pandya", "overs": 4.0, "maidens": 0, "runs": 42, "wickets": 0, "economy": 10.50}
            ]
        }
    },
    "IPL-2026-FINAL-001": {
        "match_id": "IPL-2026-FINAL-001",
        "title": "IPL 2026 Grand Final: CSK vs MI",
        "venue": "Wankhede Stadium, Mumbai",
        "date": "2026-05-28",
        "format": "T20 Domestic League",
        "toss": "CSK won the toss and elected to bat",
        "winner": "CSK won by 12 runs",
        "player_of_match": "Ruturaj Gaikwad (82 off 52 balls)",
        "first_innings": {
            "team": "Chennai Super Kings",
            "total_score": "188/4",
            "overs": "20.0",
            "run_rate": 9.40,
            "batting": [
                {"player": "Ruturaj Gaikwad (c)", "dismissal": "c Kishan b Bumrah", "runs": 82, "balls": 52, "fours": 8, "sixes": 4, "strike_rate": 157.69},
                {"player": "Devon Conway", "dismissal": "b Coetzee", "runs": 34, "balls": 26, "fours": 4, "sixes": 1, "strike_rate": 130.77},
                {"player": "Shivam Dube", "dismissal": "c David b Chawla", "runs": 41, "balls": 22, "fours": 2, "sixes": 4, "strike_rate": 186.36},
                {"player": "MS Dhoni (wk)", "dismissal": "not out", "runs": 20, "balls": 11, "fours": 2, "sixes": 1, "strike_rate": 181.82},
                {"player": "Ravindra Jadeja", "dismissal": "not out", "runs": 7, "balls": 5, "fours": 0, "sixes": 0, "strike_rate": 140.00}
            ],
            "bowling": [
                {"player": "Jasprit Bumrah", "overs": 4.0, "maidens": 0, "runs": 24, "wickets": 1, "economy": 6.00},
                {"player": "Gerald Coetzee", "overs": 4.0, "maidens": 0, "runs": 41, "wickets": 1, "economy": 10.25},
                {"player": "Piyush Chawla", "overs": 4.0, "maidens": 0, "runs": 36, "wickets": 1, "economy": 9.00},
                {"player": "Hardik Pandya (c)", "overs": 4.0, "maidens": 0, "runs": 44, "wickets": 0, "economy": 11.00},
                {"player": "Nuwan Thushara", "overs": 4.0, "maidens": 0, "runs": 43, "wickets": 0, "economy": 10.75}
            ]
        },
        "second_innings": {
            "team": "Mumbai Indians",
            "total_score": "176/7",
            "overs": "20.0",
            "run_rate": 8.80,
            "batting": [
                {"player": "Rohit Sharma", "dismissal": "c Dhoni b Deepak Chahar", "runs": 45, "balls": 29, "fours": 5, "sixes": 2, "strike_rate": 155.17},
                {"player": "Ishan Kishan (wk)", "dismissal": "c Dube b Pathirana", "runs": 28, "balls": 18, "fours": 3, "sixes": 1, "strike_rate": 155.56},
                {"player": "Suryakumar Yadav", "dismissal": "b Jadeja", "runs": 52, "balls": 33, "fours": 5, "sixes": 3, "strike_rate": 157.58},
                {"player": "Hardik Pandya (c)", "dismissal": "c Gaikwad b Pathirana", "runs": 16, "balls": 14, "fours": 1, "sixes": 1, "strike_rate": 114.29},
                {"player": "Tim David", "dismissal": "b Pathirana", "runs": 14, "balls": 12, "fours": 1, "sixes": 0, "strike_rate": 116.67},
                {"player": "Tilak Varma", "dismissal": "not out", "runs": 12, "balls": 8, "fours": 1, "sixes": 0, "strike_rate": 150.00},
                {"player": "Romario Shepherd", "dismissal": "run out (Jadeja)", "runs": 5, "balls": 4, "fours": 0, "sixes": 0, "strike_rate": 125.00},
                {"player": "Gerald Coetzee", "dismissal": "not out", "runs": 2, "balls": 2, "fours": 0, "sixes": 0, "strike_rate": 100.00}
            ],
            "bowling": [
                {"player": "Matheesha Pathirana", "overs": 4.0, "maidens": 0, "runs": 28, "wickets": 3, "economy": 7.00},
                {"player": "Deepak Chahar", "overs": 4.0, "maidens": 0, "runs": 38, "wickets": 1, "economy": 9.50},
                {"player": "Ravindra Jadeja", "overs": 4.0, "maidens": 0, "runs": 32, "wickets": 1, "economy": 8.00},
                {"player": "Maheesh Theekshana", "overs": 4.0, "maidens": 0, "runs": 35, "wickets": 0, "economy": 8.75},
                {"player": "Tushar Deshpande", "overs": 4.0, "maidens": 0, "runs": 43, "wickets": 0, "economy": 10.75}
            ]
        }
    }
}

for mid, data in scorecards.items():
    with open(os.path.join(SCORECARDS_DIR, f"{mid}_scorecard.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

# 4. Generate Curated Analytics Reports
curated_reports = [
    {
        "filename": "T20_Powerplay_Strike_Rate_Analysis_2026.csv",
        "rows": [
            ["player", "team", "powerplay_innings", "balls_faced", "runs_scored", "powerplay_strike_rate", "boundary_percentage", "dismissal_rate"],
            ["Travis Head", "Australia", 14, 210, 368, 175.24, 68.4, 0.21],
            ["Rohit Sharma", "India", 16, 235, 395, 168.08, 64.2, 0.25],
            ["Ruturaj Gaikwad", "CSK", 15, 240, 372, 155.00, 58.6, 0.18],
            ["Phil Salt", "England", 12, 180, 310, 172.22, 66.8, 0.28],
            ["Virat Kohli", "India", 14, 215, 325, 151.16, 52.0, 0.14]
        ]
    },
    {
        "filename": "Death_Overs_Bowling_Economy_Report_2026.csv",
        "rows": [
            ["bowler", "team", "overs_bowled_16_20", "runs_conceded", "wickets_taken", "dot_ball_percent", "death_economy_rate"],
            ["Jasprit Bumrah", "India / MI", 24.0, 154, 18, 52.8, 6.42],
            ["Matheesha Pathirana", "CSK", 20.0, 162, 15, 48.3, 8.10],
            ["Arshdeep Singh", "India", 18.0, 168, 11, 41.6, 9.33],
            ["Pat Cummins", "Australia", 16.0, 158, 8, 38.5, 9.88],
            ["Mitchell Starc", "Australia", 15.0, 165, 9, 36.2, 11.00]
        ]
    }
]

for rep in curated_reports:
    with open(os.path.join(REPORTS_DIR, rep["filename"]), "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(rep["rows"])

print("Successfully generated cricket datasets, scorecards, and curated reports!")
