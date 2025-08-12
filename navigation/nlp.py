import spacy

nlp = spacy.load("en_core_web_sm")

def parse_query(query: str):
    doc = nlp(query)
    entities = [(ent.text, ent.label_) for ent in doc.ents]
    intent = "navigation" if any(word in query.lower() for word in ["find", "where", "navigate"]) else "unknown"
    return {"query": query, "entities": entities, "intent": intent}