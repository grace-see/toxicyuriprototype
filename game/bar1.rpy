label bar1:
    play music "music/part 1.mp3" fadein 1.0
    scene bg behind_bar with slow_dissolve
    pause 1.0
    n "I observe the people in the bar. It's filled with waiters and men who just got out of work, looking to take a load off."
    n "As I'm people-watching, I spot an older man. Face full of lard and sweat pooling all over his expensive looking suit, spending what seems to be my weekly salary on a hostess."
    n "He squeals at her like a pig with food in front of it. I wonder how the hostess doesn't puke being so close to him and quickly fix my face from its disgusted expression."
    
    n "A younger, lankier man wearing strong cologne orders a drink. His cologne mixes with the smell of cheap tobacco. Probably just starting out in his career and destined to be a yes-man." 
    nvl clear
    n "I don't pity him. I have no pity for any of the men in this club."
    nvl clear
    nvl hide
    show eloise neutral with slow_dissolve:
        zoom 0.7
        xalign 0.5
        yalign 1.0
    pause 1.5

    "I start making his drink, then I see Eloise walking towards me…"
    window hide
    show cg1 with slow_dissolve:
        zoom 0.535
    pause
    n "Eloise. Her eyes land right on mine and I feel like the most important person in the room."
    n "She's so beautiful in the dingy lighting of the bar. Her red silk dress perfectly hugs her curves. The deep neckline reveals her breasts in a way that makes me salivate."
    n "She looks like an Alphonse Mucha painting. Ethereal and the embodiment of sensuality. Like those paintings, people pay just to see her. To experience her."
    hide cg1 with slow_dissolve
    nvl clear
    nvl hide 
    with dissolve
    pause 1.0
    show eloise alt with sprite_dissolve:
        zoom 0.7
        xalign 0.5
        yalign 1.0
    "......"
    show eloise neutral with sprite_dissolve:
        zoom 0.7
        xalign 0.5
        yalign 1.0
    "............"
    n "Most of it is fake. I watch her spend hours on her makeup and she spends all her money on pointless clothes. I don't even think she wears the same outfit twice."
    n "She's the prime example of the modern woman. She buys heels that dig into her feet, perfumes with sickly sweet scents that she can't stand, and bags that she finds impractical."
    n "All to pander to men."
    nvl clear
    n "Her persona is a carefully made facade to advertise herself to the men that she claims she hates. She sways her hips at them, enticing them to blow checks at her to win her favor as number one in her life."
    nvl clear
    n "Whatever. Men can drool at the thought of being able to fuck her all they want but I'm the only one she'll actually give that privilege to."
    e "Hey, you."
    show eloise neutral at right with sprite_dissolve:
        zoom 0.7
    show carmilla neutral at left with sprite_dissolve:
        zoom 0.68
    "Ah...ahhhhah..."
    "Eloise walks towards me. Hips swaying."
    c "Hey."
    "She sits on a stool and crosses her legs elegantly. The sweat coating them makes them shine."
    nvl clear
    n "I want to touch her thighs. If I did, she would slap my hand away and dart her eyes across the room to check if anyone saw."
    n "I would pull her closer, not letting her escape."
    nvl clear
    e "Almost done with your shift?"
    "Fuck. She drives me crazy even with her voice." 
    c "Just another hour or two. Hopefully I won't have to cover for anyone\ntoni-"
    m "Hey! Where's my drink?!?!"
    show carmilla alt at left with sprite_dissolve:
        zoom 0.68
    "I put on a tight smile at his sudden interruption."
    c "Apologies. I'll get that right now."
    e alt "Looks like you're busy. I'll see you later."
    hide eloise with sprite_dissolve
    window hide
    pause 1.0
    show carmilla neutral at left with sprite_dissolve:
        zoom 0.68
    nvl clear
    n "This. Fucking. Pig. Eloise left because of him. I want to lunge over the counter and beat him until my knuckles bleed."
    n "I can picture it. His face will contort in panic. I would have to be pried off him before I let go."
    nvl clear
    n "Damn it. I'm being irrational. I know that."
    nvl clear
    show carmilla neutral at center:
        zoom 0.68
    with ease
    "I make his drink with careful precision. He's scum to me but I take too much pride in my work to half-ass it. It's the only thing I'm good at."
    "After handing the drink, I take a few deep breaths. I make myself chug a glass of water in an attempt to cool myself down." 
    n "The feeling of the hersh ice grinding against my teeth grounds me for a little but it doesn't stay. It's like I have an itch that I can't scratch. Whatever. I'll just distract myself with busywork."
    n "More people begin entering the bar. Faces of pretty hostesses and overworked waiters blend into each other as I make their drink requests."
    nvl clear
    jump minigame_instructions

label bar2:
    stop music fadeout 5.0
    pause 2.0
    scene black with slow_dissolve
    scene bg behind_bar with slow_dissolve
    play music "music/part 1.mp3" fadein 1.0
    show carmilla neutral at center with sprite_dissolve:
        zoom 0.68
    pause 2.0
    nvl clear
    n "The next bartender on shift walks behind the counter but I don't recognize him."
    n "He has a… carefree look to him. His hair is slicked back with way too much gel and his tie is obviously done haphazardly." 
    n "Is he new or do I just not remember his face? Ugh. I don't want to find out."
    t "Hey! You must be Carmilla. I'm Stephen, I started a few days ago."
    "Ah… He IS new."
    "I give him a smile that doesn't reach my eyes."
    c alt "Hi. Nice to meet you."
    "Should I tell him I'm leaving? Does it even matter…?"
    "I'll go with the safe option and say bye."
    show carmilla neutral at left with ease
    c "I'm clocking out. See ya." 
    "His voice is awfully preppy, not yet worn down from working at this suffocating bar."
    t "See ya!"
    stop music fadeout 2.0
    scene black with slow_dissolve
    pause 3.5
    nvl clear
    "As I walk home, I replay today's events and frown at the situation with Eloise."
    n "We aren't usually on shift together so I look forward to the times when we are. It's easier to keep an eye on her."
    n "If pigs get too close, I'll be there."
    n "I'll herd them like her loyal dog and she'll reward me…"
    nvl clear
    n "Why does she have to entertain those worthless pigs? Why can't she look at me forever?"
    n "I probably disgust her. I'm an anomaly in her perfect world. My ugliness taints it and she hates me for it."
    n "She lives inside me like a disease and makes me sick with want."
    nvl clear
    "As I spiral over my thoughts, I reach my building. There are vines running up the sides and the walls thoroughly ruined from grime."
    "The light outside is flickering again, as if to mock my entrance." 
    "I unlock the door to the apartment and the first thing I do is step into the shower."
    "I watch the water flow down the drain, half expecting my irritation from today to be washed off with it."
    "Unfortunately for me, it seems to be stuck to my very soul and no amount of scrubbing can cleanse it from within me." 
    "I begin changing into my pajamas but am interrupted by a sudden moan. The upstairs neighbors think it's a perfect time to begin having excessively loud sex."
    "I hear a man's animalistic and barbaric grunting combined with obviously fake, pornographic moans from a woman."
    "All my pent up anger and frustration threatens to spill over as I'm forced to listen to the jarring sound of their skin slapping."
    "I saw the man once. We were both going down the elevator and I said hi to him, trying to be nice."
    "He looked me straight in the eyes and said nothing. Like I wasn't worth his time. Even though I was the one doing him a favor by being friendly." 
    "I fucking hate men. They are the most useless and entitled creatures on Earth."
    "I hope he has a heart attack and dies right on top of her."

    c "I'll just watch some TV…"
    "The TV distracts me for a while and they finally stop."
    "Or not."
    "There's an unmistakable noise of a bed creaking and it grates on my ears."
    ## screen shake c "SHUT THE FUCK UP!!!!!!!!!!!!"
    ## click of a door
    ## eloise walks in 
    "I turn around like a deer in headlights and see Eloise standing at the doorway with an amused look on her face."
    e "Hmm… you're preparing those pigs for my arrival, puppy?"
    "I perk up and nod, pleased at myself for being good for Eloise."
    c "Ah.. Yeah…. They were being loud."
    e "You don't seem to mind when we're being loud though…"
    "I let out a small chuckle from her teasing. My face feels hot with embarrassment and I shift in my seat."
    c "That's different."
    e "Of course it is."
    "Eloise showers for a few minutes and comes back in a lacey nightdress. She joins me on the couch and motions for me to lay my head on her lap."
    "All my emotions from today instantly wash away. Her thighs feel like home. I don't have to worry about a single thing as long as I'm with her."  
    "I love her. I love her. I love her."
    "She's all I need and ever will need."
    ## this is a little after that conversation, while they're watching TV.
    "I look up from the screen to steal a glance at Eloise but she's already staring at me with a grin."
    c "What's so funny?"
    e "I'm just remembering the look on your face when that guy yelled at you."
    e "Hehe… You looked so silly."
    c "..... Are you serious?"
    "She furrows her brows with feigned ignorance and scoffs. I know she knows why I was upset."
    e "What is it now? Did I hurt your fragile heart again?"
    "She's doing it. Downplaying my emotions and treating me like a bother."
    # she sits up 
    c "Fuck you, Eloise. I had a bad shift and wanted to spend time with you.  Or were you too busy showing off your tits to those pigs again?"
    "There's a familiar sharp sting on my face."
    e "Stop being so dramatic. You know it's quite literally my livelihood."
    e "I hate it when you cling onto me like some leech."
    "Before I can stop myself, I slap Eloise back with more force."
    c "I don't give a shit!!!!!! I bet you sneak off to meet with your stupid customers when I'm asleep and fuck them for money!"
    ##They're near the front door now
    "Eloise is rolling her eyes at me, looking like she'd rather be anywhere else but with me."
    e "Oh my god, now you're twisting my words! I'm leaving. Call me when you're normal."
    "She's going to cheat on me with someone. She's gonna leave me and I'm never gonna see her again."
    "I need to stop her.{w} I'll die before I let her leave." 
    "I grab her wrist with a rough grip."
    e "Let me go, you bitch!"
    "I'm cruel in my response. It makes my desperation for her to pay attention to me painfully obvious." 
    c "So you can fuck some guy? Whatever, slut. You're gonna to pretend he's me anyway."
    "Eloise frees herself and lunges at me before I have time to react. I end up on the wall, pinned against all her weight."
    "Her soft hands envelop my neck, squeezing with controlled force. It's accompanied by the sting of her stiletto nails that pierce into my skin."
    "My body forces me to gasp for air but I make no genuine attempt at escaping her grasp."
    e "You're nothing to me. You're just a dog for me to use."
    "I dig my blunt nails into her arms. Not to retaliate, but as a testament of my love."
    "If I go deep enough, the scars won't heal. I'll sew our puncture wounds together and we'll become one."
    c "You won't be able to hide them. You can try to cover it with makeup but everyone will know you're claimed."
    "I bare my teeth in a wild grin under her disgusted expression."
    c "You'll carry a reminder of me forever."
    "She chokes me harder and the room begins to spin."
    "Her beautiful hair is sticking to the sweat on her forehead. I can't help but revel at the fact that she looks so imperfect right now. I'm the only one who sees her like this."
    "My thoughts disappear as I focus on the pain. I feel blissfully high. Maybe I was made for this. To be choked and killed by Eloise."
    "I'd let her. Then I'd haunt her and make her kill herself. We'll be together in the afterlife."
    c "Nghh…."
    "The pain mixes with arousal to the point I can't tell the difference between the two. I let out a failed attempt of a moan that comes out as more of a whine."
    e "Pathetic mutt."
    "Eloise lowers her gaze to my neck and notices the blood slowly dripping down. Her pupils dilate, making her eyes go completely black."
    "She licks it, making sure not to miss a single drop. She looks proud."
    "She releases me and walks to our room, without a single look back to check on me. I drop onto the cold floor with a wheeze."
    "Something is seriously wrong with me."
    "I've been trying to get better. I have. I think God just made me wrong. God has made me need Eloise."
    "I even don't remember a time before her. Whoever I was before is long gone."
    "Now I'm just…{w=0.3} \"Property of Eloise.\""
    "The longer I think about it, the more I realize..."
    "Eloise is God."
    "She has provided me with a resurrection. A new life, in exchange for complete dedication and obedience to Her."
    "How foolish would I have to be to deny Her that small offering?"
    "I will submit. Accept Her wrath. Take whatever I'm given."
    "All She has to do is look at me."

    "Eventually, I get up from the floor. I had been laying there for what felt like an eternity."
    "I climb onto the bed, sheets warm from her body heat. Her back is turned towards me in cold indifference"
    "Please look at me."
    c "Goodnight..."
    e "Yeah."
    c "I love you."
    "She doesn't reply. She doesn't even turn her back."
    "I hate myself. I feel tightly wrapped up in shame."
    "I disappointed her."
    return

label tobecontinued:
    "I try to sleep but my mind drifts back to my childhood. Mom would leave me alone in the house for days on end."
    "I waited for her patiently like a good daughter. When she came back, she'd yell at me for anything that I did. I was constantly walking on eggshells with her."
    "All I wanted was for her to love me like a daughter."
    "I would hit myself to get her attention. She couldn't have any of her friends thinking she was a bad mom. All those snobby stay-at-home moms had nothing better to do than gossip."
    "My fondest memories are when we played together. I could pretend we were a loving family, like in the shows I watched when I was alone."
    "Eventually, hitting myself started feeling good. When I got in one of my \"moods\", I would beat the shit out of my head and thighs. It was the only thing in my life that I was truly in control of."
    "There was a huge fight on my 17th birthday. My only wish was for her to stay home with me and she couldn't even do that."
    "I was so over her shit. I pulled out a knife on her and she kicked me out like I wasn't her own flesh and blood."
    "She deserved it anyway. I hope she's dead."
    ## end of reminisce part
    "Carmilla shifted in her sleep and is now turned towards me. She looks so… vulnerable. Her face is relaxed and her mouth is slightly parted."
    "Her long eyelashes are fluttering. I think she's dreaming. I hope it's about me."
    "Seeing her in this state fills me with something I can't name."
    "Hatred? Love? Resent? I can't decide."
    # next day
    "I wake up to the blaring of my alarm. It reads \"1:00 PM\" in bold red, unforgiving font."
    "What the fuck? I'm so late, I could lose my job over it. Why didn't Eloise wake me up since we have the same shifts?????"
    "As I get dressed, I look at my reflection in the bathroom mirror. There's faint bruising around my neck that I gently trace my fingers over." 
    "Last night... My mind recalls the sweet feeling of her delicate hands squeezing the life out of me. I decide not to cover my neck and speedwalk to the bar, fueled by a weird combination of love and bitter hatred for the woman that runs my life."
    # Scene bg bar 
    "I walk by Eloise's table to get to the bar. Typical. She's already chatting it up with a customer."
    "This one is different though."
    "I feel a pang of fear rise up my chest as I analyze him from the bar. He has the face of a model and radiates confidence in an effortless manner that I hate him for."
    "I can overhear him buying the most expensive drinks off the menu. Someone's got daddy's money."
    "I'm seething with jealousy. I've probably stared at them too long to be considered normal and look like a creep. Maybe I could make some rumors about her… I would ruin her life so bad that I'm the only one she can go to."
    s "Hey, Carmilla!"
    "I quickly turn my head to look at the source of the noise."
    c "Hi, Ste.. phen."
    "My intonation makes it sound more like a question but I can't find it in myself to care."
    "There's not a part of me that cares for the man in front of me. He could drop dead right here in front of me and I would only be upset over the fact that I would have to cover his shift."
    s "Hahaha yup! Don't worry, you got it right."
    "Now I look like an idiot. Sorry Stephen. But your existence is too boring for me to even remember your name for longer than a few seconds." 
    s "Uh... is everything okay?"
    "Why is he looking at me like that.?"
    "Oh. Ohhhhh. The bruises."
    "I swell up with a sick feeling of pride and touch my neck"
    s "Is someone hitting you? You can tell me, I promise."
    c "It's not like that."
    s "Your boyfriend?"
    "This is getting ridiculous. He's treating me like I'm a hurt animal."
    c "It really is fine, don't worry."
    s "Hey. Hitting someone isn't real love. You don't have to defend him."
    "What the fuck? What does he know about real love? He knows nothing about me. He knows nothing about Eloise. He's too much of an idiot to understand how these bruises are proof that Eloise loves me."
    c "Shut the fuck up. You don't know anything about me."
    s "I'm just trying to help-"
    "I'm being unfairly mean but he needs to be taught a lesson."
    c "No. You're trying to be a fucking hero. I don't need your help."
    c "Stick your pathetic dick somewhere else and mind your own fucking business. I don't need saving."
    s "I… I'm gonna go."
    "He looks scared of me. Good."
    "He's out before I can even utter a response."
    "I start setting up my stations and feel a sticky residue under the surface of the table. That incompetent asshole didn't even clean properly."
    
    "After cleaning the counter, I look around to survey the amount of customers in the bar. My eyes wander and instinctively land on Eloise. She's close enough that I can hear her conversation."
    e "Hehe… You tease. Maybe I'll give you a kiss if you're good!"
    "She has to be testing me. There's no way she's not doing this on purpose. She's flirting with him in front of my face."
    "I need to do something."
    "My mind races with scenarios of me claiming her. Grabbing her arm and showing him my nail marks on her. Grinding against her plush thighs. Fucking her on the counter. My fingers inside her and making her scream."
    "No. I need to have her to myself. No one should be able to see her debauched and fucked out. It's a holy sight that only I am worthy of."
    "The men here are good-for-nothing pigs that will stick their hideous dicks in anything. Why should I give them the privilege of seeing us make love?"
    "It's hard to stay focused on work when all I can think of is Eloise. I keep on getting lost in fantasies that involve us having kinky sex."
    "God. I truly am hopeless."


    