"""Events can arrive late. Applying them blindly brings old data back."""
events = [{"id": 7, "version": 2, "address": "new"}, {"id": 7, "version": 1, "address": "old"}]

blind = {}
for event in events:
    blind[event["id"]] = event["address"]

careful = {}
for event in events:
    if event["version"] > careful.get(event["id"], {"version": 0})["version"]:
        careful[event["id"]] = event
print("blind:", blind[7], "| with version check:", careful[7]["address"])
