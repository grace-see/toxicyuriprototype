init python:
    import random

    drink_names = {
        "1": "vodka",
        "2": "gin",
        "3": "whiskey",
        "4": "tequila",
        "5": "rum",
        "56": "daiquiri",
        "46": "margarita",
        "478": "tequila sunrise",
        "169": "cosmopolitan",
        "2A": "gin & tonic",
        "3AC": "john collins",
        "3C": "whiskey sour",
        "5B": "rum & coke",
        "1C": "lemon drop",
        "19": "vodka cranberry"
    }

    valid_drinks = list(drink_names.keys())

    def get_drink_code():
        code = []
        if vodka_selected:
            code.append("1")
        if gin_selected:
            code.append("2")
        if whiskey_selected:
            code.append("3")
        if tequila_selected:
            code.append("4")
        if rum_selected:
            code.append("5")
        if lime_selected:
            code.append("6")
        if orange_selected:
            code.append("7")
        if grenadine_selected:
            code.append("8")
        if cranberry_selected:
            code.append("9")
        if sodawater_selected:
            code.append("A")
        if cola_selected:
            code.append("B")
        if lemon_selected:
            code.append("C")
        return "".join(sorted(code))
        
    def is_valid_drink(code):
        if code in valid_drinks:
            return True
        return False
    
    def choose_random_drink():
        rand_index = random.randrange(0, len(valid_drinks), 1)
        return valid_drinks[rand_index]

# alcohol
default vodka_selected = False
default gin_selected = False
default whiskey_selected = False
default tequila_selected = False
default rum_selected = False

# flavoring?
default lime_selected = False
default orange_selected = False
default grenadine_selected = False
default cranberry_selected = False
default sodawater_selected = False
default cola_selected = False
default lemon_selected = False

default any_selected = False

default drink_counter = 0
default correct_drink = ""
default selected_drink = ""

label minigame_instructions:
    scene black with slow_dissolve
    pause 0.5
    play music "music/part 3.mp3" fadein 1.5
    window show
    instr "{size=+15}Make drinks for the servers!"

    instr "{size=+10}Click on the bottles to select the ingredients to make the drinks."

    instr "{size=+10}When you're done selecting ingredients, click the \"Serve\" button to complete the drink."
    window hide

    scene recipes

    pause

    jump minigame1

label recipes:
    scene recipes

    pause

    scene bg bar_minigame down

    call screen bartender_minigame

label minigame1:
    scene bg bar_minigame
    if drink_counter < 5:
        $ correct_drink = choose_random_drink()
        show server1 with moveinright
        if drink_counter % 2 == 0:
            s "Can you make a [drink_names.get(correct_drink)]?"
        else:
            s "Hey, make me a [drink_names.get(correct_drink)] real quick."
        hide server1 with dissolve
        scene bg bar_minigame down
        call screen bartender_minigame
    else:
        jump bar2 #continue to the next scene here!!!

screen bartender_minigame:
    $ any_selected = any([vodka_selected, gin_selected, whiskey_selected, tequila_selected, rum_selected, lime_selected, orange_selected, grenadine_selected, cranberry_selected, sodawater_selected, cola_selected, lemon_selected])
    $ selected_drink = get_drink_code()
    imagebutton:
        xpos 0.1
        ypos 0.4
        xanchor 0.5
        yanchor 0.5
        idle "images/vodka.png"
        selected_idle "images/vodka_selected.png"
        selected_hover "images/vodka_selected.png"
        selected vodka_selected
        focus_mask True
        tooltip "Vodka"
        action ToggleVariable("vodka_selected")
    imagebutton:
        xpos 0.2
        ypos 0.4
        xanchor 0.5
        yanchor 0.5
        idle "images/gin.png"
        selected_idle "images/gin_selected.png"
        selected_hover "images/gin_selected.png"
        selected gin_selected
        focus_mask True
        tooltip "Gin"
        action ToggleVariable("gin_selected")
    imagebutton:
        xpos 0.3
        ypos 0.4
        xanchor 0.5
        yanchor 0.5
        idle "images/whiskey.png"
        selected_idle "images/whiskey_selected.png"
        selected_hover "images/whiskey_selected.png"
        selected whiskey_selected
        focus_mask True
        tooltip "Whiskey"
        action ToggleVariable("whiskey_selected")
    imagebutton:
        xpos 0.15
        ypos 0.6
        xanchor 0.5
        yanchor 0.5
        idle "images/tequila.png"
        selected_idle "images/tequila_selected.png"
        selected_hover "images/tequila_selected.png"
        selected tequila_selected
        focus_mask True
        tooltip "Tequila"
        action ToggleVariable("tequila_selected")
    imagebutton:
        xpos 0.25
        ypos 0.6
        xanchor 0.5
        yanchor 0.5
        idle "images/rum.png"
        selected_idle "images/rum_selected.png"
        selected_hover "images/rum_selected.png"
        selected rum_selected
        focus_mask True
        tooltip "Rum"
        action ToggleVariable("rum_selected")
    imagebutton:
        xpos 0.6
        ypos 0.4
        xanchor 0.5
        yanchor 0.5
        idle "images/lime.png"
        selected_idle "images/lime_selected.png"
        selected_hover "images/lime_selected.png"
        selected lime_selected
        focus_mask True
        tooltip "Lime"
        action ToggleVariable("lime_selected")
    imagebutton:
        xpos 0.7
        ypos 0.4
        xanchor 0.5
        yanchor 0.5
        idle "images/orange.png"
        selected_idle "images/orange_selected.png"
        selected_hover "images/orange_selected.png"
        selected orange_selected
        focus_mask True
        tooltip "Orange"
        action ToggleVariable("orange_selected")
    imagebutton:
        xpos 0.8
        ypos 0.4
        xanchor 0.5
        yanchor 0.5
        idle "images/grenadine.png"
        selected_idle "images/grenadine_selected.png"
        selected_hover "images/grenadine_selected.png"
        selected grenadine_selected
        focus_mask True
        tooltip "Grenadine"
        action ToggleVariable("grenadine_selected")
    imagebutton:
        xpos 0.65
        ypos 0.6
        xanchor 0.5
        yanchor 0.5
        idle "images/cranberry.png"
        selected_idle "images/cranberry_selected.png"
        selected_hover "images/cranberry_selected.png"
        selected cranberry_selected
        focus_mask True
        tooltip "Cranberry"
        action ToggleVariable("cranberry_selected")
    imagebutton:
        xpos 0.75
        ypos 0.6
        xanchor 0.5
        yanchor 0.5
        idle "images/sodawater.png"
        selected_idle "images/sodawater_selected.png"
        selected_hover "images/sodawater_selected.png"
        selected sodawater_selected
        focus_mask True
        tooltip "Sparkling Water"
        action ToggleVariable("sodawater_selected")
    imagebutton:
        xpos 0.85
        ypos 0.6
        xanchor 0.5
        yanchor 0.5
        idle "images/cola.png"
        selected_idle "images/cola_selected.png"
        selected_hover "images/cola_selected.png"
        selected cola_selected
        focus_mask True
        tooltip "Cola"
        action ToggleVariable("cola_selected")
    imagebutton:
        xpos 0.9
        ypos 0.4
        xanchor 0.5
        yanchor 0.5
        idle "images/lemon.png"
        selected_idle "images/lemon_selected.png"
        selected_hover "images/lemon_selected.png"
        selected lemon_selected
        focus_mask True
        tooltip "Lemon"
        action ToggleVariable("lemon_selected")
    if any_selected:
        imagebutton:
            xpos 0.6
            ypos 0.9
            xanchor 0.5
            yanchor 0.5
            idle "images/servebtn.png"
            hover "images/servebtn_hover.png"
            action Jump("evaluate")
    imagebutton:
        if not any_selected:
            xpos 0.5
        else:
            xpos 0.4
        ypos 0.9
        xanchor 0.6
        yanchor 0.5
        idle "images/recipesbtn.png"
        hover "images/recipesbtn_hover.png"
        action Jump("recipes")

    $ tooltip = GetTooltip()
    if tooltip:
        nearrect:
            focus "tooltip"
            prefer_top True

            frame:
                xalign 0.5
                text tooltip

label evaluate:
    # evaluate bools
    # check if match
        # yes - move to next order
        # no - have to mix again
    if get_drink_code() == correct_drink:
        jump success
    else:
        jump fail

label success:
    scene bg bar_minigame
    show server1
    s "Thank you!"
    $ drink_counter += 1
    hide server1 with moveoutleft
    # clear ingredient selections
    $ vodka_selected = gin_selected = whiskey_selected = tequila_selected = rum_selected = lime_selected = orange_selected = grenadine_selected = cranberry_selected = sodawater_selected = cola_selected = lemon_selected = False
    jump minigame1

label fail:
    scene bg bar_minigame
    show server1 with dissolve
    if drink_counter % 2 == 0:
        show server1
        s "This isn't the right drink... I asked for a [drink_names.get(correct_drink)]."
    else:
        show server1 with dissolve
        s "You gotta remake the drink, I can't serve this! I need a [drink_names.get(correct_drink)]."
    # clear ingredient selections
    $ vodka_selected = gin_selected = whiskey_selected = tequila_selected = rum_selected = lime_selected = orange_selected = grenadine_selected = cranberry_selected = sodawater_selected = cola_selected = lemon_selected = False
    scene bg bar_minigame down
    call screen bartender_minigame
