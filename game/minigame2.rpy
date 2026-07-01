label midpoint:
    c "start minigame 2 yayayayya"
    c "this one is the serving minigame :D"
    jump minigame2

default drink_selected = 0 # 0 means no drink selected

label minigame2:
    call screen serving_customers

screen serving_customers:
    imagebutton:
        xpos 0.9
        ypos 0.5
        idle "images/arrow.png"
        hover "images/arrow_hover.png"
        action Show("serving_drinks")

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

label end:
    c "ok we're done now :3"
    c "continue story here or whatever"
    return