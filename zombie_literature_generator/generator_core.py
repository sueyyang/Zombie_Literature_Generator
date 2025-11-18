import random

def load_words_from_file(filename):
    with open(filename, "r", encoding="utf-8") as file:
        return [line.strip() for line in file.readlines() if line.strip()]

words = {
    "名词": load_words_from_file("nouns.txt"),
    "动词": load_words_from_file("verbs.txt"),
    "形容词": load_words_from_file("adjectives.txt"),
    "短语": load_words_from_file("phrases.txt"),
}

TEMPLATES = [
    "the {形容词} {名词} keeps {动词}",
    "{名词} is {形容词}",
    "someone is {动词} in the {形容词} {名词}",
    "no {名词}, just {名词} {动词}",
    "this {名词} looks {形容词} tonight",
]

def generate_sentence():
    use_template = random.random() < 0.5 and TEMPLATES
    if use_template:
        template = random.choice(TEMPLATES)
        sentence = template.format(
            名词=random.choice(words["名词"]),
            动词=random.choice(words["动词"]),
            形容词=random.choice(words["形容词"]),
        )
    else:
        count = random.randint(2, 4)
        parts = [random.choice(words["短语"]) for _ in range(count)]
        sentence = " ".join(parts)
    if sentence:
        sentence = sentence[0].upper() + sentence[1:]
    return sentence
