label start_of_part_2:
    $ save_name = "Chapter 7 - Naomi"
    $ went_naomi = not player_apt
    $ goal2 = goal
    scene black with fade
    stop music fadeout 1.0
    $ renpy.pause(3)
    Nm "Wake up, sleepyhead!"
    if went_naomi:
        scene naomi_bedroom_day with fade
        s "(Credit to Ruikiredwolf on Steam for this image)"
    else:
        scene eckannabedroom4 with fade
    m "Morning already?"
    c "Ugh, what time is it?"
    show naomi normal with dissolve
    play music "mx/basicguitar.ogg"
    Nm "Time for breakfast."
    c "Do I even have time to make anything?"
    Nm smile "You were out so long I just got delivery instead."
    Nm normal "Besides, don't you have work today?"
    if job == "assistant":
        c "Oh yeah, I need to meet with Anna."
    else:
        c "Oh yeah, we need to continue solving the robbery."
    Nm smile "You got it!"
    if went_naomi:
        scene ecknaomiapt02 with fade
    else:
        scene eckkitchenx3 with fade
    Nm normal "I got you your favorite."
    m "I open the box in the kitchen."
    $ renpy.pause(1)
    c "Woah! You got me a steak?"
    show naomi smile with dissolve
    Nm "I know how much you love steak."
    c "Thank you! I love steak!"
    c "But, it feels weird having a steak for breakfast."
    Nm "I won't judge."
    Nm normal "And I don't think anyone else will."
    c "That's reassuring."
    m "I ate it quickly, because, c'mon, it's my favorite food."
    if "sex" in activities:
        Nm "I did have {i}a lot{/i} of fun last night."
        Nm sad "But unfortunatly, all good things must come to an end."
        c "Yeah, too bad."
    c "I'm still seeing you next time?"
    Nm smile "Of course."
    m "We got ready for work, then parted ways."
    play sound "fx/kiss.wav"
    m "But not before giving each other a kiss."
    stop music fadeout 1.0
    window show
    n "Naomi ended up not arriving on time."
    n "I could only conclude that she stayed after her shift. Again."
    n "Thankfully, she only stayed an hour after instead of much longer."
    n "We kept hanging out after work whenever we can, but we didn't have enough free time for anything major."
    window hide
    nvl clear
    window show
    if job == "police":
        n "Progress on the robbery was slow but steady. More and more clues were found until it was narrowed down to just ten possible suspects."
        n "After those ten, though, we got stuck."
        n "On the plus side, Naomi had little reason to stay after her shift, so we got to hang out more. It also helped that I was there to help with the paperwork."
    else:
        n "Me and Anna had to figure out how to mass produce the cure."
        n "For several months, there was nothing."
        n "Eventually we did discover a similar substance to the needed bacteria using lead, but because lead is toxic, we decided not to publish it."
        n "Maybe if we also had a way to protect the healthy cells, it would be possible."
    n "One day, we both got a day off, but because of bad weather, we couldn't do anything outdoors together."
    n "Until..."
    window hide
    nvl clear
    scene o with fade
    play sound "fx/door/doorbell.wav"
    $ renpy.pause(2)
    c "One second!"
    play sound "fx/door/door_open.wav"
    $ activities = [] #a list too long seems to cause problems, and I don't need this anymore
    show naomi normal with dissolve
    m "Naomi was carrying a large basket, intentionally covered with a large, white cloth so I could not see what was in it."
    Nm "Ready?"
    c "Ready for what?"
    Nm smile "The surprise. Today is the perfect day and we're both off."
    Nm "Just follow me."
    scene forest2 with fade
    play music "mx/funness.ogg"
    c "Ok seriously, where are we going?"
    show naomi smile with dissolve
    Nm "For some fun."
    Nm "We haven't done anything outdoors in months. I think it's time we do something big together."
    scene forest1 with fade
    c "Ok, now I'm getting worried. We're marching into the wilderness."
    show naomi normal with dissolve
    Nm "Don't worry, this path is very safe."
    c "How are you sure?"
    Nm smile "Because this leads to a different park. All the threats have been cleared."
    Nm "And if anything does happen, I'll protect you."
    c "That is reassuring."
    scene eckwildlands with fade
    Nm "We're here."
    c "It is beautiful."
    show naomi normal with dissolve
    Nm "I know, right?"
    if not went_naomi:
        Nm "Going back to Tatsu Park made me appreciate this world's natural beauty."
    c "How did you know to come here, though?"
    Nm "This isn't as well known as Tatsu Park, but some fliers may still come across it."
    Nm smile "That just means more space to ourselves, though."
    Nm "When I saw trees changing color, I thought it was awesome."
    if went_naomi:
        Nm "That's when I started to appreciate the natural beauty of this world."
    c "Wait, isn't it autumn?"
    Nm confused "It is, why?"
    c "Trees usually change color around this time of year. You see some of those red trees and yellow trees in the distance?"
    Nm "Yeah?"
    c "In the human world, this is not uncommon. In some places it happens every year."
    Nm normal "That's amazing!"
    c "Yeah, until winter, when the trees are bare. Then it gets despressing."
    Nm sad "Oh."
    c "But that's for another couple months. For now, let's enjoy nature."
    Nm normal "Good idea."
    c "What did you bring, anyway?"
    Nm shy "Oh right, I almost forgot."
    m "Naomi pulls out a blanket and asks me to help set it up."
    c "I think I know what it is."
    c "We're having a picnic."
    Nm smile "Bingo!"
    c "What did you bring?"
    Nm normal "Have a look for youself."
    m "I opened the basket and looked inside."
    image basket = "bg/picnic_basket.jpg"
    scene basket at Pan((0, 0), (0, 202), 4) with fade
    $ renpy.pause(4)
    s "(Credit to Jonathan Borba on Pexels.com for this image)"
    c "That's a lot of food for just two of us."
    c "But I thought you couldn't eat most of this. What are you going to eat?"
    Nm "Keep digging."
    m "I dig through the fruits and find that there is, in fact fish in there."
    m "There's also ham, beef, and bread."
    m "She even brought dessert."
    scene eckwildlands with fade
    c "You really came prepared, didn't you?"
    show naomi smile with dissolve
    Nm "You can never buy too much food."
    stop music
    m "Her comment brought back horrible memories of society after the solar flare."
    scene black with fade
    play sound "fx/heartbeat.ogg"
    $ renpy.pause(1)
    scene city with fade
    show reza annoyed with dissolve
    Rz "Did you hear the news?"
    c "I did."
    Rz "We now have to ration food."
    Rz normal "Eh whatever, I've got enough for myself."
    c "People are going to starve, Reza."
    Rz angry "People have already been starving before, [player_name]!"
    Rz annoyed "This will allow more people to survive, and the authorities have cracked down on stealing supplies."
    c "Then share some of your food with us."
    Rz amused "Everyone knows I'm too important to let starve."
    Rz "So no, I don't think I will."
    scene black with fade
    Nm "[player_name]?"
    play sound "fx/heartbeat.ogg"
    scene city with fade
    show reza normal with dissolve
    Rz "Well, I did warn Peter."
    c "What happened to him?"
    Rz "He kept throwing away his leftover food, rather than trying to save what little he was given."
    Rz amused "Now the dumbass got sick and died from not eating enough."
    c "..."
    c "I'm not going to pretend throwing away perfectly good food was a good idea."
    c "But you're mocking a dead person. Show some respect."
    Rz "Through fault of his own."
    scene black with fade
    $ uppercase = player_name.upper() #i can't use .upper() directly in the below statement for some reason. gotta declare a new variable
    Nm "[uppercase]!"
    $ del uppercase
    scene eckwildlands with fade
    show naomi concern with dissolve
    Nm "[player_name], are you alright?"
    c "Yeah, just some bad memories."
    play music "mx/movingon.ogg"
    Nm stern "I don't believe that."
    c "What do you mean?"
    Nm concern "You were putting you head in between your legs. That doesn't seem \"alright\" to me."
    Nm "Tell me what's going on."
    c "I don't really want to talk about it."
    Nm "Please try. For your sake."
    c "..."
    c "I'll try."
    c "I used to know Reza."
    stop music fadeout 1.0
    scene black with fade
    $ renpy.pause(2)
    scene eckwildlands with fade
    show naomi annoyed with dissolve
    c "So you see, Reza was always selfish."
    Nm "So let me get this straight..."
    Nm "While everyone else had to ration food and water, as well as medicine..."
    Nm "Reza was able to live without worry, and no one dared challenge him? How did he even get that much power?"
    c "Afraid so. And he got so powerful just by knowing the right people."
    play music "mx/schizophrenia.ogg"
    Nm angry "That little bitch!"
    m "Woah, I've never heard her swear ever. Not even mildly. She must be pissed."
    Nm "On second thought, maybe I'm glad Maverick killed him!"
    c "Naomi, I- {w=0.5}{nw}"
    Nm "He was nothing but a waste of oxygen!"
    c "Calm d- {w=0.5}{nw}"
    Nm "Calm down???!!! Do you realize what he's put you through? He single-handedly screwed over your people!" with vpunch
    Nm "And you just... forgive him after all that?"
    Nm "..."
    stop music fadeout 1.0
    Nm sad "..."
    play music "mx/funness.ogg" fadein 1.0
    Nm "I crashed out again, didn't I?"
    menu:
        "You did.":
            c "This is unusual."
            Nm "I think the stress is getting to me."
            c "But didn't you stop staying after your shift?"
            Nm "The Reza case was terrible."
            Nm "I guess the fear is still partially in me."
            c "I understand. Fearing for your life doesn't lead to rational thinking."
            c "And I'm not upset about Reza being dead, but I would've preferred his crimes come to light first."
            Nm normal "You managed to stay calm despite everything that's happened to you."
            c "I've seen so much that I'm not phased by anything anymore."
            Nm "Maybe some food will make you feel better."
            c "Right, the picnic."
            jump picnic
        "It's alright.":
            c "I understand. I can't say I blame you."
            Nm "Really?"
            c "When I started my mission, I didn't 'like' Reza per say, but I was hoping he would do his part and then we could leave."
            c "I was wrong. He became a murderer."
            Nm normal "That he did."
            Nm shy "Oh, I almost forgot why we came here."
            c "Right, the picnic."
            jump picnic
        "Our food is getting stale.":
            c "What about the picnic?"
            Nm "Right."
            jump picnic
    #campfire is a song for camping
    #snowflake would be a good winter song
    #spring can be used after winter
label picnic:
    m "I have eaten a lot of meat in the past, I decided it was probably time for healthier eating."
    m "So I made sure to get a bunch of fruit."
    m "I grabbed everything. A banana, strawberries, grapes, I cut up the pineapple into pieces, I got an apple."
    m "I didn't realize I grabbed so much fruit, that I was too full for bread or meat."
    Nm normal "Are you going to eat any of the meat?"
    c "No thanks, I'm feeling a little full."
    Nm smile "More for me!"
    hide naomi with dissolve
    m "Naomi, being the gentle giantess she is, ate a lot more than I could imagine. Even if I didn't stuff myself on fruit."
    show naomi smile with dissolve
    Nm "That hit the spot!"
    Nm "Wanna go for a walk?"
    menu:
        "Sure.":
            c "Sure, let's go!"
            jump walk
        "No thanks.":
            pass
    c "Nah, Id rather stay here and relax."
    Nm normal "Sure."
    m "Suddenly, the wind started to pick up."
    c "Ack!"
    Nm concern "You alright?"
    c "I'm fine, just some dust in my eye."
    Nm "You sure you're alright?"
    c "Yeah. It's just an inconvenience."
    m "I turn my back towards the wind so as to not get more dust."
    m "Then, using my shirt, I rub my eyes until I could open them both again."
    c "I should be OK now."
    Nm normal "Good."
    c "So now what?"
    Nm "Wanna play a game?"
    c "I suppose you didn't bring anything?"
    Nm "No, but I was hoping you had something."
    c "I didn't bring anything either."
    c "How about I spy?"
    Nm confused "What's I spy?"
    c "It's a game the kids back home loved to play."
    c "You look around you and think of any object."
    c "Then, you say \"I spy with my little eyes...\" and then give a hint about the object."
    c "For example, I could say \"I spy with my little eyes, something yellow,\" and then you would have to guess what object I am thinking. Which in this case is a banana."
    Nm normal "Seems simple enough."
    jump game
label game:
    #yes yes i just mostly copied code from that Sb bastian breach game, cry about it
    stop music 
    play sound "fx/woosh4.ogg"
    image eyesnaomi = "eyesNaomi.png"
    $ activities.append("i spy")
    show eyesnaomi at Pan ((500, 0), (0, 0), 0.7)
    show roundb1 at Pan ((-500, 0), (0, 0), 0.7)

    with dissolvemed

    $ renpy.pause (2.0)

    hide eyesnaomi
    hide roundb1

    with dissolvemed
    play music "mx/sprite.ogg" fadein 1.0
    c "I'll start simple, so you get the idea."
    Nm "Alright."
    c "I spy with my little eyes..."
    $ player_score = 0
    $ naomi_score = 0
    menu:
        "Something big and grey.":
            Nm "It has to be me, right?"
            c "It is."
        "Something tall and green.":
            Nm confused "Hmm, is it a tree?"
            c "Yep."
    c "Like I said, I'll start simple."
    $ naomi_score += 1
    c "Now it's your turn."
    Nm normal "I spy with my little eyes... something white and big."
    menu:
        "The clouds.":
            Nm smile "That's right."
            $ player_score += 1
        "The picnic blanket.":
            Nm blank "No. I was thinking of the clouds."
            Nm "The blanket isn't even the biggest thing here."
            c "It's bigger than most other blankets I've seen."
            Nm "Oh."
        "The snow on the mountain.":
            Nm blank "No. I was thinking of the clouds."
            c "Oh."
    Nm normal "This is fun. Let's do another round."
    c "Of course."
    play sound "fx/woosh4.ogg"
    show eyesnaomi at Pan ((500, 0), (0, 0), 0.7)
    show roundb2 at Pan ((-500, 0), (0, 0), 0.7)

    with dissolvemed

    $ renpy.pause (2.0)

    hide eyesnaomi
    hide roundb2

    with dissolvemed
    c "I spy with my little eyes..."
    menu:
        "Something purple.":
            Nm "Is it the grapes?"
            c "Nope. I was thinking about the mountain."
            Nm blank "You know mountains aren't actually purple, right? They just look like that because we're very far away."
            c "Does it still count?"
            Nm "Ok, Ok you got me."
        "Something hot.":
            Nm "The sun?"
            c "Yep. Very hot."
            Nm "What else could fit?"
            c "True."
            $ naomi_score += 1
        "Something that can fly.":
            Nm smile "Me!"
            c "Good guess, but no."
            show naomi confused with dissolve
            c "I was talking about that."
            m "I point to something that looks like a bird, but is not of a species I recognize."
            Nm normal "I didn't see it, but you got me."
    Nm normal "My turn!"
    Nm "I spy with my little eyes...  something rich."
    menu:
        "You.":
            Nm smile "Gotcha! It was the soil."
            c "You really do like your trick questions on top of surprises."
            Nm "To be honest, I got that from Anna."
        "The soil.":
            Nm surprised "..."
            $ player_score += 1
            Nm "How did you know?"
            c "I know you too well, it's never the obvious option."
            c "You love surprises."
    play sound "fx/woosh4.ogg"
    show eyesnaomi at Pan ((500, 0), (0, 0), 0.7)
    show roundb3 at Pan ((-500, 0), (0, 0), 0.7)

    with dissolvemed

    $ renpy.pause (2.0)
    show naomi normal
    hide eyesnaomi
    hide roundb3

    with dissolvemed
    c "I spy with my little eyes..."
    if anna_cured:
        m "Suddenly, someone came to us."
        show naomi normal at right with move
        show anna normal flip at left with easeinleft
        if job == "assistant":
            An smirk flip "My favorite human..."
            c "I'm also the only human still alive."
            An "And you're still my favorite one."
        else:
            An "Ah, the human. I didn't expect to see you here."
            c "Neither did I."
        c "What are you doing here?"
        An normal flip "I'm trying to get away from society for a bit."
        An face flip "Even after all this some members of the council want me locked up."
        An disgust flip "They can't actually do much, but those sons of bitches are really annoying."
        An "What are YOU doing here?"
        Nm stern "Do you mind? We're trying to play I spy together."
        An face flip "Fine, I'll go somewhere else."
        show anna face with dissolve
        hide anna with easeoutleft
        show naomi stern at center with move
        Nm "Even with her cancer being cured, Anna is still Anna."
        if job == "assistant":
            c "She was actually nice to me."
            Nm normal "Well, you are her assistant."
        c "Let's just continue..."
        Nm normal "Sure."
        c "I spy with my little eyes..."
    menu:
        "Something with text.":
            m "Naomi looks around for quite a little bit before pointing to something and saying something."
            Nm "Is it that sign?"
            $ naomi_score += 1
            c "That's right!"
            Nm smile "There were only so many options around here."
            c "Fair point."
        "Something beautiful.":
            Nm "Is it one of us?"
            c "Nope."
            Nm confused "What?"
            c "First of all, that's two guesses."
            Nm blank "Oh."
            c "Second of all, I was thinking of nature. I said someTHING, not someONE."
            Nm stern "That was a trick question. Hardly fair."
            c "I got that from you."
            Nm normal "Touché."
    Nm "I'm ready to stop after this. How about you?"
    Nm "I think so too."
    Nm "I spy with my little eyes..."
    Nm smile "Someone cute and smart."
    menu:
        "You":
            Nm "I was thinking you, actually."
            c "But this can apply to you as well."
            Nm normal "I guess so."
        "Me":
            Nm "Bingo."
            $ player_score += 1
    stop music fadeout 1.0
    Nm normal "Well, that was fun."
    c "Who won?"
    Nm "The score is [naomi_score] me, [player_score] you."
    if player_score > naomi_score:
        Nm blank "Looks like you won."
        c "No hard feelings?"
        Nm normal "Of course not. Good game."
        c "Good game."
    elif naomi_score > player_score:
        Nm smile "Looks like I won!"
        c "Remember, I was going easy on you."
        c "I'll get you next time."
        Nm normal "Did you have fun, though?"
        c "I did."
    else:
        Nm "So it's a tie."
        c "I'll get you next time."
        Nm smile "We'll see about that."
        c "Good game."
        Nm "Good game."
    jump dusk
label walk:
    play music "mx/sprite.ogg"
    $ activities.append("walked")
    scene forest2 with fade
    m "We decided to take a short walk back towards where we came, until we got to the outskirts of the forest."
    c "Will our picnic spot be safe?"
    show naomi normal with dissolve
    Nm "It's a quiet town, I don't expect anything to happen."
    Nm smile "And I could always buy another basket and blanket in the worst case scenario."
    c "True, you aren't struggling financially."
    Nm "That's an understatement."
    $ renpy.pause(2)
    Nm normal "By the way, there used to be a grocery store near here."
    c "There was?"
    Nm "Yeah. There was another store further from the town that sold products cheaper, for those willing to go there."
    Nm sad "Unfortunately it was prone to flooding and had to shut down."
    m "Naomi looks at a building."
    Nm "Yep, it's been roped off."
    c "Can we look inside?"
    Nm stern "It's roped off for a reason, [player_name]."
    c "I meant through the window."
    Nm shy "Oh."
    hide naomi with dissolve
    m "We look through the one window that has not been blocked off."
    scene storex at Pan ((0, 0), (0,184), 2.0) with fade
    c "Oh wow, I see why it was abandoned."
    Nm "Yeah. Just empty shelves now."
    c "I might've done this with Lorem in another timeline."
    Nm "What makes you think that?"
    c "My dreams. It was something about a treasure hunt."
    c "I believe he almost drowned."
    Nm "That's terrible!"
    c "I had to save him."
    Nm "You really are a hero, [player_name]."
    c "I do hear that all the time."
    Nm "It's true!"
    scene forest2 with fade
    show naomi normal with dissolve
    Nm "I found something else."
    c "What did you find?"
    Nm "A sign on the floor. It probably broke off." #use soundloop for second channel
    c "What does it say?"
    Nm "\"Warning! Do not proceed past this point. The treasure hunt has concluded and there is nothing more to find. Danger ahead!\""
    c "Yep, it was definitely about the treasure hunt."
    c "Somehow we didn't see this sign, and we thought it was a good idea to go in the building anyway."
    Nm "I'm glad both of you are alright now."
    Nm sad "What if Lorem actually drowned?"
    c "I don't know what I would've done."
    c "I-I don't want to think about it."
    Nm normal "Don't think about what could've happened, think about what actually happened."
    Nm smile "You saved his life, and that's more important."
    c "Thank you, Naomi."
    c "I think I've had enough walking for today."
    Nm normal "Me too. Let's head back to our picnic."
    stop music fadeout 1.0
    scene black with fade
    $ renpy.pause(1)
    scene eckwildlands with fade
    play music "mx/funness.ogg"
    show naomi stern with dissolve
    Nm "Oh. Bad news."
    c "What?"
    Nm "Ants. They got into our food."
    Nm "We'll have to throw it all out after all."
    m "The memories start coming back, but Naomi brought me closer and gave me a hug before I could do anything."
    Nm "No. I'm not letting this happen again."
    c "I'm sorry, Naomi. Bringing up wasting food brings back those memories."
    Nm normal "We don't have to waste them, then."
    c "We don't?"
    Nm "They can decompose. There's no shortage of food for us dragons, nor the human, but we can feed this to the environment."
    Nm "We can compost the food and return the nutrients back to the environment."
    c "That... actually makes sense. I completely forgot about that, and I studied biology."
    Nm smile "Don't worry, sometimes even {i}I{/i} forget stuff I should know."
    c "But didn't you major in finance?"
    Nm normal "I did, but our schools have to teach the basics of all subjects."
    Nm "Now help me bury all this."
    hide naomi with dissolve
    stop music fadeout 1.0
    window show
    n "We spent the rest of our day burying all of our food."
    n "Naomi definitely overbought, but I did not have the heart to tell her."
    n "At least we can feed the soil."
    window hide
    nvl clear
    jump dusk
label dusk:
    scene black with fade
    $ renpy.pause(2)
    play music "mx/amb/night.ogg"
    scene eckwildlands2 with fade
    m "It was getting late, so we decided to head back."
    m "Then, a question popped in my head."
    c "Hey, Naomi, how would you feel about us living together permanently?"
    show naomi smile with dissolve
    Nm "Yes! Yes! Yes! I would live to live with you!"
    m "Naomi comes closer and hugs me in excitement."
    Nm "I thought you would never ask!"
    m "I return the hug."
    m "At this point, Naomi realizes that she got way too excited and starts taking deep breaths."
    Nm slsmile "*inhales* {w=2}{nw}"
    Nm "*exhales* {w=2}{nw}"
    Nm smile "Sorry, it's just..."
    Nm "I've been wanting to ask you, but I never had the courage."
    c "It's fine. And to be honest, I think we should've done this earlier."
    Nm normal "You're right, we probably should have."
    c "I will need a few days to pack up before I do move anywhere."
    Nm "Are you moving with me?"
    c "I did say yours was nicer, did I not?"
    Nm "That you did."
    m "Naomi wraps her wings around me."
    Nm sad "By the way, I'm sorry for freaking out earlier."
    Nm "You shouldn't have had to deal with someone like Reza."
    c "Like I said, it's alright. He threatened your entire world, so I don't blame you at all."
    Nm normal "I'm glad you think so."
    Nm "It's getting late, let me escort you back."
    Nm sad "We both have work tomorrow."
    scene np5 with fade
    c "I'll see you soon, Naomi."
    Nm "See you, [player_name]! Good night!"
    play sound "fx/flap1.ogg"
    $ renpy.pause(1)
    m "And there she goes, flying back to her apartment."
    m "I'll have to start packing up tomorrow."
    stop music fadeout 1
    scene black with fade
    $ renpy.pause(3)
    if job == "assistant":
        jump anna_second_player_day
    else:
        jump bryce_second_player_day