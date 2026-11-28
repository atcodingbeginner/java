import math
import re
from collections import Counter, defaultdict
import streamlit as st

RECIPES = {
    "Tomato pasta": "pasta tomato garlic basil olive oil",
    "Apple oats": "oats apple cinnamon milk honey",
    "Bean tacos": "beans tomato corn tortilla cumin lime",
    "Lemon rice": "rice lemon peas turmeric ginger",
    "Berry smoothie": "berries yogurt banana milk honey",
}
PETS = ["cat", "dog", "rabbit", "parrot", "hamster", "turtle"]
REVIEWS = [
    ("The lunch was delicious and fresh", "HAPPY"),
    ("I did not enjoy the cold meal", "UNHAPPY"),
    ("The soup was warm and tasty", "HAPPY"),
    ("The service was not good", "UNHAPPY"),
    ("Food was okay today", "OK"),
    ("The meal was awful and slow", "UNHAPPY"),
]
MESSAGES = [
    ("urgent oven is broken please call now", "URGENT"),
    ("hello what time do you close", "NORMAL"),
    ("payment failed need help today", "URGENT"),
    ("thanks for the cake it was great", "NORMAL"),
    ("my order is missing please fix this", "URGENT"),
    ("can I see the menu", "NORMAL"),
]


def words(text):
    return re.findall(r"[a-z0-9']+", text.lower())


def edit_distance(a, b):
    previous = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        current = [i]
        for j, cb in enumerate(b, 1):
            current.append(min(current[-1] + 1, previous[j] + 1, previous[j - 1] + (ca != cb)))
        previous = current
    return previous[-1]


def sentiment(text):
    positive = {"delicious", "fresh", "good", "great", "tasty", "love", "nice", "happy"}
    negative = {"awful", "bad", "cold", "slow", "hate", "dislike", "terrible", "poor"}
    tokens = words(text)
    score = 0
    negate = False
    for token in tokens:
        if token in {"not", "never", "no"}:
            negate = not negate
        elif token in positive | negative:
            delta = 1 if token in positive else -1
            score += -delta if negate else delta
            negate = False
    return "HAPPY" if score > 0 else "UNHAPPY" if score < 0 else "OK", score


def spam_score(text):
    urgent = {"urgent": 2, "broken": 2, "failed": 2, "missing": 2, "call": 1, "today": 1, "now": 1, "help": 1, "fix": 1}
    normal = {"hello": 1, "thanks": 1, "menu": 1, "close": 1, "great": 1, "time": 1}
    tokens = words(text)
    return sum(urgent.get(t, 0) for t in tokens) - sum(normal.get(t, 0) for t in tokens)


def recipe_search(query):
    q = set(words(query))
    scores = []
    for title, recipe in RECIPES.items():
        terms = set(words(recipe)) | set(words(title))
        score = len(q & terms) / math.sqrt(max(1, len(q) * len(terms)))
        scores.append((score, title))
    return sorted(scores, reverse=True)


def predict_next(text):
    tokens = words(text)
    transitions = defaultdict(Counter)
    total = Counter(tokens)
    for first, second in zip(tokens, tokens[1:]):
        transitions[first][second] += 1
    if not tokens:
        return ""
    choices = transitions[tokens[-1]]
    return choices.most_common(1)[0][0] if choices else total.most_common(1)[0][0]


def main():
    st.set_page_config(page_title="Text Project Workshop", page_icon="🔎")
    st.title("Text Project Workshop")
    project = st.sidebar.selectbox("Choose a project", [
        "Next Word Notebook", "Recipe Box Search", "Pet Shop Search",
        "Canteen Comment Box", "Bakery Help Desk Sorter",
    ])
    if project == "Next Word Notebook":
        corpus = st.text_area("Training text", "the cat sat on the mat the cat ate fish the dog sat on the rug")
        seed = st.text_input("Text so far", "the cat")
        tokens = words(corpus)
        transitions = defaultdict(Counter)
        for first, second in zip(tokens, tokens[1:]):
            transitions[first][second] += 1
        target = words(seed)[-1] if words(seed) else ""
        counts = transitions[target]
        if counts:
            total = sum(counts.values())
            st.write("Next-word probabilities")
            st.dataframe([{"word": word, "count": count, "probability": count / total} for word, count in counts.most_common()])
        st.metric("Predicted next word", predict_next(corpus + " " + seed))
        return
    if project == "Recipe Box Search":
        query = st.text_input("Search ingredients", "lemon rice")
        st.dataframe([{"recipe": title, "score": round(score, 3)} for score, title in recipe_search(query)])
        st.caption("Scores use the overlap between query terms and each recipe's ingredient vocabulary.")
        return
    if project == "Pet Shop Search":
        query = st.text_input("Pet name (misspellings are okay)", "rabitt")
        ranking = sorted((edit_distance(query.lower(), pet), pet) for pet in PETS)
        st.write(f"Did you mean **{ranking[0][1]}**?")
        st.dataframe([{"pet": pet, "edit distance": distance} for distance, pet in ranking])
        return
    if project == "Canteen Comment Box":
        st.write("Training examples")
        st.dataframe([{"comment": text, "label": label} for text, label in REVIEWS])
        text = st.text_input("New canteen comment")
        if text:
            label, score = sentiment(text)
            st.metric("Predicted mood", label, f"word score {score}")
        st.caption("This tiny word list is a learning example; it can miss sarcasm and context.")
        return
    st.write("Training messages")
    st.dataframe([{"message": text, "label": label} for text, label in MESSAGES])
    text = st.text_input("New bakery help message")
    threshold = st.slider("Urgent threshold", 1, 7, 2)
    if text:
        score = spam_score(text)
        st.metric("Weighted urgency score", score)
        st.write("URGENT" if score >= threshold else "NORMAL")
        st.caption("The score is explainable word weighting; tune the word weights against correctly labelled examples.")


if __name__ == "__main__":
    main()
