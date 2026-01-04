
# Declare characters used by this game. The color argument colorizes the
# name of the character.

define mc = Character("[mc_first_name]", color="D14900")
define bus = Character("bus-kun", color="44AEB3")
define goddess = Character("Megami", color="FFC0CB")


# Transitions
define medium_dissolve = Dissolve(0.5)
define big_dissolve = Dissolve(1)
define fadehold = Fade(1.0, 1.0, 1.0)


#Style
style multiple2_say_window:
    variant "small"
    xsize 450
    background None

style block1_multiple2_say_window:
    variant "small"
    xalign -0.2

style block1_multiple2_say_window:
    variant "small"
    xalign -0.1

style block2_multiple2_say_window:
    variant "small"
    xalign 0.5

style multiple2_say_window:
    xsize 640
    background None

style block1_multiple2_say_window:
    xalign 0.2

style block2_multiple2_say_window:
    xalign 0.8

style multiple2_namebox:
    xpos 20

style multiple2_say_dialogue:
    xpos 40
    xsize 560

#End Style

# The game starts here.

label start:

    # Presentation and basic inputs
    python:
        mc_first_name = renpy.input("What's your name? (Default: Kyori)")
        mc_first_name = mc_first_name.strip() or "Kyori"

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    # chapter 1 - part 1

    mc "{i}I had a very difficult childhood...{/i}"
    mc "{i}My family not only was very poor but also very dysfunctional.{/i}"

    scene roof_1
    with medium_dissolve

    mc "{i}By the time I was a teenager, I had already suffered all kinds of abuse: Physical, mental, sexual you name it.{/i}"
    mc "{i}Those things... they broke me.{/i}"

    scene roof_2
    with medium_dissolve

    mc "{i}But something inside me was still fighting... Like a flame.{/i}"
    mc "{i}Because of that flame, somehow, I made my life work. Got an amazing job, almost became rich and I even found love.{/i}"
    
    scene roof_3
    with medium_dissolve

    mc "{i}Unfortunately, after a decade, even that flame started to vanish... My life became completely empty and I... completely alone.{/i}"
    mc "{i}I don't have a family anymore. I don't have friends. My girlfriend, the last person I trusted, told me she cheated on me in the day I was going to propose{/i}"
    mc "{i}And then I even lost my thrill to work, to build things... Which led me to quit my jobs.{/i}"

    scene roof_4

    mc "{i}I lost all my reason to keep going and locked myself on my room for months...{/i}"

    scene roof_5

    mc "{i}And months turned into years...{/i}"

    scene roof_6

    mc "{i}And those years made me lost track of time.{/i}"

    scene roof_7

    mc "{i}I knew it was game over but I kept trying and trying to find an exit for that hell I was living.{/i}"

    scene roof_8
    
    mc "{i}Until all the money I had saved along those years vanished.{/i}"

    scene roof_9
    with medium_dissolve

    mc "{i}I can't work, I cant go out and I dont even have money to sustain my shutin lifestyle anymore.{/i}"
    mc "{i}This is my game over... I finally lost to myself.{/i}"

    scene roof_10

    mc "{i}I wish I had a second chance, you know?{/i}"
    "{size=-15}vrumm...{/size}"

    scene roof_11

    mc "{i}One that I could do things differently.. Actually enjoy my life.{/i}"
    "{size=-10}beeeep!{/size}"
    mc "{i}Maybe even feel the taste of food again... Feel alive once more.{/i}"

    scene roof_12
    with medium_dissolve

    mc "{i}But who am I kidding, I would probably fuck things up again.{/i}"
    "beep beeeeeep"
    mc "{i}If I was capable of doing that I would've done it already.{/i}"

    scene bus_1

    mc "{i}So what was the issue all along? Me? My environment? My memories?{/i}"
    mc "{i}Could I have ch-{/i}{nw=0.3}"
    "{size=+10}{b}BEEEEP!{/b}{/size}{nw=0.3}"


    scene bus_2

    mc "CAN YOU STOP?? I'M IN A MIDDLE OF A PERSONAL MO- WHAT??"
    bus "hii!!!"
    mc "Shouldn't it be truck-kun??"
    bus "he's on his day off"
    mc "How are you fly-"

    scene white_screen 

    scene black_screen with fadehold

    # chapter 1 - part 2
    
    "..."
    mc "That's it: I died."
    mc "Killed by a magic bus."
    mc "What now? Am I going to wake up in some goddess lap or something?"

    # scene white_screen
    # scene scene on the ground 

    scene heaven2
    mc "{i}Uhhhh... My head... Did I got drunk last night?{/i}"
    scene heaven3
    mc "{i}I cant get up. I'm going to sleep for the entire day.{/i}"
    scene heaven4
    mc "..."
    scene heaven6
    mc "{i}How am I supposed to sleep with all that light?{/i}"
    scene heaven7
    mc "{i}It seems my headache magically stopped.{/i}"
    scene heaven8
    mc "{i}And it seems I can't remember what happened last night...{/i}"
    scene heaven9
    mc "{i}I... I should be dead I... think...?{/i}"

    goddess "Hey, you, finally awake"

    scene heaven11
    mc "Wha-"
    scene heaven12

    goddess "Hello human!"

    scene heaven13
    mc "Oh shi-"

    scene heaven14
    mc "H-hello..."
    scene heaven15
    mc "{i}Yeah I totally died. No way a human being can sustain those two planes without breaking their back.{/i}"
    mc "{i}DAMM those are big{/i}"

    scene heaven16
    goddess "You must be very confused right now."

    scene heaven17
    mc "{i}Imagine resting my face on those montains of hapinness{/i}"

    scene heaven18
    goddess "So I am here to guide you."

    scene heaven19
    mc "{i}Guide me do that cleavage{/i}"

    goddess "{i}Is it easier for you if we speak here?{/i}"
    mc "{i}Yeah, its much more co-{/i}"

    scene heaven20
    mc "Oh......"
    
    scene heaven21
    "..."
    
    scene heaven23
    mc "S-so... Where am I? Did I die?"
    
    scene heaven22
    goddess "Yes! You died violently by being smashed by a bus then faling through 4 floors and then you got hit by another car and this car exploded and you catch fire and the-"
    
    scene heaven20
    mc "Ok... I... Got the image."

    scene heaven22
    goddess "Happy to help!"

    scene heaven20
    mc "So... What now?"

    scene heaven22
    goddess "Oh, sorry! I got carried on... First, let us change to a more open space..."
    scene heaven_1
    pause 0.3
    scene heaven_2
    pause 0.3
    scene heaven_3
    pause 0.3
    goddess "Ahem..."
    
    scene heaven_4
    goddess "Mortal! Your poor soul have suffered so much throught your life but you always kept your hopes up."
    goddess "Even when you did not have any strength left, you still wanted a help. A chance to live."
    scene heaven_5
    goddess "So me, the goddess of hope, decided to present you this chance!"
    
    scene heaven_7
    mc "Why? Did I did anything special or something besides having hope?"

    scene heaven_6
    goddess "Oh, no. I simply love when people keep holding hope for something and then they achieve it.. I can feel their happiness. It's my favorite human feeling!"

    scene heaven_9
    mc "So your goal is to send me back to my world so I can fullfill my hopes and then give you pleasure?"

    scene heaven_8
    goddess "Almost... I am not sending you back to your world... I will send you to a different one!!"

    scene heaven_11
    mc "Another world? Can it be like those from animes? With magic and stuff?"

    scene heaven_10
    goddess "That was my intent!"

    scene heaven_7
    mc "Oh! So those worlds really exist, huh?"

    scene heaven_12
    goddess "They didn't at first but after so many humans started hoping for it to exist I decided to create it.."
    scene heaven_13
    goddess "And also, people find heaven boring... Looks like humans can't survive if all their needs are fullfiled, they need to fight for it because if not, they wither."
    scene heaven_14
    goddess "So me and other gods decided to create some new worlds to send people after they die."

    scene heaven_16
    mc "Hmmm..."
    scene heaven_17
    mc "So, what's my goal going to be? Do I need to kill the {b}Maou-sama{/b}?"
    
    scene heaven_15
    goddess "No no, don't worry about that. I've already summoned people to do this... although we already know it does not make much difference."

    scene heaven_11
    mc "So it doesn't matter if I kill him or not?"

    scene heaven_10
    goddess "Precisely!!"

    scene heaven_11
    mc "Why? Ins't he going to destroy the world?"
    
    scene heaven_10
    goddess "Do you want the short explanation or the long one?"
    
    menu:
        "The short one, the past doesn't matter much.":
            goddess "I already summoned people to take care of that, do not worry."
            goddess "So your duty with me is nothing but one: {b}Do as you please{/b}."
            
            mc "Do as I please? That's it? I can just go and explode things if I want?"

            goddess "You were the one who asked for the short explanation, mortal... But yes, I will only interfere if the world gets close to it's destruction."

        "The long one, I would like to learn about where I'm going to live.":
            goddess "Then, allow me to explain:"
            goddess "After the first demon king's demise, the hero died with him and the human king decided to take over the world as it's new emperor."
            goddess "He neglected the church and got killed by the pope that decided that it was time to unify the world's religion by force... Killing thousands in the proccess."
            goddess "A hero had to kill the pope to stop it and bring peace. But he decided to take the pope's place and act as a godsend. With that power he decided to exterminate the demon race.. Which was innocent."
            goddess "Because of that, a demon king emerged and killed the hero... Then, after a while, he got drunk on power and so the cice repeats itsef..."
            goddess "The issue was never a single person... it is the human nature."
            goddess "Humans fight for their own happiness above everything. And since nothing will ever be enought, madness takes control."

            mc "So... What's the reason to keep summoning people to solve these problems if you know they will not be solved?"

            goddess "To keep the world in movement. If we let one king reign without anyone standing against him... The world will certainly face it's end."
            goddess "Its the same with your world. What do you think that would happen if those maniacal kings and dictators were not stopped?"
            goddess "They rather want to see the world turn into a nuclear wasteland than get their pride hurt."

            mc "That is painfully true... But with all that I still don't know my pourpose."

            goddess "My only command to you in this new reincarnation is: {b}Do as you please{/b}."
            goddess "Follow your dreams, build a family, conquer the world, become the new demon king or the hero that slays him. It is up to you."
            goddess "My most important duty is to guarantee that the human world do not destroy itself, besides that I only watch and hope for the best!"

            mc "That was a deeper explanation than I was expecting... I still can't believe this is happening."

            goddess "Do not worry, mortal. You will have plenty of time to think and decide what to do."

    mc "Ok... Thanks. And what about the magic stuff? Can I choose my skills?"

    goddess "You do not need to choose a skill right now, mortal."
    goddess "In this world skills are obtained by effort. Magic can be mastered by simply training it. Divine powers can be controled by having faith and so on..."
    goddess "I will bless you just in case but you need not worry about that since soon you will understand the perks of being favored by the gods."
    goddess "Oh... It seems our time here has reeched an end. I hope my explanations were enought."

    mc "They were great but I still have so many questions... Like which power is the strongest? Does race impact in the magic? THERE'S OTHER RACES???"

    goddess "Where the fun would be on having all the answers thrown on your face when the world begs to be understood by you, mortal? Would you rather read a book?"
    goddess "Alas, I hope you find your happiness this time, mortal. I bid you farewell and wish you the best of luck!"

    return
