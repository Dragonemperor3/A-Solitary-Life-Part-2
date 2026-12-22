label anna_second_player_day:
    scene o4 with fade
    m "I woke up a little earlier than usual."
    c "I have to work on that cure today."
    c "I quickly got breakfast, then headed over to the lab."
    scene facin with fade
    play music "mx/anna4.ogg"
    m "Here I am again. I'm dreading another day of making zero progress."
    #nuclear fusion ipsum, MC wonders why they didn't try that at home, question will be answered; not enough energy to start the reaction due to the flare
    play sound "fx/knocking1.ogg"
    $ renpy.pause(2)
    An "One sec!"
    play sound "fx/door/door_open.wav"
    $ renpy.pause(0.5)
    show anna b normal with dissolve
    An "Oh, [player_name]. I didn't expect to see you this early. Your shift doesn't start for another 20 minutes."
    c "Is this a bad time?"
    An smirk b "Actually, no. Someone else is here, and he has a surprise."
    c "A surprise huh?"
    scene testingroom with fade
    show anna normal b flip at left with dissolve
    show ipsum normal at right with dissolve
    c "Ipsum?"
    Ip happy "I bet you weren't expecting me, were you?"
    c "You can say that again."
    An "I bet you're wondering why he's here."
    Ip "I've cracked the code!"
    c "What code?"
    Ip "The gold problem."
    c "You found an alternative to the bacteria we need?"
    Ip "Even better! I've figured out how to make gold from mercury."
    c "No way!"
    An smirk b flip "It's true. Let him explain it."
    Ip normal "Do you know how heavy elements were created?"
    menu:
        "I actually do.":
            Ip happy "Good, than you know about nuclear fusion."
            Ip "I've figured out how to artificially create our own supernova, by fusing mercury into gold."
        "I've thought about it, but I don't know.":
            Ip think "When a massive star goes supernova, it collapses under its own gravity."
            Ip "The immense pressure causes protons and electrons to combine into neutrons, which then, along with more protons, slam into atomic nuclei."
            Ip happy "That results in heavier elements like iron, silicon, and in some cases, gold."
            An face b flip "Get to the point."
            Ip "I've figured out how to fuse mercury into gold."
        "I thought they were just there.":
            Ip sad "Oh, how naive, [player_name]..."
            Ip "These elements weren't \"just there.\""
            c "How did they appear then?"
            Ip think "When a massive star goes supernova, it collapses under it's own gravity."
            Ip "The immense pressure causes protons and electrons to combine into neutrons, which then, along with more protons, slam into atomic nuclei."
            Ip happy "That results in heavier elements like iron, silicon, and in some cases, gold."
            An face b flip "Get to the point."
            Ip "I've figured out how to fuse mercury into gold."
    Ip "More specifically, I can add a neutron to mercury and it will decay into gold in just 3 days."
    An face b flip "But that costs more energy than our grid can handle, does it not?"
    Ip "That's why we can also fuse hydrogen into helium to produce more electricity than ever."
    Ip "We'll never have a shortage of electricity again."
    An normal b flip "Amazing."
    m "I wonder why we didn't try that at home."
    c "Wow, how did you figure this out?"
    Ip normal "I looked at the PDA. It gave me instructions on how to do it."
    Ip happy "And since I have a minor in physics, I understood the instructions."
    Ip sad "The only flaw is that we will need to borrow a ton of energy from our grid to start the reaction."
    m "That's why we couldn't do that at home."
    c "That would've been good to have for the comet."
    Ip normal "Actually it wouldn't, because we wouldn't have had enough time to build a reactor before the impact."
    Ip happy "We should have more than enough fresh water to boil."
    An face b flip "Boiling water? How lame."
    Ip "It sounds lame, but it's pretty damn efficient."
    m "This was a surprise to be sure, but not an unwelcome one."

    jump second_day_end
label bryce_second_player_day:
    play music "mx/detective.ogg"
    scene hatchery with fade
    m "We are back at the orphanage. I remember what Bryce said."
    m "Look over the same evidence multiple times, you may have missed something."
    show bryce normal b with dissolve
    c "So, Chief, let me go over what we know so far."
    c "1. The thief stands on four legs. {w=1} \n2. The thief is short. {w=1} \n3. The thief likes to hang out at the park."
    Br smirk b "You're not a bad detective, [player_name]!"
    c "Ok... so who are our current suspects?"
    Br "Kalinth, Katsuharu, and Remy."
    Br "Let's bring them in for questioning."
    c "Remy? He wouldn't be the kind of dragon to do that."
    Br stern b "Looks can be deceiving, [player_name]. Plenty of times a friend turned out to be a criminal."
    Br sad b "It's never easy to say to the people the culprit was close to."
    m "He can't be serious. First Reza, now Remy? I don't know if I can handle having two people I knew as criminals."
    Br "I'm sorry, did I ruin the mood?"
    menu:
        "Yes.":
            Br "Then I'll get back on track."
            Br "If it's any consolation, I feel the same way about Kalinth. She's on our force."
            m "It was not."
        "No.":
            Br normal b "That's good, but we have to move on."
        "Yes, but this is important.":
            Br "Then I'm sorry you had to find out this way."
    Br normal b "I'll bring them over here."
    scene black with fade
    $ renpy.pause(1)
    scene hatchery with fade
    show bryce normal b flip at left with dissolve
    show kalinth normal at right with dissolve:
        xalign 1.1 
    show katsu normal with dissolve:
        center 
        xalign 1.3
    show remy normal at right with dissolve:
        xalign 1.4
    Br normal b flip "We'll ask them questions one at at time."
    Br "Kalinth, where were you on August 16 at 11:06 am?"
    scene black with fade
    stop music fadeout 1.0
    $ renpy.pause(3)
    play music "mx/detective.ogg" fadein 1.0
    scene hatchery with fade
    show bryce normal b flip at left with dissolve
    show kalinth normal at right with dissolve:
        xalign 1.1 
    show katsu smile with dissolve:
        center 
        xalign 1.3
    show remy normal at right with dissolve:
        xalign 1.4
    Br "Ok, you are all free to go!"
    Ry smile "Thank you, Bryce!"
    hide kalinth with moveoutright
    hide katsu with moveoutright
    hide remy with moveoutright
    show bryce normal b flip at center with move
    Br stern b flip "Everyone has plausible alibis. We need more evidence."
    c "Chief, if you don't mind, can I go to the park and clear my head?"
    Br "I do not. But be sure to come back soon!"
    scene town2 with fade
    play music "mx/spearhead.mp3" fadein 1.0
    c "I must be missing something. Who else can the evidence fit? One of them must be lying."
    c "But who?"
    scene park2 with fade
    m "While thinking, I decided to go North, back to the park I was with Naomi."
    m "That's when I saw someone familiar."
    show dramavian normal with dissolve
    m "That statue..."
    m "Or maybe it's not a statue. It didn't move or speak last time I was here, but it seems too realistic to be a fake."
    c "Hello?"
    Dr "..."
    m "I decide to try touching it."
    play sound "fx/growl.ogg"
    m "He just growled at me. This confirms that he is alive."
    c "Can you please come with me? I'm with the police!"
    Dr "(No)"
    m "He talked! Quietly, but he talked!"
    m "I'm getting distracted by his speaking. He refuses to cooperate, which is suspicious. He also matches the current major evidence. Quadrupedal, short, and likes this spot in the park."
    m "Just then, I heard a voice."
    Br "[player_name], are you here?"
    m "It's Bryce!"
    c "I'm over here chief!"
    show dramavian at right with move:
        xalign 1.5
    show bryce stern b flip at left with moveinleft
    Br "It's been two hours! Where have you been?"
    c "I think I may have found another suspect."
    Br brow b flip "Who?"
    c "This orange dragon. I swear I heard him speak."
    Br stern b flip "Nonsense. That guy never moves or speaks."
    c "I thought so too, until I heard him speak."
    Br brow b flip "Really?"
    Br "Hello?"
    Dr "..."
    $ not_punched = True
    label wakeup:
        menu:
            "Punch the dragon." if not_punched:
                m "I don't think either this dragon nor Bryce will be happy."
                $ not_punched = False
                jump wakeup
            "Wave your hands in front of the dragon's eyes.":
                m "The dragon flinches."
            "Clap in front of the dragon's eyes.":
                m "The dragon flinches."
    Br "He moved!"
    c "Now do you believe me?"
    Br stern b flip "I believe you now. Please, come with us."
    Dr "..."
    m "It took some convincing before he would talk."
    $ renpy.pause(1)
    Br "Sir, where were you on August 16 at 11:06 am?"
    m "Neither of us were prepared for the answer."
    Dr "I was trying to protect myself from the murderer, I think his name was Reza?"
    Br brow b flip "Reza? He's been dead for months."
    Dr "That's what he wants you to think."
    Dr "He's still out there, somewhere. I just know it."
    Br stern b flip "..."
    Br "Where exactly where you at that time?"
    Dr "I was along Draco and Tatsu."
    c "That's where Adine's apartment is."
    Br "Did you steal a wallet?"
    Dr "Yes."
    m "It looks like we solved the mystery. But the question remains: why would he admit to it?"
    Br "Why, though?"
    Dr "I already told you, Reza is still out there somewhere. I needed money for a bunker."
    m "I made my first arrest as a police officer."
    jump second_day_end
label second_day_end:
    scene black with fade
    stop music fadeout 0.5
    $ renpy.pause(2) 
    scene np5 with fade
    play music "mx/amb/night.ogg"
    c "That was a long day!"
    $ went_naomi = not player_apt
    if job == "assistant":
        c "Being a scientist was a lot more difficult than the labs I did in school."
    elif job == "police":
        c "Being an officer takes quite a mental toll on me. I was not prepared to find a conspiracy nut."
    else:
        s "Error"
    scene o3 with fade
    if went_naomi:
        c "I don't have the energy to start packing tonight. I'll have to wait until next time."
    c "Maybe tomorrow morning, I can call Naomi and hang out during our lunch break."
    $ renpy.pause(1)
    stop music fadeout 1
    scene black with fade
    $ renpy.pause(2)
    scene o4 with fade
    m "Another day. I should call her before leaving for work."
    play sound "fx/ringback.ogg" loop
    s "(Credit to bigsoundbank.com for this sound.)"
    stop sound
    play sound "fx/phonepickup.ogg"
    $ renpy.pause(1)
    Nm "Hello?"
    c "Hi Naomi! It's [player_name]!"
    Nm "Oh, [player_name]! How are you?"
    c "Fine, but work has been tiring. Do you want to meet at the café during our lunch break?"
    Nm "I would love that! Same time as usual?"
    c "Same time."
    Nm "I'll see you there!"
    c "You too! Bye Naomi!"
    play sound "fx/phonepickup.ogg"
    c "Time for breakfast."
    if job == "assistant":
        m "After breakfast, I went to the lab. I was quite exited to meet with Naomi today. She makes work much more exiting."
    else:
        m "After breakfast, I went to the police station. I was quite exited to meet with Naomi today. She makes work much more exiting."
    scene black with fade
    $ renpy.pause(2)
    scene cafe with fade
    play music "mx/shoal.ogg"
    show naomi b smile with dissolve
    Nm "There you are, [player_name]!"
    c "I see you beat me this time."
    Nm "Now we're even."
    show naomi b smile at right with move
    if job == "police":
        show adine giggle flip at left with moveinleft
        Ad "It's the two heroes!"
        Nm shy b "I'm no hero... I was just doing my job."
        Ad "But you are! You found my wallet! And arrested the culprit."
        "???" "Adine! We're on a schedule."
        Ad normal flip "Sorry Boss!"
        Ad "Sorry, I can't keep talking."
    else:
        show adine normal flip at left with moveinleft
        Ad "Welcome back, you two!"
        c "I'm still sorry that you got robbed."
        Ad sad flip "Yeah... I'm tight enough on budget as is."
        Nm sad b "Let's change the subject..."
        Ad normal flip "Good idea!"
    Ad "What can I get you two?"
    Nm normal b "I'll have the usual."
    menu: 
        "Chicken sandwich":
            $ order = "sandwich"
        "Tomato soup":
            $ order = "soup"
        "The fish":
            $ order = "fish"
    Ad flip "Coming right up!"
    show adine normal with dissolve #make her face left before leaving
    hide adine with moveoutleft
    show naomi normal b at center with move
    c "Do you remember when you asked me what my goals were?"
    $ goal = goal2
    if goal == None:
        Nm "Yeah. You said you didn't know yet."
    else:
        Nm "Yeah. You said you wanted to [goal]."
    c "You have good memory."
    Nm smile b "Thanks."
    c "Anyway, after giving it more thought, I want to add a second goal."
    Nm blank b "Oh? What is it?"
    c "I want to stay with you. Together, we can do anything."
    Nm smile b "..."
    Nm "Really?"
    c "Yes. We've been living seperately for so long."
    if went_naomi:
        c "I know I said I wanted to stay with you, but with work, I don't have time to pack up."
        Nm normal b "Don't worry. We can move in when you're ready."
        c "Thanks."
    else:
        Nm blank b "Moving is a long process, and I'm not sure I'm ready to leave my old home."
        c "Take your time. I'll even help you say goodbye."
        Nm normal b "Thanks."
    m "Adine showed up with our orders."
    show naomi normal b at right with move
    show adine normal flip at left with moveinleft
    m "She puts down our orders, Naomi getting the fish, and me getting the [order]."
    c "Thanks, Adine!"
    Nm "Thanks!"
    Ad giggle flip "You're welcome!"
    show adine giggle with dissolve
    hide adine with moveoutleft
    show naomi normal b at center with move
    if job == "assistant":
        Nm normal b "Did you make any progress with Anna?"
        Nm shy b "Wait, that came out wrong. I meant with the lab."
        c "We actually did, but only because Ipsum helped us."
        Nm confused b "Ipsum? Why does that name sound familiar?"
        c "He is the mail-dragon's roomate."
        Nm normal b "Oh yeah. I remember. The other biologist."
        Nm "Doesn't he also have a degree in physics?"
        c "He does. He has a minor, but that was useful in finding a new energy source."
        Nm smile b "A new energy source? Now this I wanna hear!"
        c "Listen up, here's what Ipsum taught me:"
        scene black with fade
        stop music
        $ renpy.pause(2)
        scene cafe with fade
        play music "mx/shoal.ogg"
        show naomi normal b with dissolve
        Nm normal b "Very interesting! I did not know humans could create an artificial sun."
    else:
        c "Now that Dramavian is awaiting trial, what's going to happen?"
        Nm normal b "Well, I'm sure you noticed Adine got her wallet back."
        c "I did. And I'm glad she did."
        c "I heard she wasn't doing well financially."
        Nm sad b "She's not. I like to support her every time I come here."
        c "But I meant more of what's going to happen to Dramavian. Is he going to jail?"
        Nm normal b "We don't know yet. Someone said he's more likely to be put in an insanity ward, in the big city."
        c "I see."
    show naomi normal b at right with move
    show adine normal flip at left with moveinleft
    Ad "How is everything?"
    Nm "Great! We're ready for the bill!"
    Ad "Coming right up!"
    show adine normal at left with dissolve
    hide adine with moveoutleft
    show naomi normal b at center with move
    Nm "I got the bill."
    $ activities = []
    menu:
        "Thanks, Naomi.":
            $ activities.append("not paid bill")
            Nm "No problem."
        "Let me handle it.":
            $ activities.append("paid bill")
            image badge =  "cr/naomi_badge.png" #there is no naomi surprised b, so I had to overlap sprites to give the illusion of such. It should be unnoticable though.
            show badge at center
            Nm surprised b "Are you sure?"
            c "Don't worry about it. You've spent a lot on me, let me return the favor."
            Nm normal b "Thank you."
            hide badge
        "Wanna split it?":
            $ activities.append("split bill")
            Nm "I'm fine with that."
    c "By the way, next time, I want to do something for you."
    Nm smile b "What?"
    c "It's a surprise."
    Nm blank b "I walked right into that one."
    Nm normal b "But I guess I can't be mad that you used my own words against me." 
    c "Aren't our shifts starting soon?"
    Nm blank b "They are. We should hurry up."
    c "I'll call you later with more details."
    Nm normal b "Thank you for suggesting this, [player_name]. I had a lot of fun."
    c "No, thank YOU for everything."
    Nm smile b "Aww. I don't deserve you, you know that?"
    Nm normal b "I'll wait for your call."
    c "Thanks. I'll talk to you after work."
    window show
    stop music fadeout 0.5
    if "split bill" in activities:
        n "We asked Adine for seperate checks, and we each paid our own."
        n "We even split the tip."
    elif "not paid bill" in activities:
        n "I was starting to feel manipulative."
        n "She spent so much on me already."
        n "Maybe during my next surprise, I can make up for it."
    else:
        n "Naomi left before I did."
        n "I paid the bill and gave Adine a tip."
    window hide
    nvl clear
    stop music fadeout 1.0
    scene black with fade
    $ renpy.pause(1)
    if job == "assistant":
        jump anna_post_lunch_break
    else:
        jump bryce_post_lunch_break
label anna_post_lunch_break:
    play music "mx/anna3.ogg"
    scene testingroom with fade
    show anna normal b flip at left with dissolve
    show ipsum normal at right with dissolve
    c "You said a burst of energy is needed to start a nuclear reaction?"
    Ip happy "That's correct!"
    c "How is our grid doing? Has it recovered?"
    Ip "Oh, it has recovered for sure!"
    Ip sad "But I found another problem..."
    An face b flip "Now what?"
    Ip "Our grid does not have enough power to handle the start of the reaction AND power the town."
    Ip "Sacrifices will have to be made."
    An "I already said that."
    c "Can't we use a battery?"
    Ip "I thought of that too. No battery can discharge fast enough."
    c "How much power do we need?"
    Ip "At minimum? 200 Megawatts."
    Ip "We live in a small town, so our grid only gets a few MW."
    Ip "Actually, now that I mention it, even if the entire grid was directed towards the lab, we still wouldn't have enough power."
    An "All that progress for nothing."
    An disgust b flip "But I guess that's part of being a scientist."
    c "Not for nothing, Anna. We'll figure this out. We always have. We will form that bacteria."
    An normal b flip "You're right, [player_name]!"
    Ip think "Do you remember why we needed to make a fusion reactor?"
    menu:
        "Yes":
            pass
        "No":
            Ip "We need enough power to create artificial gold."
    An "Why can't we build more generators?"
    Ip "Because we do not have any room to place them. The power plants never needed to produce massive power until now, so they were built small."
    An "What about borrowing energy elsewhere?"
    Ip happy "That works too. We can use energy from the city to power the reactor."
    c "Why can't we just use their energy permanently to power our particle accelerator?"
    An face b flip "That would strain THEIR power grid."
    c "Good point."
    c "If it takes 200MW, why do we need to only use power temporarily?"
    Ip normal "Because starting a reaction doesn't take much total energy, but it has to be released in a very short amount of time."
    m "We kept arguing all day that we didn't get any work done."
    jump final
label bryce_post_lunch_break:
    play music "mx/treetops.mp3"
    scene office with fade
    show bryce normal b with dissolve
    Br "Now that you made your first arrest, do you know what to do next?"
    c "I fill out a report?"
    Br smirk b "Correct!"
    Br normal b "You also got to read him your Miranda rights."
    c "That's right. You remind the arrestee that he or she has a right to a lawyer."
    c "I saw you say that to Dramavian."
    m "Who knew that American laws and culture would still dominate in the past, 65 million years before the country existed?"
    if persistent.trueending:
        m "I guess the scientists who worked on the dragons were also Americans."
    Br "Surprisingly, he refused a lawyer."
    c "Really? Why?"
    Br "We don't know, but one psychologist believes he's so confident that he can defend himself."
    Br laugh b "Which is the worst thing you can do in this situation."
    c "He's definitely going to lose the trial."
    Br "It gets better. To show how dumb of an idea it is, if a LAWYER gets in legal trouble, they don't defend themselves. They hire another lawyer to defend them."
    c "So he's screwed then."
    Br "That's an understatement."
    Br normal b "The prosecution is so confident that he believes he doesn't even need the full stack of evidence. He believes Dramavian will incriminate himself."
    Br "The only question here is what his sentence will be."
    c "It sounds like he lacks common sense."
    Br laugh b "Most criminals do. They do something stupid and get caught."
    Br "I can count on one paw the number of criminals who were more careful to not leave behind evidence."
    c "Really? They can't all be that dumb."
    Br "You'd be surprised."
    m "We kept talking all day about the history of the town's police. I learned a lot about the legal system."
    jump final
#change this to something else later, maybe the lawyer thing