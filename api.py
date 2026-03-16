from fastapi import FastAPI

app = FastAPI()

boards = []

def check_solder(score):
    if score >= 75:
        return "Pass"
    else:
        return "Fail"

@app.get("/boards")
def get_boards():
    return boards

@app.post("/boards")
def add_board(board: dict):
    board["result"] = check_solder(board["solder_score"])
    boards.append(board)
    
    try:
        with open("board_results.txt", "a") as file:
            file.write(f"{board['id']} {board['solder_score']} {board['result']}\n")
    except Exception as e:
        print(f"Error logging board: {e}")
        
    return board