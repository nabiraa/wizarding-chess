from fastapi import FastAPI
from pydantic import BaseModel
import chess

app = FastAPI()

board = chess.Board()

# Defineing structure of data
class MoveRequest(BaseModel):
    move: str

@app.get("/")
def read_root():
    return{"status": "Mischief managed", "message": "Wizarding Chess!"}

@app.get("/board")
def board_status():
    return {
        "is_game_over": board.is_game_over(),
        "turn": "White" if board.turn == chess.WHITE else "Black",
        "legal_moves": [move.uci() for move in board.legal_moves],
        "visual": "\n" + str(board)
    }

# Endpoint to make a move
@app.post("/move")
def make_move(request: MoveRequest):
    try:
        # convert string to chess move object
        move = chess.Move.from_uci(request.move)

        # Check if move is legal
        if move in board.legal_moves:
            is_capture = board.is_capture(move) # Check if capture 
            board.push(move)    # Execute move
            return {
                "success": True,
                "message": f"Move {request.move} executes successfully.",
                "is_capture": is_capture,
                "visual": "\n"+ str(board)
            }
        else:
            return{ 
                "success": False,
                "message": "Illegal move! Pieces refuse!"
                # could replace "piece with the names of pieces"
            }
    except Exception as e:
        return {
            "success": False,
            "message": f"Invalid format error: {str(e)}"
        }
