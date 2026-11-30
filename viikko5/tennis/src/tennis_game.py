INCREASE_SCORE = 1
DECISIVE_SCORE = 4

class TennisGame:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.score_player1 = 0
        self.score_player2 = 0

    # Changed functionality to no action in case of incorrect input
    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.score_player1 = self.score_player1 + INCREASE_SCORE
        if player_name == self.player2_name:
            self.score_player2 = self.score_player2 + INCREASE_SCORE

    def get_string_for_even_scores(self):
            score_str = ""

            if self.score_player1 == 0:
                score_str = "Love-All"
            elif self.score_player1 == 1:
                score_str = "Fifteen-All"
            elif self.score_player1 == 2:
                score_str = "Thirty-All"
            else:
                score_str = "Deuce"

            return score_str

    def get_string_for_advantage_or_win(self):
            score_str = ""
            result_difference:int = self.score_player1 - self.score_player2

            if result_difference == 1:
                score_str = f'Advantage {self.player1_name}'
            elif result_difference == -1:
                score_str = f'Advantage {self.player2_name}'
            elif result_difference >= 2:
                score_str = f'Win for {self.player1_name}'
            else:
                score_str = f'Win for {self.player2_name}'

            return score_str

    def get_score(self):
        score_str = ""

        # Tarkastaa tasapelit
        if self.score_player1 == self.score_player2:
            score_str = self.get_string_for_even_scores()

        # Tarkastaa voitot tai melkein voitot (advantage)
        elif self.score_player1 >= DECISIVE_SCORE or self.score_player2 >= DECISIVE_SCORE:
            score_str = self.get_string_for_advantage_or_win()

        # Muut tapaukset, rakentaa merkkijonon kolmesta osasta pisteiden perusteella
        else:
            score_str = (
                self.score_to_string(self.score_player1) 
                + "-" 
                + self.score_to_string(self.score_player2)
            )
        
        return score_str

    def score_to_string(self, temp_score):
        part_str = ""
        if temp_score == 0:
            part_str = "Love"
        elif temp_score == 1:
            part_str = "Fifteen"
        elif temp_score == 2:
            part_str = "Thirty"
        elif temp_score == 3:
            part_str = "Forty"

        return part_str
