import json


class PlayerParser:

    def __init__(self, data):

        self.data = data

    def show_root(self):

        print("\n===== Root Keys =====")

        for key in self.data.keys():
            print(key)

    def save_to_file(self):

        with open(
            "player_structure.json",
            "w",
            encoding="utf-8"
        ) as fp:

            json.dump(
                self.data,
                fp,
                indent=4,
                ensure_ascii=False
            )

        print("\nplayer_structure.json を出力しました。")