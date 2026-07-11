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

    def reset_ingredients(): # doesnt work rn
        vodka_selected = gin_selected = whiskey_selected = tequila_selected = rum_selected = lime_selected = orange_selected = grenadine_selected = cranberry_selected = sodawater_selected = cola_selected = lemon_selected = False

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

label minigame1:
    if drink_counter < 5:
        $ correct_drink = choose_random_drink()
        show server
        "the drink is... [drink_names.get(correct_drink)]"
        hide server
        call screen bartender_minigame
    else:
        jump midpoint

screen bartender_minigame:
    $ any_selected = any([vodka_selected, gin_selected, whiskey_selected, tequila_selected, rum_selected, lime_selected, orange_selected, grenadine_selected, cranberry_selected, sodawater_selected, cola_selected, lemon_selected])
    $ selected_drink = get_drink_code()
    imagebutton:
        xpos 0.1
        ypos 0.5
        xanchor 0.5
        yanchor 0.5
        idle "images/vodka.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected vodka_selected
        focus_mask True
        tooltip "Vodka"
        action ToggleVariable("vodka_selected")
    imagebutton:
        xpos 0.2
        ypos 0.5
        xanchor 0.5
        yanchor 0.5
        idle "images/gin.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected gin_selected
        focus_mask True
        tooltip "Gin"
        action ToggleVariable("gin_selected")
    imagebutton:
        xpos 0.3
        ypos 0.5
        xanchor 0.5
        yanchor 0.5
        idle "images/whiskey.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected whiskey_selected
        focus_mask True
        tooltip "Whiskey"
        action ToggleVariable("whiskey_selected")
    imagebutton:
        xpos 0.15
        ypos 0.7
        xanchor 0.5
        yanchor 0.5
        idle "images/tequila.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected tequila_selected
        focus_mask True
        tooltip "Tequila"
        action ToggleVariable("tequila_selected")
    imagebutton:
        xpos 0.25
        ypos 0.7
        xanchor 0.5
        yanchor 0.5
        idle "images/rum.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected rum_selected
        focus_mask True
        tooltip "Rum"
        action ToggleVariable("rum_selected")
    imagebutton:
        xpos 0.6
        ypos 0.5
        xanchor 0.5
        yanchor 0.5
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected lime_selected
        focus_mask True
        tooltip "Lime"
        action ToggleVariable("lime_selected")
    imagebutton:
        xpos 0.7
        ypos 0.5
        xanchor 0.5
        yanchor 0.5
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected orange_selected
        focus_mask True
        tooltip "Orange"
        action ToggleVariable("orange_selected")
    imagebutton:
        xpos 0.8
        ypos 0.5
        xanchor 0.5
        yanchor 0.5
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected grenadine_selected
        focus_mask True
        tooltip "Grenadine"
        action ToggleVariable("grenadine_selected")
    imagebutton:
        xpos 0.6
        ypos 0.7
        xanchor 0.5
        yanchor 0.5
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected cranberry_selected
        focus_mask True
        tooltip "Cranberry"
        action ToggleVariable("cranberry_selected")
    imagebutton:
        xpos 0.7
        ypos 0.7
        xanchor 0.5
        yanchor 0.5
        idle "images/sodawater.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected sodawater_selected
        focus_mask True
        tooltip "Soda Water"
        action ToggleVariable("sodawater_selected")
    imagebutton:
        xpos 0.8
        ypos 0.7
        xanchor 0.5
        yanchor 0.5
        idle "images/cola.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected cola_selected
        focus_mask True
        tooltip "Cola"
        action ToggleVariable("cola_selected")
    imagebutton:
        xpos 0.9
        ypos 0.5
        xanchor 0.5
        yanchor 0.5
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected lemon_selected
        focus_mask True
        tooltip "Lemon"
        action ToggleVariable("lemon_selected")
    if any_selected and is_valid_drink(selected_drink):
        imagebutton:
            xpos 0.5
            ypos 0.9
            xanchor 0.5
            yanchor 0.5
            idle "images/pourbtn.png"
            hover "images/pourbtn_hover.png"
            action If(is_valid_drink(get_drink_code()), Jump("evaluate"))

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
    show server
    c "you made the drink correctly! good job"
    $ drink_counter += 1
    $ reset_ingredients()
    jump minigame1

label fail:
    show server
    c "you made the wrong drink wth"
    $ reset_ingredients()
    call screen bartender_minigame
