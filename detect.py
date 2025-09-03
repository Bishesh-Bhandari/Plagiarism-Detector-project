import spacy
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load spaCy language model
nlp = spacy.load("en_core_web_md")

def preprocess(text):
    """Cleans, tokenizes, and lemmatizes text using spaCy."""
    doc = nlp(text)
    cleaned_sentences = []
    for sent in doc.sents:
        lemmas = [token.lemma_ for token in sent if not token.is_punct and not token.is_space]
        if lemmas:
            cleaned_sentences.append(" ".join(lemmas))
    return cleaned_sentences

def detect_plagiarism(user_text, source_texts):
    """Returns highest similarity score and copied sentences."""
    copied_sentences = []
    all_source_sentences = []

    for src in source_texts:
        source_sentences = preprocess(src)
        all_source_sentences.extend(source_sentences)

    user_sentences = preprocess(user_text)

    if not user_sentences or not all_source_sentences:
        return 0.0, []

    vectorizer = TfidfVectorizer()
    all_sentences = all_source_sentences + user_sentences
    tfidf_matrix = vectorizer.fit_transform(all_sentences)

    src_len = len(all_source_sentences)
    user_len = len(user_sentences)

    score_sum = 0
    matches = 0

    for i in range(user_len):
        user_vec = tfidf_matrix[src_len + i]
        similarities = cosine_similarity(user_vec, tfidf_matrix[:src_len])
        max_score = similarities.max()
        if max_score > 0.6:  # threshold for sentence match
            copied_sentences.append(user_sentences[i])
            score_sum += max_score
            matches += 1

    overall_score = score_sum / matches if matches else 0
    return overall_score, copied_sentences