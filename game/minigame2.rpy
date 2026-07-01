label midpoint:
    c "start minigame 2 yayayayya"
    c "this one is the serving minigame :D"
    jump minigame2

init python:
    order_map = [1, 3]

    def match_customer(customer, drink):
        return order_map[customer - 1] == drink

default drink_selected = 0 # 0 means no drink selected
default current_customer = 0

label minigame2:
    call screen serving_customers

screen serving_customers:
    imagebutton:
        xpos 0.9
        ypos 0.5
        idle "images/arrow.png"
        hover "images/arrow_hover.png"
        action Show("serving_drinks")
    
    imagebutton:
        xpos 0.2
        ypos 0.6
        idle "images/customer.png"
        hover "images/customer_hover.png"
        action [SetVariable("current_customer", 1), If(drink_selected == 0, Jump("customer1_dialogue"), Jump("customer_evaluation"))]
    
    imagebutton:
        xpos 0.4
        ypos 0.6
        idle "images/customer.png"
        hover "images/customer_hover.png"
        action [SetVariable("current_customer", 2), If(drink_selected == 0, Jump("customer2_dialogue"), Jump("customer_evaluation"))]

screen serving_drinks:
    imagebutton:
        xpos 0.9
        ypos 0.5
        idle "images/arrow.png"
        hover "images/arrow_hover.png"
        action Show("serving_customers")

    imagebutton:
        xpos 0.1
        ypos 0.7
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected drink_selected == 1
        action SetVariable("drink_selected", 0 if drink_selected == 1 else 1)
    imagebutton:
        xpos 0.3
        ypos 0.7
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected drink_selected == 2
        action SetVariable("drink_selected", 0 if drink_selected == 2 else 2)
    imagebutton:
        xpos 0.5
        ypos 0.7
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected drink_selected == 3
        action SetVariable("drink_selected", 0 if drink_selected == 3 else 3)
    imagebutton:
        xpos 0.7
        ypos 0.7
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected drink_selected == 4
        action SetVariable("drink_selected", 0 if drink_selected == 4 else 4)
    imagebutton:
        xpos 0.9
        ypos 0.7
        idle "images/square.png"
        selected_idle "images/square_hover.png"
        selected_hover "images/square_hover.png"
        selected drink_selected == 5
        action SetVariable("drink_selected", 0 if drink_selected == 5 else 5)

label customer1_dialogue:
    "bro i want drink 1 gimme"
    call screen serving_customers

label customer2_dialogue:
    "hi im customer 2 and i want drink 3 yayayyaya"
    call screen serving_customers

label customer_evaluation:
    if match_customer(current_customer, drink_selected):
        "GOOD JOB!!!!!"
    else:
        "THIS IS NOT WHAT I ORDERED BRO....... IM GONNNA FIND YOU"
    call screen serving_customers

label end:
    c "ok we're done now :3"
    c "continue story here or whatever"
    return