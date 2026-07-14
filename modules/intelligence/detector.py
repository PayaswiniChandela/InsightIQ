from modules.intelligence.knowledge_base import DOMAIN_KEYWORDS


def detect_domain(df):

    columns = [column.lower() for column in df.columns]

    scores = {}

    for domain, keywords in DOMAIN_KEYWORDS.items():

        score = 0

        for column in columns:

            for keyword in keywords:

                if keyword in column:
                    score += 1

        scores[domain] = score

    best_domain = max(scores, key=scores.get)

    total = sum(scores.values())

    if total == 0:
        confidence = 0
    else:
        confidence = round((scores[best_domain] / total) * 100, 2)

    return best_domain, confidence, scores