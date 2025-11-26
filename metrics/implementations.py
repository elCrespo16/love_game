from collections import Counter

import emoji
from metrics.base import Metric
from metrics.registry import MetricRegistry

SPANISH_STOPWORDS = {
    "el","la","los","las","de","que","y","a","en","un","una",
    "por","con","no","se","su","tu","te","lo","es","si","pero",
    "me","mi","yo","ya","muy","al","como","le", "o", "multimedia",
    "omitido", "para","del","más","sus","sin","sobre","este", "jajaja",
    "vale", "que", "vale", "qué", "voy", "está", "estoy", "todo", "cuando",
    "estás", "tengo", "ir", "sí", "hay", "nos", "nosotros", "nuestra", "nuestras",
    "mor", "hoy", "también", "sii"
}


@MetricRegistry.register
class TotalMessages(Metric):
    name = "Total Messages"

    def calculate(self):
        self.result = len(self.df)


@MetricRegistry.register
class MessagesPerDay(Metric):
    name = "Messages per Day"
    question_type = 'number'

    def calculate(self):
        days = (self.df["date"].max() - self.df["date"].min()).days + 1
        self.result = len(self.df) / days if days > 0 else len(self.df)
        self.result = round(self.result)

    def __str__(self):
        return f" {self.result} msgs/day"

@MetricRegistry.register
class MessagesPerPersonPerDay(Metric):
    name = "Messages per Person per Day"
    question_type = 'comparison'

    def calculate(self):
        days = (self.df["date"].max() - self.df["date"].min()).days + 1
        counts = self.df["author"].value_counts().to_dict()
        self.result = {author: round(count / days) if days > 0 else count for author, count in counts.items()}

    def __str__(self):
        format_output = [f"{key}: {value} msgs/day" for key, value in self.result.items()]
        return f" {', '.join(format_output)}"


@MetricRegistry.register
class MessagesPerPerson(Metric):
    name = "Messages per Person"

    def calculate(self):
        self.result = self.df["author"].value_counts().to_dict()

    def __str__(self):
        format_output = [f"{key}: {value} msgs" for key, value in self.result.items()]
        return f"{', '.join(format_output)}"


@MetricRegistry.register
class MostUsedWords(Metric):
    name = "Top 10 Words"

    def calculate(self):
        words = []
        for text in self.df["text"]:
            for w in text.lower().split():
                w = "".join(c for c in w if c.isalpha())
                if w and w not in SPANISH_STOPWORDS:
                    words.append(w)

        counter = Counter(words)
        self.result = counter.most_common(10)

    def __str__(self):
        format_output = [f"{word}: {count}" for word, count in self.result]
        return f" {', '.join(format_output)}"


@MetricRegistry.register
class FirstTeAmo(Metric):
    name = "First 'te amo'"
    question_type = 'date'

    def calculate(self):
        df = self.df[self.df["text"].str.lower().str.contains("te amo ")]
        if df.empty:
            self.result = "No 'te amo' found"
        else:
            self.result = df.iloc[0]["date"].strftime("%d %b %Y")



@MetricRegistry.register
class CountTeAmoTeQuiero(Metric):
    name = "Total 'te amo' + 'te quiero'"

    def calculate(self):
        t_amo = self.df["text"].str.lower().str.count("te amo").sum()
        t_q = self.df["text"].str.lower().str.count("te quiero").sum()
        self.result = {"te_amo": t_amo, "te_quiero": t_q}

    def __str__(self):
        return f" te amo = {int(self.result['te_amo'])}, te quiero = {int(self.result['te_quiero'])}"

@MetricRegistry.register
class CountBuenosDias(Metric):
    name = "Count of 'Buenos Días'"

    def calculate(self):
        # Contar todas las apariciones de "buenos días" ignorando mayúsculas
        self.result = self.df["text"].str.lower().str.count("buenos días").sum()


@MetricRegistry.register
class CountBonanitDias(Metric):
    name = "Count of 'Bonanit'"

    def calculate(self):
        # Contar todas las apariciones de "buenos días" ignorando mayúsculas
        self.result = self.df["text"].str.lower().str.count("bonanit").sum()
        self.result += self.df["text"].str.lower().str.count("bona nit").sum()
        self.result += self.df["text"].str.lower().str.count("bonaniiit").sum()

@MetricRegistry.register
class MostUsedEmoji(Metric):
    name = "Most Used Emoji"

    def calculate(self):
        # Concatenar todos los textos
        all_text = " ".join(self.df["text"].astype(str))

        # Extraer todos los emojis usando emoji.emoji_list
        emojis_list = [e['emoji'] for e in emoji.emoji_list(all_text)]

        # Contar frecuencia
        counter = Counter(emojis_list)

        # Guardar el más común
        if counter:
            most_common = counter.most_common(10)  # Top 10 emojis
            self.result = most_common
        else:
            self.result = []

    def __str__(self):
        return f" {', '.join([f'{emoji} {count}' for emoji, count in self.result])}"

@MetricRegistry.register
class MultimediaCount(Metric):
    name = "Multimedia Messages"

    def calculate(self):
        # Contar todos los mensajes que no son "<Multimedia omitido>" → multimedia real
        # O si quieres solo contar los "<Multimedia omitido>" como multimedia
        # Aquí asumimos que esos mensajes son los multimedia
        self.result = self.df[self.df["text"] == "<Multimedia omitido>"].shape[0]

@MetricRegistry.register
class MultimediaPerPerson(Metric):
    name = "Multimedia Messages per Person"
    question_type = 'comparison'

    def calculate(self):
        # Contar por persona
        df_multi = self.df[self.df["text"] == "<Multimedia omitido>"]
        self.result = df_multi["author"].value_counts().to_dict()

    def __str__(self):
        format_output = [f"{key}: {value} msgs" for key, value in self.result.items()]
        return f" {', '.join(format_output)}"


