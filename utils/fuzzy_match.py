from rapidfuzz import process, fuzz


def fuzzy_correct_words(words, vocabulary, threshold=75):
    """
    Given a list of words and a vocabulary of known/target words,
    returns a new list where any word that closely (fuzzily)
    matches a vocabulary word is replaced with that vocabulary word.

    This is meant to correct mispronounced or misheard words
    (common with children's speech) into the word the intent
    system actually recognizes — e.g. "compyuter" -> "computer",
    "noteped" -> "notepad", "calkulater" -> "calculator".

    Words with no close enough match are left unchanged, so real
    words that aren't part of any command vocabulary (like the
    content of a general question) pass through untouched.
    """

    if not vocabulary:
        return words

    vocabulary_list = list(vocabulary)

    corrected = []

    for word in words:

        # Very short words (1-2 letters) are too risky to fuzzy
        # correct — too many false matches. Leave them as-is.
        if len(word) <= 2:
            corrected.append(word)
            continue

        if word in vocabulary:
            corrected.append(word)
            continue

        match = process.extractOne(word, vocabulary_list, scorer=fuzz.ratio)

        if match and match[1] >= threshold:
            corrected.append(match[0])
        else:
            corrected.append(word)

    return corrected