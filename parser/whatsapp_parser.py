import re
import pandas as pd
from dateutil.parser import parse as date_parse

CHAT_PATTERN = re.compile(
    r"^(\d{1,2}/\d{1,2}/\d{2,4}),\s(\d{1,2}:\d{2})\s-\s([^:]+):\s(.*)$"
)

def parse_chat_txt(file) -> pd.DataFrame:
    rows = []

    for raw_line in file:
        line = raw_line.decode("utf-8").strip()

        match = CHAT_PATTERN.match(line)
        if match:
            date_str, time_str, author, text = match.groups()
            dt = date_parse(f"{date_str} {time_str}", dayfirst=True)
            if "<Se editó este mensaje.>" in text:
                text = text.replace("<Se editó este mensaje.>", "")
            rows.append([dt, author, text])

    df = pd.DataFrame(rows, columns=["date", "author", "text"])
    return df
