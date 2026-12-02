full_dot = '●'
empty_dot = '○'

def create_character(character_name,**starts):
    if not isinstance(character_name,str):
        return "The character name should be a string"
    if character_name == "":
        return "The character should have a name."
    if len(character_name) > 10:
        return "The character name is too long." 
    if (not isinstance(stats["STR"], int)
            or not isinstance(stats["INT"], int)
            or not isinstance(stats["CHA"], int)):
        return "All stats should be integers."
    if stats["STR"] < 1 or stats["INT"] < 1   or stats["CHA"] < 1 :
        return "All stats should be no less than 1"
    if stats["STR"] > 4 or stats["INT"] > 4  or stats["CHA"] > 4 :
        return "All stats should be no more than 4"
    if (stats["STR"]+ stats["INT"] +stats["CHA"]) != 7 :
        return "The character should start with 7 points" 
    Game = 'character_name \n STR (full_dot * stats["STR"]) (10-stats["STR"]) * empty_dots \nINT (full_dot * stats["INT"]) (10-stats["INT"]) * empty_dots\nCHA (full_dot * stats["CHA"]) (10-stats["CHA"]) * empty_dots'
    return Game

pen = create_character("ren",STR = 4, INT =2, CHA = 1)
print(pen)
