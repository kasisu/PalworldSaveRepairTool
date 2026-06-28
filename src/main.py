from parser.json_loader import JsonLoader
from parser.player_parser import PlayerParser


def main():

    print("Palworld Save Analyzer")

    player = JsonLoader.load(
        "../sample/player.json"
    )

    parser = PlayerParser(player)

    parser.show_root()

    parser.save_to_file()


if __name__ == "__main__":
    main()