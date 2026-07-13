define c = Character("Carmilla")
define e = Character("Eloise")
define s = Character("Server", color="#ffffff")
define instr = Character(name=None, kind=nvl)

image recipes = "drink_recipes.png"

label start:

    scene bg behind_bar

    show carmilla happy
    c "TESTING WIDTH OF TEXTBOX blah blah blah blah blah blah blah blah blah blah blah blah blah blah blah blah blah blah blah blah blah blah blah blah"
    c "Game prototypes(!!) woah holy shit"
    c "Start minigame 1 (bartender minigame)"

    jump minigame_instructions
