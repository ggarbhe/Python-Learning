strings = ["hello", "rabbit", "good", "things", "are", "on", "my", "way"]
result = list(filter(lambda str:len(str)>5,strings))
print(result)