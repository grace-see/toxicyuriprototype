define c = Character("Carmilla", image = "carmilla", ctc="arrow", ctc_position="nestled", ctc_pause = "arrow")
define e = Character("Eloise", image = "eloise", ctc="arrow", ctc_position="nestled", ctc_pause = "arrow")
define m = Character("Pig", ctc="arrow", ctc_position="nestled", ctc_pause = "arrow")
define t = Character("Stephen", ctc="arrow", ctc_position="nestled", ctc_pause = "arrow")
define n = Character(None, kind=nvl)
define s = Character("Server", color="#ffffff")
define instr = Character(name=None, kind=nvl)

# center text
define ce = Character(None,
    kind=nvl,
    window_background=None,
    what_style="centered_text",
    what_color="#fff",
    who_outlines=[ (2, "#000000") ],
    what_outlines=[ (2, "#000000") ],
    window_style="centered_window")

# defaults
default preferences.text_cps = 30
define slow_dissolve = Dissolve(1.0)
define medium_dissolve = Dissolve(0.7)
define sprite_dissolve = Dissolve(0.2)
define config.say_attribute_transition = sprite_dissolve
define config.side_image_same_transform = sprite_dissolve
default preferences.skip_unseen = False

## images
image white = "#fff"
image red = "#ff0000"
image black = "#000000"

image recipes = "drink_recipes.png"

transform center:
    xalign 0.5
    yalign 1.0

transform left:
    xalign 0.25
    yalign 1.0

transform right:
    xalign 0.65
    yalign 1.0

image arrow:
    "arrow.png"
    alpha 1.0 # visible
    "arrow.png"
    0.75
    alpha 0.0 # invisible
    0.75
    repeat

label start:
    with slow_dissolve
    scene black
    ce "Part 1: Carmilla's Glass"
    nvl clear
    with slow_dissolve
    jump bar1
#jump minigame_instructions
