# src/retrieval.py
import math
from operator import index
import re
from collections import Counter
STOPWORDS = {"is", "the", "of", "a", "in", "what", "where", "which"}

def tokenize(text):
    words = text.lower().replace(".", "").replace("?", "").replace("'s", "").split()
    return [w for w in words if w not in STOPWORDS]

def doc_frequency(word, corpus):
    return sum(1 for text in corpus.values() if word in tokenize(text))

def score(question, passage, corpus):
    q_words = set(tokenize(question))
    p_words = set(tokenize(passage))
    total = 0
    for word in q_words & p_words:
        total += 1 / doc_frequency(word, corpus)
    return total

def retrieve(question, corpus, k=1):
    scored = [(doc_id, score(question, text, corpus)) for doc_id, text in corpus.items()]
    scored.sort(key=lambda x: x[1], reverse=True)
    return [(d, s) for d, s in scored[:k] if s > 0]

def recall_at_k(results, gold):
    if len(gold) == 0:
        return 0.0
    retrieved_ids = {doc_id for doc_id, _ in results}
    return len(retrieved_ids & gold) / len(gold)

def precision_at_k(results, gold, k):
    if k == 0:
        return 0.0
    retrieved_ids = {doc_id for doc_id, _ in results}
    return len(retrieved_ids & gold) / k

def mrr(results,gold):
    for rank, (doc_id,_) in enumerate(results,start=1):
        if doc_id in gold:
            return 1/rank
    return 0.0

class TinyIndex:
    def __init__(self,corpus):
        self.corpus = corpus
        self.doc_tokens = {d: set(tokenize(t)) for d,t in corpus.items()}
        self.df = Counter()
        for tokens in self.doc_tokens.values():
            self.df.update(tokens)
        self.n = len(corpus)

    def idf(self,word):
        return math.log((self.n+1)/(self.df[word]+1))+1

    def search(self, question, k=3):
        q = set(tokenize(question))
        scores = {}
        for d, tokens in self.doc_tokens.items():
            s = sum(self.idf(w) for w in q & tokens)
            if s>0:
                scores[d] = s
        return sorted(scores.items(),key=lambda x:x[1], reverse = True)[:k]

    def evaluate(index,q,gold,k):
        results = index.search(q,k=k)
        return (recall_at_k(results,gold),
            precision_at_k(results,gold,k=k),
            mrr(results,gold))