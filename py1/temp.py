import pickle

with open("studentLoginSystemData.pkl", "rb") as file:
    data = pickle.load(file)

# data.pop("0103cs231143")

# with open("studentLoginSystemData.pkl", "wb") as file:
    # pickle.dump(data, file)
for key, val in data.items():
    print(f"{key} : {val}")
    print("\n\n")
# print(data.keys())

# dict= {"a" : 1}
# dict["b"] = dict.pop("a")
# print(dict)