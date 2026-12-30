# Knowledge Acquisition using Python

knowledge_base = {}

n = int(input("Enter number of facts: "))

for i in range(n):
    topic = input("Enter topic: ").lower()
    fact = input("Enter fact: ")
    knowledge_base[topic] = fact

print("\nAcquired Knowledge:")

for topic, fact in knowledge_base.items():
    print(topic, ":", fact)

query = input("\nEnter topic to search: ").lower()

if query in knowledge_base:
    print("Knowledge:", knowledge_base[query])
else:
    print("Knowledge not available")
