label final:
    stop music fadeout 1.0
    scene black with fade
    m "A week later, we were both ready to live together."
    $ renpy.pause(3)
    if went_naomi: #i hope the game doesn't forget this because i don't feel like making yet another update and this is an important variable that wasn't used for a long time
        scene ecknaomiapt01 with fade
        play music "mx/elegant.ogg"
        show naomi normal with dissolve
        Nm "You know, I'm glad you decided to move in with me."
        c "Thanks. Your apartment is so much nicer."
        Nm smile "You've said it before."
        c "But it's true."
        Nm normal "I guess I can see where you're coming from. Yours doesn't have a balcony."
        c "Or even a TV. Yours is also more spacious than mine."
        Nm "That too."
        Nm "What happened to your old apartment anyway?"
        c "I leased it back to the council."
        c "I told them I would rather live with you."
        Nm smile "One day someone will live in the apartment of our savior."
        c "Don't flatter me."
    else:
        scene o with fade
        play music "mx/elegant.ogg"
        show naomi normal with dissolve
        c "Thanks for deciding to come live with me, Naomi. I know my apartment isn't like yours."
        Nm "I like it."
        c "Really?"
        Nm "Yeah. It's not the most spacious, but I think we can make this work."
        Nm smile "Also, I brought something from my apartment."
        m "She opens one of her suitcases and pulls out her movie collection."
        c "You brought movies? Awesome. But I don't have a TV."
        Nm "That's why I ordered you one. I also ordered a DVD player."
        m "DVD? I haven't heard that term since the flare."
        Nm "Now we can watch movies together much more easily."
        c "Naomi, remember when you said you didn't deserve me?"
        Nm normal "Yeah?"
        c "I can say the same to you."
        Nm smile "You really are sweet."
        c "Aww, Thanks!"
        c "When does it arrive?"
        Nm normal "Tomorrow."
        Nm smile "And we've been having really quiet, slow days, so I get out early next time."
        c "So that means... we can set it up tomorrow and have movie nights."
        Nm "Bingo."
    c "By the way, can I ask you something?"
    Nm normal "Of course."
    #$ del persistent.test
    #Nent.test = "true"
    if job == "police":
        c "What's going to happen to Dramavian?"
        Nm "His lawyer convinced the judge to accept an insanity plea."
        Nm "So he is going to the city's mental hospital."
        c "I see."
        c "I can't exactly say I'm surprised. But what I want to know is: Why did Dramavian admit to the crime?"
        Nm "He assumed others would support him."
        Nm smile "Imagine the look on his face when he discovered how wrong he was."
        c "I see why he was considered to be insane."
        if went_naomi:
            $ persistent.PN = True
            $ path_chosen = "a police officer and stayed in Naomi's apartment."
        else:
            $ persistent.PP = True
            $ path_chosen = "a police officer and stayed in your own apartment."
    else:
        c "Is there any place in this town that's perfectly flat and undeveloped simultaneously?"
        Nm confused "Why do you ask?"
        c "We need somewhere to build the nuclear reactor."
        Nm normal "You figured it out?"
        c "Ipsum mainly did, but yes."
        c "The wires from the city are ready, and soon the particle accelerator will be too."
        Nm concern "I heard nuclear energy is quite dangerous, though."
        c "According to Ipsum, they're actually quite safe. Modern reactors have many safety features."
        c "It's just that if something does go wrong, it goes REALLY wrong. But I'm not worried."
        Nm normal "That's good."
        if went_naomi:
            $ persistent.AN = True
            $ path_chosen = "Anna's assistant and stayed in Naomi's apartment."
        else:
            $ persistent.AP = True
            $ path_chosen = "Anna's assistant and stayed in your own apartment."
    c "By the way, remember the surprise I told you about?"
    Nm "Yes?"
    m "I pull out a small box from my pocket."
    c "This is it."
    Nm smile "A gift? For me?"
    c "Open it!"
    play sound "fx/unwrap.mp3"
    s "(Credit to Pixabay.com for this sound.)"
    $ renpy.pause(1)
    Nm crysmile "A wedding ring?"
    c "Naomi... Will you marry me?"
    Nm "Yes! YES! YES! I will marry you!"
    Nm blank "I hope I didn't get too exited."
    c "Not at all. I can in fact understand."
    Nm crysmile "Thank you! I will marry you."
    stop music fadeout 1.0
    scene black with fade
    window show
    play music "mx/One-World.opus" 
    n "It was a huge wedding!"
    n "I invited a lot of people, with the ones I knew getting front seats."
    if job == "police":
        n "Bryce was especially happy for me!"
    else:
        n "Anna was especially happy for me!"
    window hide
    nvl clear
    window show
    n "For our honeymoon, we did, in fact, decide to explore other lands. Naomi rented a boat headed towards the west."
    n "After a couple of months on the boat, we found a new, undiscovered continent."
    n "This continent had a totally different culture. Even the species of dragons looked nothing like back home."
    n "The news back home will be interested to hear this."
    n "This was Naomi's dream. She got to not only explore the world like she originally wanted, but also do it with me."
    n "I had fun too. We even brought back a souvenir so we never forget it."
    window hide
    nvl clear
    stop music fadeout 1.0
    jump endings_check
label endings_check:
    $ renpy.pause(2)
    play sound "fx/system.wav"
    $ path1 = "__"
    $ path2 = "__"
    $ path3 = "__"
    $ path4 = "__"
    $ paths_seen = 0
    if persistent.PN:
            $ path1 = "PN"
            $ paths_seen += 1
    if persistent.PP:
            $ path2 = "PP"
            $ paths_seen += 1
    if persistent.AN:
            $ path3 = "AN"
            $ paths_seen += 1
    if persistent.AP:
            $ path4 = "AP"
            $ paths_seen += 1
    $ endings_seen = str(path1 + " " + path2 + " " + path3 + " " + path4)
    s "Congratulations on your wedding, [player_name]!"
    s "For this path, you have chosen to become [path_chosen]"
    s "There are four major paths like this. You have currently found [paths_seen]"
    if paths_seen == 4:
        s "There is no more major content to see. But maybe you can find minor dialogue changes?"
    else:
        s "Try again with the other paths."
    s "Total endings seen: [endings_seen]"
    #AP, PP, AN, PN for assistant/police and player/naomi
    s "This is the end. Thank you for playing A Solitary Life! - DragonEmperor."
    jump ml_main_menu