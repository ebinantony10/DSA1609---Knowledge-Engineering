# Knowledge Representation using Python

knowledge_base = {
    "Dog": "Animal",
    "Cat": "Animal",
    "Rose": "Plant",
    "Mango": "Plant",
    "Sparrow": "Bird"
}

rules = {
    "Animal": "Can move",
    "Plant": "Can grow",
    "Bird": "Has feathers"
}

name = input("Enter an object: ").strip().title()

if name in knowledge_base:
    category = knowledge_base[name]
    print("Category:", category)
    print("Property:", rules[category])
else:
    print("Knowledge not available")
