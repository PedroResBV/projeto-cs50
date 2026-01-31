import csv
import re
from datetime import date
from datetime import datetime
from time import strftime
import os

file_name = "players.csv"
RANKING_CONFIG = {
    "height": {
        "column": "height",
        "title": "Height",
        "cast": float,
        "fmt": ".2f",
        "suffix": "m",
    },
    "weight": {
        "column": "weight",
        "title": "Weight",
        "cast": float,
        "fmt": ".1f",
        "suffix": "kg",
    },
    "wins": {
        "column": "wins",
        "title": "Wins",
        "cast": int,
        "fmt": "d",
        "suffix": "",
    },
    "prize_usd": {
        "column": "prize_usd",
        "title": "Prize Money in USD",
        "cast": float,
        "fmt": ",.2f",
        "suffix": "",
    },
    "tournaments_played": {

        "column" : "tournaments_played",
        "title" : "Tournaments Played",
        "cast" : int,
        "suffix" : "",
        "fmt" : "d"}}
HEADER = [
        "player_id",
        "name",
        "height",
        "weight",
        "birthday",
        "hometown",
        "tournaments_played",
        "wins",
        "prize_usd",
    ]


def check_file(show_message=True):

    ok = os.path.isfile(file_name) and os.path.getsize(file_name) > 0
    if ok:
        with open(file_name, mode="r", newline="") as file:
            reader = csv.DictReader(file)
            rows = list(reader)
            if len(rows) == 0:
                ok = False
    if not ok and show_message:
        print("No players in the database.")
    return ok


class Player:
    def __init__(
        self,
        player_id=None,
        name=None,
        height=None,
        weight=None,
        birthday=None,
        hometown=None,
        tournaments_played=None,
        wins=None,
        prize=None,
    ):
        self.player_id = player_id
        self.name = name
        self.height = height
        self.weight = weight
        self.birthday = birthday
        self.hometown = hometown
        self.tournaments_played = tournaments_played
        self.wins = wins
        self.prize = prize

    def __str__(self):
        return f"""
----------------------------------------
Player successfully added to the database!
ID: #{self.player_id}
Full Name: {self.name}
Age: {calculate_age(self.birthday)}y
Height: {self.height:.2f}m
Weight: {self.weight:.1f}kg
Birthday: {self.birthday}
Hometown: {self.hometown}
Tournaments Played: {self.tournaments_played}
Tournaments Wons: {self.wins}
Prize Money in USD: {self.prize:,.2f}
----------------------------------------
{return_time()}
        """


class PlayerData:

    def __init__(self):

        self.player = Player()

    def set_name(self, name):

        if not name.strip():
            raise ValueError("Missing Name")
        self.player.name = name.strip().title()
        return self

    def set_birthday(self, birthday):

        parsed_birthday = parse_birthday(birthday.strip())
        self.player.birthday = parsed_birthday
        return self


    def set_height(self, height):

        parsed_height = parse_height(height)
        self.player.height = parsed_height
        return self

    def set_weight(self, weight):

        parsed_weight = parse_weight(weight)
        self.player.weight = parsed_weight
        return self

    def set_hometown(self, hometown):

        if not hometown.strip():
            raise ValueError("Missing City")
        self.player.hometown = hometown.strip()
        return self

    def set_tournaments_played(self, tournaments_played):

        parsed_tournaments_played = parse_tournaments_played(tournaments_played)
        self.player.tournaments_played = parsed_tournaments_played
        return self

    def set_wins(self, wins):

        parsed_wins = parse_wins(wins, self.player.tournaments_played)
        self.player.wins = parsed_wins
        return self

    def set_prize(self, prize):

        parsed_prize = parse_prize(prize)
        self.player.prize = parsed_prize
        return self

    def data(self):
        return self.player


def asker(data, function):
    while True:
        try:
            answer = input(f"{data}: ")
            function(answer)
            break
        except ValueError as erro:
            print(erro)


def parse_height(height):

    pattern = r"^\s*(?P<height>\d+\.?\d*)\s*(m|meters?)?\s*$"
    match = re.search(pattern, height, re.IGNORECASE)
    if not match:
        raise ValueError("Height format must be X.XXm | X.XX meters or Numbers Only.")
    height = float(match.group("height"))
    if height < 0.5 or height > 2.50:
        raise ValueError("Minimum Height: 0.5m.")
    return height

def parse_weight(weight):

    pattern = r"^\s*(?P<weight>\d+\.?\d*)\s*(kg)?\s*$"
    match = re.search(pattern, weight, re.IGNORECASE)
    if not match:
        raise ValueError("Weight format must be XXkg or Numbers Only.")
    try:
        weight = float(match.group("weight"))
    except ValueError:
        raise ValueError("Weight format must be XXkg or Numbers Only.")
    if weight < 20 or weight > 350:
        raise ValueError("Minimum Weight: 20kg.")
    return weight

def parse_birthday(birthday):

    try:
        parsed_birthday = date.fromisoformat(birthday)
    except ValueError:
        raise ValueError("Birthday must be in YYYY-MM-DD format.")
    if parsed_birthday > datetime.now().date():
        raise ValueError("Birthday can't be a future date.")
    age = calculate_age(parsed_birthday)
    if age < 16:
        raise ValueError("Minimum age: 16.")
    return parsed_birthday

def parse_tournaments_played(tournaments):

    try:
        tournaments = int(tournaments)
    except ValueError:
        raise ValueError("Invalid Tournaments Played - Use numbers only.")
    if tournaments < 0:
        raise ValueError("Invalid Number of Tournaments Played.")
    return tournaments


def parse_wins(wins,played):

    try:
        wins = int(wins)
    except ValueError:
        raise ValueError("Invalid Number of Tournaments Wins - Use numbers only.")
    if wins < 0:
        raise ValueError("Number of Tournaments Wins can't be Negative.")
    if wins > played:
        raise ValueError("Tournament wins can't be higher than tournaments played.")
    return wins

def parse_prize(prize):

    prize = prize.strip().replace("$", "").replace(",", "")

    if not prize or prize.count(".") > 1:
        raise ValueError("Invalid Prize Money.")

    if "." in prize:
        dollars, cents = prize.split(".", 1)
        if dollars == "" or cents == "":
            raise ValueError("Invalid Prize Money.")

        if len(cents) > 2 or not cents.isdigit():
            raise ValueError("Invalid Prize Money.")

    try:
        value = float(prize)
    except ValueError:
        raise ValueError("Invalid Prize Money.")
    if value < 0:
        raise ValueError("Invalid Prize Money.")
    return value

def calculate_age(birthday):

    if isinstance(birthday,str):
        birthday = date.fromisoformat(birthday)
    today = date.today()
    age = (today.year - birthday.year)
    if today.month < birthday.month or (today.month == birthday.month and today.day < birthday.day):
        age -= 1
    return age

def return_time():

    return f"Player added to the database on {date.today()} at {strftime('%H:%M')}."


# Usage

def get_player():
    player_data = PlayerData()
    asker("Full Name", player_data.set_name)
    asker("Birthday(ex:YYYY-MM-DD)", player_data.set_birthday)
    asker("Height(ex: 1.82m)", player_data.set_height)
    asker("Weight(ex: 82kg)", player_data.set_weight)
    asker("Hometown", player_data.set_hometown)
    asker("Tournaments Played", player_data.set_tournaments_played)
    asker("Tournaments Wins", player_data.set_wins)
    asker("Prize Money Earned in USD", player_data.set_prize)
    player = player_data.data()
    return player


def save_player(player):

    file_exist = check_file(show_message=False)

    player.player_id = get_next_id()

    with open(file_name, mode="a", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=HEADER)
        if not file_exist:
            writer.writeheader()
        writer.writerow(
            {
                "player_id": player.player_id,
                "name": player.name,
                "height": player.height,
                "weight": player.weight,
                "birthday": player.birthday.isoformat(),
                "hometown": player.hometown,
                "tournaments_played": player.tournaments_played,
                "wins": player.wins,
                "prize_usd": player.prize,
            }
        )

def get_next_id():

    file_exist = check_file(show_message=False)

    if not file_exist:
        return 1

    else:
        with open(file_name, mode="r", newline="") as file:
            reader = csv.DictReader(file)
            max_id = 0
            for row in reader:
                max_id = max(max_id, int(row["player_id"]))
            return max_id + 1




def show_players():


    if not check_file():
        return


    with open(file_name, mode="r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            check_data = True
            value = str()
            for value in row.values():
                if value.strip() == "":
                    print(f"""
----------------------------------------
Player #{row['player_id']} with Invalid DATA
----------------------------------------
""")
                    check_data = False
                    break
            if check_data:
                try:
                    print(
                    f"""
----------------------------------------
Id: {row['player_id']} || Full Name: {row['name']} || Age: {calculate_age(row['birthday'])}y || Height: {float(row['height']):.2f}m || Weight: {float(row['weight']):.1f}kg
Birthday: {row['birthday']} || Hometown: {row['hometown']}
Tournaments Played: {row['tournaments_played']} || Tournaments Wons: {row['wins']} || Prize Money in USD: {float(row['prize_usd']):,.2f}
----------------------------------------
"""
                )
                except ValueError:
                    print(f"Player Id: #{row['player_id']} with Invalid DATA.")


def rankings():

    while True:
        print(
            """
----------------------------------------
Rankings Menu:
1- Height
2- Weight
3- Tournaments Played
4- Tournaments Wins
5- Prize Money in USD
6- Exit to Main Menu
----------------------------------------
    """
        )

        answer = input("Choose Option: ").strip()
        match answer:

            case "1":
                show_ranking("height")

            case "2":
                show_ranking("weight")

            case "3":
                show_ranking("tournaments_played")

            case "4":
                show_ranking("wins")

            case "5":
                show_ranking("prize_usd")

            case "6":
                return

            case _:
                print("Invalid Option")


def show_ranking(option):


    if not check_file():
        return

    with open(file_name, mode="r", newline="") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
        if len(rows) == 0:
            print("No players in the database.")
            return


    config = RANKING_CONFIG.get(option)
    if not config:
        print("Invalid Option")
        return
    column = config["column"]
    cast = config["cast"]
    fmt = config["fmt"]
    suffix = config["suffix"]
    title = config["title"]

    print(f"Ranking by {title}:")



    try:
        rows_sorted = sorted(rows, key=lambda player: cast(player[column]), reverse=True)
        for player in rows_sorted:
            value = cast(player[column])
            print(
            f"Player Id: #{player['player_id']} || Full Name: {player['name']} || "
            f"{title}: {format(value,fmt)}{suffix}"
        )
    except ValueError:
        print("Ranking contains invalid data" )
        return
    except KeyError:
        print("Missing Column in File.")


def delete_player():

    if not check_file():
            return

    while True:


        try:
            id_select = input(
            """
----------------------------------------
Input Valid ID or 0 to exit to Main Menu: """)

            if id_select == "0":
                return

            if not id_select.isdigit():
                raise ValueError("Numbers only.")




            with open(file_name, mode="r", newline="") as file:
                reader = csv.DictReader(file)
                rows = list(reader)
                for row in rows:
                    if id_select == row["player_id"]:
                        answer = input(f"""
Player: {row['name']}
Press 'y' to confirm? """)
                        if answer == "y":
                            print("Player Deleted.")
                            new_rows = [row for row in rows if row["player_id"] != id_select ]
                            new_file(new_rows)
                            return
                        else:
                            print("Canceled.")
                            break
                else:
                    print("No player with selected ID.")

        except ValueError as error:
            print(error)
            continue


def new_file(rows):


    with open(file_name, mode="w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=HEADER)
        writer.writeheader()
        for row in rows:
            writer.writerow(row)

    return














def menu():

    while True:
        print(
            """
----------------------------------------
Menu:
1- Add Player to database
2- Rankings
3- Show All Players
4- Delete Player
5- Exit
----------------------------------------
    """
        )

        answer = input("Choose Option: ").strip()
        match answer:

            case "1":
                player = get_player()
                save_player(player)
                print(player)

            case "2":
                rankings()

            case "3":
                show_players()

            case "4":
                delete_player()

            case "5":
                print("""
----------------------------------------
Thank You For Using VBDB.
                    by Pedro Resende.
----------------------------------------
""")
                break

            case _:
                print("Invalid Option.")



def main():

    menu()


if __name__ == "__main__":
    main()
