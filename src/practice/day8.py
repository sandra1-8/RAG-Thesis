from collections import Counter
from datasets import load_dataset

ds = load_dataset("hotpotqa/hotpot_qa","distractor",split="validation")
# print(ds)
# print(len(ds))

item = ds[0]
print(item)
# print(item.keys())
# print("Q:", item["question"])
# print("A:", item["answer"])
# print("type:", item["type"], "| level:", item["level"])
# print("supporting_facts:", item["supporting_facts"])
# print("context titles:", item["context"]["title"])
# print("first context paragraph:", item["context"]["sentences"][0])

# for i in 10,16,19:
#     item = ds[i]
#     print("Q",i,":", item["question"])
#     print("A",i,":", item["answer"])
#     print("type",i,":", item["type"])

# count = Counter()

# for i in range(len(ds)):
#     item = ds[i]
#     count.update([item["type"]])
# print(count)

# item = ds[0]
# supporting = item["supporting_facts"]
# # pairs = zip(supporting["title"],supporting["sent_id"])
# # print(list(pairs))
# gold = {
#     f"{title}_{sent_id}"
#     for title, sent_id in zip(
#         supporting["title"],
#         supporting["sent_id"]
#     )
# }
# print(gold)

