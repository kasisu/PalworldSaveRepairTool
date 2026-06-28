import json
from pathlib import Path


class JsonLoader:

    @staticmethod
    def load(file_path: str):

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"{path} が見つかりません")

        with path.open(
            mode="r",
            encoding="utf-8"
        ) as fp:

            return json.load(fp)