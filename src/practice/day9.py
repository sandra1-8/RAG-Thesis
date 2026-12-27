import time
from datasets import load_dataset
from retrieval import TinyIndex

ds = load_dataset("hotpotqa/hotpot_qa","distractor",split="validation")

def build_pool(ds,n):
    corpus, questions, gold = {}, {}, {}
    conflicts = 0
    for item in ds.select(range(n)):
        for title, sents in zip(item["context"]["title"], item["context"]["sentences"]):
            text = " ".join(sents)
            if title in corpus and corpus[title] != text:
                conflicts += 1
            corpus[title] = text
        questions[item["id"]] = item["question"]
        gold[item["id"]] = set(item["supporting_facts"]["title"])
    return corpus, questions, gold, conflicts

corpus, questions, gold, conflicts = build_pool(ds, 300)
print("questions:", len(questions))
print("passages:", len(corpus), "| 300*10 =", 300 * 10)
print("conflicting duplicates:", conflicts)

missing = [(q,t) for q,g in gold.items() for t in g if t not in corpus ]
print("missing gold:", len(missing))