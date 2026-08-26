class Player:
    def __init__(self, name, jersey_number, runs):
        self.name = name
        self.jersey_number = jersey_number
        self.runs = runs

    def get_category(self):
        if self.runs >= 500:
            return "Excellent"
        elif self.runs >= 250:
            return "Good"
        else:
            return "Average"

    def display(self):
        print("Player Name:", self.name)
        print("Jersey Number:", self.jersey_number)
        print("Runs:", self.runs)
        print("Category:", self.get_category())
        print("------------------------")


class Team:
    def __init__(self):
        self.players = []

    def add_player(self, player):
        self.players.append(player)

    def display_players(self):
        print("\nCricket Team Details")
        print("========================")

        for player in self.players:
            player.display()



team = Team()


player1 = Player("Virat", 18, 650)
player2 = Player("Rohit", 45, 400)
player3 = Player("Rahul", 1, 180)
player4 = Player("Hardik", 33, 520)


team.add_player(player1)
team.add_player(player2)
team.add_player(player3)
team.add_player(player4)


team.display_players()