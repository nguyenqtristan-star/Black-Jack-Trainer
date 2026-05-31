import uuid
from flask import Flask, session, jsonify, request, render_template
from blackjack import BlackjackGame

app = Flask(__name__)
app.secret_key = "bj-trainer-secret-key"

# In-memory game store (fine for single-user local use)
games: dict = {}


def _get_game():
    gid = session.get("gid")
    return games.get(gid)


def _update_stats(stats, results):
    for r in results:
        if r in ("win", "blackjack"):
            stats["w"] += 1
        elif r in ("loss", "bust"):
            stats["l"] += 1
        elif r == "push":
            stats["p"] += 1


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/new-game", methods=["POST"])
def new_game():
    game = BlackjackGame()
    gid = str(uuid.uuid4())
    games[gid] = game
    session["gid"] = gid

    stats = session.get("stats", {"w": 0, "l": 0, "p": 0})
    if game.phase == "result":
        _update_stats(stats, game.results)
        session["stats"] = stats
        game.stats_recorded = True

    resp = game.to_response()
    resp["stats"] = stats
    resp["feedback"] = None
    return jsonify(resp)


@app.route("/api/action", methods=["POST"])
def action():
    game = _get_game()
    if not game:
        return jsonify({"error": "No active game"}), 400

    move = (request.json or {}).get("action", "")
    if move not in ("hit", "stand", "double", "split"):
        return jsonify({"error": "Invalid action"}), 400

    feedback = game.action(move)

    stats = session.get("stats", {"w": 0, "l": 0, "p": 0})
    if game.phase == "result" and not game.stats_recorded:
        _update_stats(stats, game.results)
        session["stats"] = stats
        game.stats_recorded = True

    resp = game.to_response()
    resp["feedback"] = feedback
    resp["stats"] = stats
    return jsonify(resp)


if __name__ == "__main__":
    app.run(debug=True)
