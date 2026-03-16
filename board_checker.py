boards = [
    {"id": "PCB-001", "solder_score": 90},
    {"id": "PCB-002", "solder_score": 62},
    {"id": "PCB-003", "solder_score": 78},
]

def check_solder(score):
    if score >= 75:
        return "Pass"
    else:
        return "Fail"

with open("board_results.txt", "w") as file:
    for board in boards:
        result = check_solder(board["solder_score"])
        file.write(f"{board['id']} {board['solder_score']} {result}\n")

with open("board_results.txt", "r") as file:
    contents = file.read()
    print(contents)