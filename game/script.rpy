init python:
    import random

    valid_drinks = ["1", "2", "3", "13", "14", "24", "34", "15", "35", "26" "36", "145", "246", "345", "346"]
    def get_drink_code():
        code = []
        if first_selected:
            code.append("1")
        if second_selected:
            code.append("2")
        if third_selected:
            code.append("3")
        if fourth_selected:
            code.append("4")
        if fifth_selected:
            code.append("5")
        if sixth_selected:
            code.append("6")
        print(code)
        return "".join(sorted(code))
        
    def is_valid_drink(code):
        if code in valid_drinks:
            return True
        return False
    
    def choose_random_drink():
        rand_index = random.randrange(0, len(valid_drinks), 1)
        return valid_drinks[rand_index]

define c = Character("Carmilla")

label start:

    scene bg room

    show carmilla happy

    c "Game prototype woah holy shit"
    jump minigame1

# alcohol
default first_selected = False
default second_selected = False
default third_selected = False

# flavoring?
default fourth_selected = False
default fifth_selected = False
default sixth_selected = False

default any_selected = False

default drink_counter = 0
default correct_drink = ""
default selected_drink = ""

label minigame1:
    if drink_counter < 5:
        $ correct_drink = choose_random_drink()
        c "the drink is... [correct_drink]"
        call screen bartender_minigame
    else:
        jump end

screen bartender_minigame:
    $ any_selected = first_selected or second_selected or third_selected or fourth_selected or fifth_selected or sixth_selected
    $ selected_drink = get_drink_code()
    imagebutton:
        xpos 0.1
        ypos 0.5
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected first_selected
        focus_mask True
        action ToggleVariable("first_selected")
    imagebutton:
        xpos 0.3
        ypos 0.5
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected second_selected
        focus_mask True
        action ToggleVariable("second_selected")
    imagebutton:
        xpos 0.5
        ypos 0.5
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected third_selected
        focus_mask True
        action ToggleVariable("third_selected")
    imagebutton:
        xpos 0.6
        ypos 0.5
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected fourth_selected
        focus_mask True
        action ToggleVariable("fourth_selected")
    imagebutton:
        xpos 0.7
        ypos 0.5
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected fifth_selected
        focus_mask True
        action ToggleVariable("fifth_selected")
    imagebutton:
        xpos 0.9
        ypos 0.5
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected sixth_selected
        focus_mask True
        action ToggleVariable("sixth_selected")
    if any_selected and is_valid_drink(selected_drink):
        imagebutton:
            xpos 0.5
            ypos 0.9
            idle "images/pourbtn.png"
            hover "images/pourbtn_hover.png"
            action If(is_valid_drink(get_drink_code()), Jump("evaluate"))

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
    c "you made the drink correctly! good job"
    $ drink_counter += 1
    jump minigame1

label fail:
    c "you made the wrong drink wth"
    call screen bartender_minigame

label end:
    c "ok we're done now :3"
    c "continue story here or whatever"
    return
