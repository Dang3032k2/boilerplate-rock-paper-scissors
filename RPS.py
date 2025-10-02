def player(prev_play, opponent_history=[]):
    # Record opponent's last move
    if prev_play:
        opponent_history.append(prev_play)

    # Default move
    guess = "R"

    if opponent_history:
        # Count frequency of opponent's moves
        counts = {"R": 0, "P": 0, "S": 0}
        for move in opponent_history:
            counts[move] += 1

        # Predict opponent's next move as their most frequent move
        predicted = max(counts, key=counts.get)

        # Play the move that beats the predicted move
        if predicted == "R":
            guess = "P"
        elif predicted == "P":
            guess = "S"
        elif predicted == "S":
            guess = "R"

    return guess
