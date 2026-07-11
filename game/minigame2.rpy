label midpoint:
    c "start minigame 2 yayayayya"
    c "this one is the serving minigame :D"
    hide carmilla
    jump minigame2

init python:
    order_map = [1, 3]

    is_served = [False] * 2

    def match_customer(customer, drink):
        return order_map[customer - 1] == drink

default drink_selected = 0 # 0 means no drink selected
default current_customer = 0

label minigame2:
    if all(is_served):
        jump end
    scene bg tables
    call screen serving_customers

label change_to_customers:
    scene bg tables
    call screen serving_customers

label change_to_drinks:
    scene bg behind_bar
    call screen serving_drinks

screen serving_customers:
    imagebutton:
        xpos 0.88
        ypos 0.45
        idle "images/arrow_right.png"
        hover "images/arrow_right_hover.png"
        action Jump("change_to_drinks")
    
    imagebutton:
        xpos 0.2
        ypos 0.6
        idle "images/customer.png"
        hover "images/customer_hover.png"
        tooltip "ayo i think i want drink 1"
        action [SetVariable("current_customer", 1), If(drink_selected == 0, Jump("customer1_dialogue"), Jump("customer_evaluation"))]
    
    imagebutton:
        xpos 0.4
        ypos 0.6
        idle "images/customer.png"
        hover "images/customer_hover.png"
        tooltip "get me drink 3 already..."
        action [SetVariable("current_customer", 2), Jump("customer_evaluation")]
    $ tooltip = GetTooltip()
    if tooltip:
        nearrect:
            focus "tooltip"
            prefer_top True

            frame:
                xalign 0.5
                text tooltip

screen serving_drinks:
    imagebutton:
        xpos 0.02
        ypos 0.45
        idle "images/arrow_left.png"
        hover "images/arrow_left_hover.png"
        action Jump("change_to_customers")

    imagebutton:
        xpos 0.1
        ypos 0.7
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected drink_selected == 1
        tooltip "Whiskey"
        action SetVariable("drink_selected", 0 if drink_selected == 1 else 1)
    imagebutton:
        xpos 0.3
        ypos 0.7
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected drink_selected == 2
        tooltip "Martini"
        action SetVariable("drink_selected", 0 if drink_selected == 2 else 2)
    imagebutton:
        xpos 0.5
        ypos 0.7
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected drink_selected == 3
        tooltip "Daiquiri"
        action SetVariable("drink_selected", 0 if drink_selected == 3 else 3)
    imagebutton:
        xpos 0.7
        ypos 0.7
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected drink_selected == 4
        tooltip "Sangria"
        action SetVariable("drink_selected", 0 if drink_selected == 4 else 4)
    imagebutton:
        xpos 0.9
        ypos 0.7
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected drink_selected == 5
        tooltip "Beer"
        action SetVariable("drink_selected", 0 if drink_selected == 5 else 5)
    
    $ tooltip = GetTooltip()
    if tooltip:
        nearrect:
            focus "tooltip"
            prefer_top True

            frame:
                xalign 0.5
                text tooltip


label customer_evaluation:
    if match_customer(current_customer, drink_selected):
        "Thanks"
        $ is_served[current_customer - 1] = True 
    elif drink_selected == 0:
        "You didn't even get me anything... Did you forget how to do your job or some shit?"
    else:
        "Hey, this isn't what I ordered!"
    jump minigame2

label end:
    c "ok we're done now :3"
    c "continue story here or whatever"
    return