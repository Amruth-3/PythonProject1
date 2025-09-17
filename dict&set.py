info={
    "name":"Amruth",
    "age":22,
    22:"age",
    "lang":["telugu","hindi","english"],
    "topics":("ML","FLAT","FSD"),

}
# print(info["name"])
# print(info["lang"])
# print(info[22])
# info["surname"]="Kuncham"     #add new into dict
# print(info)
# info["name"]="mani"             #change or overwrite
# print(info)
print(len(info))                #no.of keys
print(info.keys())
print(info.values())
print(info.items())            #gives all keys and its values with brackets
print(info["name"])            #}both gives same output but
print(info.get("name"))        #}using get if the key is not available the code continues to run