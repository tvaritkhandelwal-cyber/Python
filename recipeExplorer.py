pasta = ("Pasta Arrabiata","Italian",20,"Medium")
burrito = ("Veg Burrito","Mexican",45,"Hard")
allRecipies = (pasta,burrito)

print("Recipe 1:",pasta[0])
print("Name: ",pasta[0],"| Level:", pasta[-1])
print("Burrito Time:",allRecipies[1][2])
print("Cusines and Minutes:",pasta[1:3])
print("Pasta Card:")

for detail in pasta:
    print("    -",detail)

pastaList = ["tomato","garlic","olive oil","chilli","pasta","garlic"]
burritoItems = {"rice","oregano","garlic","onion","tomato","spices"}

pastaItems = set(pastaList)
print("Pasta Items:",len(pastaItems),sorted(pastaItems))

extra = input("Add an extra ingredient: ")
pastaItems.add(extra)
pastaItems.discard("chilli")
pastaItems.discard("basil")
print("Updataed Pasta List:",pastaItems)

everyItem = pastaItems | burritoItems
shared = pastaItems & burritoItems
onlyPasta = pastaItems - burritoItems
notShared = pastaItems ^ burritoItems
print("Every Item:",sorted(everyItem))
print("Shared Item:",sorted(shared))
print("Only Pasta Item:",sorted(onlyPasta))
print("Not Shared Item:",sorted(notShared))

print("Is Garlic in pasta:" "garlic" in pastaItems) 
print("Empty braces make a:",type({}).__name__,"| set makes a:",type(set()).__name__)
print("Shared with an empty set:",pastaItems & set())