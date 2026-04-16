# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define nose = Character("???", color = "#000000")

define rom = Character("Rowino", color = "#6f00ff")
define iva = Character("Ivano", color = "#00a123")
define mik = Character("Mik", color = "#f300e7")
define ale = Character("Alexio", color = "#f00050")
define serg = Character("MR. Sergio", color = "#0400ec")
define name_p = Character("[player_name]", color = "#f10000")
define tu = Character("Me", color = "#f17500")
define ina = Character("Iñaki", color = "#0054f0")
define figue = Character("Figue", color = "#00256b")
define fer = Character("Fernando", color = "#f04400")
define ala = Character("MR. Alain", color = "#3d9900")
define viv = Character("Viviana", color = "#009959")

define splasho = "splasho.png"
define splasht = "splasht.png"



label splashscreen: 

    scene black # Fondo negro de base
    with Pause(0.5)
    show splasho with dissolve 
    with Pause(2.5)
    hide splasho with dissolve

    show splasht with dissolve 
    with Pause(3.0)
    hide splasht with dissolve

    return


#escena para 4 personas
define p1 = Position(xalign=0.1, yalign=1.0)
define p2 = Position(xalign=0.35, yalign=1.0)
define p3 = Position(xalign=0.65, yalign=1.0)
define p4 = Position(xalign=0.9, yalign=1.0)

#escena para 2 personas
define p5 = Position(xalign=0.25, yalign=1.0)
define p6 = Position(xalign=0.7, yalign=1.0)

#escena para 3 personas
define p7 = Position(xalign=0.2, yalign=1.0)
define p8 = Position(xalign=0.5, yalign=1.0)
define p9 = Position(xalign=0.8, yalign=1.0)

transform habla:
    zoom 1.0

    on show:
        linear 0.12 zoom 1.12

    on replace:
        linear 0.12 zoom 1.0




# The game starts here.

label start:

    stop music fadeout 1.5

    scene black
    with fade

    show chapone
    with dissolve

    pause 2.5

    hide chapone
    with dissolve

    scene black 

    voice "voices/n_01.mp3"

    "Its your first day at Tepeyac."


    ### escena negra 

    play music "Spring_colors.mp3"
    $ renpy.music.set_volume(0.4, channel="music")

    $ renpy.music.set_volume(2, channel="voice")  # sube voces

    



    scene fondouno

    show asuno at center


    tu "New place… hope I can adapt."

    ### escena

    hide asuno 
    show asdos at center, habla

    voice "voices/d_01.mp3"

    serg "Here are the general classrooms, over there the laboratories, and at the back the administrative area."

    voice "voices/d_02.mp3"

    serg "Tepeyac is a demanding school, but if you stay organized, you wont have any problems."

    hide asdos
    show asuno at center

    voice "voices/n_02.mp3"

    "(He stops.)"

    hide asuno  
    show asseis at center, habla

    voice "voices/d_03.mp3"

    serg "By the way, whats your name?"

    hide asseis
    show asuno at center
    
    $ name_p = renpy.input("Write here your name:")

    if name_p == "":
        $ name_p = "          "

    name_p "Im [name_p]"

    hide asuno
    show asdos at center, habla

    voice "voices/d_04.mp3"

    serg "Alright, [name_p]"

    voice "voices/d_05.mp3"

    serg "Stay here for now, I need to take care of another matter."

    hide asdos 

    voice "voices/n_03.mp3"
    
    "The professor leaves, leaving you alone in the hallway."

    voice "voices/n_04.mp3"

    "Nearby, you see a group of girls talking quietly and you approach them."


    show ma at p5

    show ab at p6

    "..."

    hide ab
    
    show al at p6, habla

    voice "voices/alexio_01.ogg"
    nose "Hi, are you new?"
    

    hide al
    show ab at p6

    
    
    menu: 
        "Yes, I just arrived today.":

            hide ma
            show mo at p5, habla 

            voice "voices/mik_un.mp3"

            nose "You can stay with us if you want."

            hide mo 
            show ma at p5

        "Yes?":

            hide ma
            show mp at p5, habla

            voice "voices/mik_un.mp3"

            nose "You can stay with us if you want."

            hide mp  
            show ma at p5

    name_p "Thanks."

    hide ma
    show mp at p5, habla

    voice "voices/mik_01.mp3"

    mik "Im Mik."

    hide mp
    show ma at p5

    hide ab
    show al at p6, habla

    voice "voices/alexio_02.ogg"
    ale "And Im Alexio."

    hide al 
    show ab at p6

    hide ma 
    show mp at p5, habla

    voice "voices/mik_02.mp3"

    mik "Ummm, Alexio, Im going to the bathroom. Take her to meet Ivano and Rowino."

    hide mp 
    show ma at p5

    hide ab
    show al at p6, habla

    voice "voices/alexio_un.ogg"
    ale "Okey, come"

    hide ab
    hide ma 

    scene black

    voice "voices/n_05.mp3"

    "Alexio takes you to the others"

    scene fondodos

    show ab at p7
    show iz at p8
    show rj at p9

    "..."

    stop music

    play music "Somethings_ wrong.ogg"
    $ renpy.music.set_volume(0.4, channel="music")

    $ renpy.music.set_volume(3, channel="voice")  # sube voces

    voice "voices/n_06.mp3"

    "The atmosphere feels tense."

    hide ab
    show ad at p7, habla

    voice "voices/alexio_03.ogg"
    ale "Okay, let me introduce you to…"

    hide ad
    show ab at p7

    hide rj
    show rk at p9, habla

    voice "voices/rowino_01.mp3"

    rom "Hi, Rowino… from the hygiene department."

    hide rk
    show rj at p9

    hide iz
    show ig at p8, habla

    voice "voices/ivano_01.mp3"

    iva "Hey, Ivano, also from hygiene."

    hide ig 
    show iz at p8

    name_p "Nice to meet you."

    voice "voices/n_07.mp3"

    "The atmosphere still feels tense."

    name_p "Sorry if I ask..."

    name_p "But you seem a bit uncomfortable."

    hide iz
    show ig at p8, habla

    voice "voices/ivano_02.mp3"

    iva "Its just that…, people have been talking about us."

    hide ig 
    show iz at p8

    hide rj
    show rk at p9, habla

    voice "voices/rowino_02.mp3"

    rom "And not in a good way."

    hide rk
    show rj at p4
    show iz at p3
    show ab at p2
    show mc at p1, habla

    voice "voices/mik_03.mp3"

    mik "Mmm..., Im back."

    hide mc 
    show ma at p1

    menu:

        "Tell me, I promise I wont say anything.":

            show mi at p1 
            hide rj
            show rl at p4, habla

            voice "voices/rowino_03.mp3"

            rom "They took a photo of Ivano and me in the laboratory."

            hide rl
            show rj at p4
            hide mi 
            show ma at p1 


        "If you want, you can trust me.":

            show mm at p1 
            hide rj
            show rl at p4, habla

            voice "voices/rowino_03.mp3"

            rom "They took a photo of Ivano and me in the laboratory."

            hide rl
            show rj at p4
            hide mm
            show ma at p1

        "Well, its up to you if you want to tell me.":

            hide rj
            show rl at p4, habla 

            voice "voices/rowino_03.mp3"

            rom "They took a photo of Ivano and me in the laboratory."

            hide rl
            show rj at p4

    hide mm 
    show ma at p1 

    hide iz
    show ig at p3, habla

    voice "voices/ivano_03.mp3"

    iva "They edited it to make it look like something that never happened."

    hide ig 
    show iz at p3

    name_p "What exactly are they saying?"

    hide iz
    show ig at p3, habla

    voice "voices/ivano_04.mp3"

    iva "They say we broke some very expensive materials."

    hide ig 
    show iz at p3

    name_p "And is that true?"

    hide rj
    show rh at p4, habla

    voice "voices/rowino_04.mp3"

    rom "Of Course No, We were just organizing them."

    hide rh
    show rg at p4, habla

    voice "voices/rowino_05.mp3"

    rom "The problem is that the rumor grew too much."

    hide rg 
    show rj at p4

    hide iz
    show ig at p3, habla

    voice "voices/ivano_05.mp3"

    iva "People point at us"

    hide mc
    show mi at p1

    hide ig 
    show iz at p3

    hide rj 
    show rg at p4, habla

    voice "voices/rowino_06.mp3"

    rom "Besides, I have a very heavy academic load. Ive always been a top student, and this could affect my reputation."

    hide rg 
    show rj at p4

    hide mi 
    show ml at p1, habla 

    voice "voices/mik_04.mp3"

    mik "People dont think about the damage they cause."

    hide ml 
    show mi at p1 

    hide iz
    show ig at p3, habla

    voice "voices/ivano_06.mp3"

    iva "Now we avoid going into the laboratory."

    hide ig 
    show iz at p3

    hide rj 
    show rg at p4, habla

    voice "voices/rowino_07.mp3"

    rom "Yeah, we dont want them to take another photo and edit it again."

    hide rg 
    show rj at p4

    hide ab 
    show ah at p2, habla

    voice "voices/alexio_04.ogg"

    ale "Yeah, thats not fair."

    hide ah
    show af at p2

    name_p "This isnt right."

    name_p "This shouldnt be happening."

    "..."

    name_p "If you want, I can help you find out who did all this."


    hide rj
    hide iz

    show ii at p3
    show ri at p4

    #aqui cambian de expresion

    hide mi 
    show ml at p1, habla

    voice "voices/mik_05.mp3"

    mik "It wont be easy."

    hide ml 
    show mi at p1 

    hide af 
    show ah at p2, habla

    voice "voices/alexio_05.ogg"
    ale "But youre not alone"

    hide ah
    show af at p2

    voice "voices/n_08.mp3"

    "Rowino and Ivano look at each other with a bit of hope."

    hide ri 
    show rk at p4, habla

    voice "voices/rowino_08.mp3"

    rom "Thank you… really."

    hide rk
    show ri at p4

    hide ii
    show ig at p3, habla

    voice "voices/ivano_07.mp3"

    iva "We just want the truth to be known."

    hide ig 
    show ii at p3

    "..."

    hide ii 
    hide ri
    hide af 
    hide mi
    hide ma 

    stop music
     
    scene black

    voice "voices/n_09.mp3"

    "You agree to help. The photo only involves two people, but the damage has already spread."

    jump chapter2


label chapter2:


    scene black
    with fade

    show chaptwo
    with dissolve

    pause 2.5

    hide chapone
    with dissolve


    scene black

    scene pasillo

    play music "Long_Highway.wav"
    $ renpy.music.set_volume(0.4, channel="music")

    $ renpy.music.set_volume(2, channel="voice")  # sube voces
    
    show mn at p1
    show ab at p2

    voice "voices/n_10.mp3"

    " After what happened, you decide to talk to those who can help you think clearly."

    hide mn
    show mp at p1, habla

    voice "voices/mik_06.mp3"

    mik "If the photo was taken in the laboratory, that already says a lot."

    hide mp
    show mn at p1

    name_p "Why?"

    hide mn
    show mp at p1, habla

    voice "voices/mik_07.mp3"

    mik "Because that laboratory can only be used by the medical department, and only at certain times."

    hide mp
    show mn at p1

    hide ab
    show al at p2, habla

    voice "voices/alexio_06.ogg"

    ale "That means not just anyone could have taken the photo."

    hide al
    show ab at p2

    name_p  "Then... it had to be someone from the medical department."

    name_p "Are you sure it was in the laboratory?"

    hide mn 
    show ml at p1, habla

    voice "voices/mik_08.mp3"

    mik "Yes. I recognize the background, the tables, and the equipment."

    hide ml
    show mn at p1

    hide ab
    show al at p2, habla

    voice "voices/alexio_07.ogg"

    ale "Besides, that day only Rowino and Ivano were working there… and someone else had to be nearby."

    hide al
    show ab at p2

    "..."

    hide ab
    hide mn 

    #aki ya empiezan el menu xd

    default classroom601_done = False
    default classroom602_done = False
    default yardbench_done = False
    default techno_done = False

    stop music

    jump investigation_menu

label investigation_menu:

    play music "Fields_of_Your_Mind.wav"
    $ renpy.music.set_volume(0.4, channel="music")

    $ renpy.music.set_volume(2, channel="voice")  # sube voces

    scene pasillo

    if classroom601_done and classroom602_done and yardbench_done and techno_done:
        stop music
        jump continuar_cap2


    menu:
        "Where should I go to investigate?"

        "Classroom 601" if not classroom601_done:
            $ classroom601_done = True
            jump classroom601_scene

        "Classroom 602" if not classroom602_done:
            $ classroom602_done = True
            jump classroom602_scene

        "Bench in the schoolyard" if not yardbench_done:
            $ yardbench_done = True
            jump yardbench_scene

        "Technology Room" if not techno_done:
            $ techno_done = True
            jump techno_scene

label classroom601_scene:

    scene salondos

    show ma at p7
    show aa at p9
    show na at p8

    "..."

    voice "voices/n_11.mp3"

    "You talk to a student from Vivianas classroom."
    
    name_p "Youre in the same class as Viviana, right? Have you heard anything?"

    hide na 
    show nb at p8, habla

    voice "voices/ina_01.mp3"

    ina "Yeah. I mean… she talks a lot."

    hide nb
    show na at p8

    hide aa 
    show al at p9, habla

    voice "voices/alexio_08.mp3"

    ale "About what exactly?"

    hide al 
    show am at p9

    hide na
    show nb at p8, habla

    voice "voices/ina_02.mp3"

    ina "Mostly gossip. Shes always talking about other people, spreading stuff."

    voice "voices/ina_03.mp3"

    ina " Not my problem though, I dont really care."

    hide nb
    show na at p8
    
    hide am
    show al at p9, habla

    voice "voices/alexio_09.mp3"

    ale "Did you ever hear the names Rowino or Ivano?"

    hide al
    show am at p9

    hide na
    show nb at p8, habla

    voice "voices/ina_04.mp3"

    ina "Yeah. More than once"

    hide nb
    show na at p8

    hide ma 
    show mk at p7, habla

    voice "voices/mik_15.mp3"

    mik "Thats enough."

    hide mk
    show mj at p7

    hide am
    show ac at p9, habla

    voice "voices/alexio_10.mp3"

    ale "Thank you Iñaki"

    hide ac
    hide mj
    hide na



    jump investigation_menu

label classroom602_scene:

    scene salonone

    show aa at p9
    show fa at p8
    show ma at p7

    "..."

    voice "voices/n_12.mp3"

    "You approach a student who usually stays near the laboratory."

    name_p "Did you notice anything unusual that day?"

    hide fa
    show fb at p8, habla

    voice "voices/fe_01.mp3"

    fer "Ah… yeah, I did see something strange that day."

    hide fb
    show fa at p8

    name_p "What did you see?"

    hide fa
    show fb at p8, habla

    voice "voices/fe_02.mp3"

    fer "I saw Viviana around there. She was walking by with her phone, you know."

    voice "voices/fe_03.mp3"

    fer " And you know shes always comparing herself to Rowino and Ivano… and talking badly about them."

    hide fb
    show fa at p8

    hide ma
    show mp at p7, habla

    voice "voices/mik_09.mp3"
    
    mik "Are you sure it was her?"

    hide mp 
    show ma at p7

    hide fa 
    show fd at p8, habla

    voice "voices/fe_05.mp3"

    fer "Completely. I swear it on Red Dead—"
    

    hide fd
    show fc at p8

    hide ma 
    show ml at p7, habla

    with hpunch

    voice "voices/mik_10.mp3"

    mik "OK, FERNANDO."
     

    hide ml
    hide fc
    hide aa

    jump investigation_menu

label yardbench_scene:

    scene banca

    show aa at p9
    show sa at p8
    show mr at p7 

    voice "voices/n_17.mp3"

    "You look for another student who knows about school social networks."

    name_p "Do you know who spread the photo?"

    hide sa 
    show sb at p8, habla

    voice "voices/s_01.ogg"

    figue "Eh Yes, the first person who shared it was Viviana."

    hide sb
    show sa at p8

    hide mr
    show mspp at p7, habla

    voice "voices/mik_12.mp3"

    mik "Ahhh who?"

    hide mspp
    show mr at p7

    hide sa
    show sb at p8, habla

    voice "voices/s_02.ogg"

    figue "Is in Tepegram."

    hide sb
    show sa at p8

    menu:

        "And did your hair disappear too?":

            hide sa
            show sc at p8, habla

            with hpunch

            voice "voices/s_03.ogg"

            figue "GET OUT."
            
            hide sc 
            show sd at p8


        "What happened to your hair?":

            hide sa
            show sc at p8, habla

            with hpunch

            voice "voices/s_03.ogg"

            figue "GET OUT."
           
            hide sc 
            show sd at p8

    scene black

    #poner foto o yoq se

    "It was the first account that appeared."

    name_p "Maybe I should check my phone later"


    jump investigation_menu

label techno_scene:

    scene tecno

    show aa at p4
    show pa at p8 
    show ma at p1

    voice "voices/n_13.mp3" 

    "You enter the technology classroom."

    hide pa
    show pe at p8, habla

    voice "voices/alain_01.mp3"

    ala "Whats going on?"

    hide pe
    show pa at p8

    name_p "We wanted to ask you about an image thats been circulating around the school."

    hide pa
    show pe at p8, habla

    voice "voices/alain_02.mp3"

    ala "Ive already seen it"

    voice "voices/alain_03.mp3"

    ala " Its clearly edited."

    hide pe
    show pa at p8

    hide ma
    show mh at p1, habla

    voice "voices/mik_11.mp3"

    mik "Edited how?"

    hide mh
    show ma at p1

    hide pa
    show pe at p8, habla

    voice "voices/alain_04.mp3"

    ala "With software we use in class"

    voice "voices/alain_05.mp3"

    ala "Also, it was uploaded from a school computer."

    hide pe
    show pa at p8

    hide aa
    show ak at p4, habla

    voice "voices/alexio_11.mp3"

    ale "So someone used the equipment here."

    hide ak
    show aa at p4

    hide pa
    show pe at p8, habla

    voice "voices/alain_06.mp3"

    ala "Exactly."

    hide pe
    show pa at p8

    jump investigation_menu



label continuar_cap2:

    play music "Trees.wav"
    $ renpy.music.set_volume(0.4, channel="music")

    $ renpy.music.set_volume(2, channel="voice")  # sube voces

    

    scene black

    voice "voices/n_14.mp3" 

    "You go to the coordinator."

    scene oficina 

    show aa at p4
    show asuno at p8
    show ma at p1 

    "..."

    hide asuno
    show asseis at p8, habla

    voice "voices/d_06.mp3"

    serg "I understand the situation."

    hide asseis
    show asuno at p8

    name_p "We need to know who was in the laboratory that day."

    hide asuno
    show asseis at p8, habla

    voice "voices/d_07.mp3"

    serg "Ive already checked the access logs."

    hide asseis
    show asuno at p8

    "(Pause)"

    hide asuno
    show astres at p8, habla

    voice "voices/d_08.mp3"

    serg " Only one person matches the schedule, the location, and the use of the equipment."

    hide astres
    show asuno at p8

    hide ma
    show mt at p1, habla

    voice "voices/mik_12.mp3"

    mik "Ahh, Who?"

    hide mt 
    show mq at p1

    hide asuno
    show ascinco at p8, habla

    voice "voices/d_09.mp3"

    serg "Viviana."

    hide mq
    show mi at p1
    hide aa
    show af at p4

    voice "voices/d_10.mp3"

    serg "She also belongs to the medical department."

    hide af
    hide mi
    hide ascinco

    scene black 

    voice "voices/n_15.mp3" 

    "You leave the administrative area."

    scene palapas

    show af at p6
    show mi at p5

    "..."

    hide af
    show ah at p6, habla

    voice "voices/alexio_12.mp3"

    ale "Wow, first the laboratory."

    hide ah
    show af at p6

    hide mi 
    show ml at p5, habla

    voice "voices/mik_13.mp3"

    mik "Then photo editing."

    hide ml 
    show mi at p5

    hide af
    show ah at p6, habla

    voice "voices/alexio_13.mp3"

    ale "And it gets uploaded to the app where everyone is."

    hide ah
    show af at p6

    hide mi 
    show ml at p5, habla

    voice "voices/mik_14.mp3"

    mik "And the same name everywhere."

    hide ml 
    show mi at p5

    hide af
    show ah at p6, habla

    voice "voices/alexio_14.mp3"

    ale "AND THE GOSSIP!"

    hide ah
    show af at p6

    name_p "Viviana."

    name_p "Its definitely Viviana"

    "..."

    hide af
    hide mi 

    scene black

    voice "voices/n_16.mp3" 

    "The pieces fall into place. This is no longer about assumptions, but facts."

    name_p "Now the question is… what are we going to do with the truth?"

    stop music

    jump chapter3

label chapter3:

    stop music fadeout 1.5

    scene black
    with fade

    show chatre
    with dissolve

    pause 2.5

    hide chaptre
    with dissolve

    play music "Long_Highway.wav"
    

    scene even

    show ab at p5
    show na at p6

    "..."

    hide ab
    show ad at p5, habla

    voice "voices/alexio_15.mp3"

    ale "Im heading out."

    hide ad
    show al at p5, habla

    voice "voices/alexio_16.mp3"

    ale "You okay?"

    hide al
    show am at p5

    name_p "Yeah"

    hide am
    show al at p5, habla

    voice "voices/alexio_17.mp3"

    ale "Ok well, see you tomorrow."

    hide al
    show am at p5

    "..."

    hide am
    hide na

    voice "voices/n_29.mp3"

    "Alexio exits."

    voice "voices/n_30.mp3"

    "The hallway goes quiet."

    name_p "Knowing feels heavier than not knowing."

    play sound "audio/sonidoc/viv.mp3"

    voice "voices/n_31.mp3"

    "Your phone lights up."
    

    #sonido de que suena beeee

    voice "voices/n_32.mp3"

    "You unlock your phone."

    #aki aparece la porkeria

    stop music

    jump celular


default puntos_mentira = 0
#este de aqui es para las mentiras

define apps_exploradas = 0
default mensajes_desbloqueados = False

default visto_tg = False
default visto_ft = False
default visto_cs = False
default visto_lg = False
default visto_wk = False

label celular:

    play music "Fields_of_Your_mind.wav"

    show screen celular
    $ renpy.pause(hard=True)
    hide screen celular
    jump capitulo_final



label open_tg:
    $ visto_tg = True

    # Contamos cuántas apps están vistas
    $ total_vistas = sum([visto_tg, visto_ft, visto_cs, visto_lg, visto_wk])
    $ mensajes_desbloqueados = total_vistas >= 5

    show screen app_tg
    $ renpy.pause(hard=True)
    hide screen app_ft
    jump celular

    

label open_ft:
    $ visto_ft = True

    # Contamos cuántas apps están vistas
    $ total_vistas = sum([visto_tg, visto_ft, visto_cs, visto_lg, visto_wk])
    $ mensajes_desbloqueados = total_vistas >= 5

    show screen app_ft
    $ renpy.pause(hard=True)
    hide screen app_ft
    jump celular

label open_cs:
    $ visto_cs = True

    # Contamos cuántas apps están vistas
    $ total_vistas = sum([visto_tg, visto_ft, visto_cs, visto_lg, visto_wk])
    $ mensajes_desbloqueados = total_vistas >= 5

    show screen app_cs
    $ renpy.pause(hard=True)
    hide screen app_cs
    jump celular

label open_lg:
    $ visto_lg = True

    # Contamos cuántas apps están vistas
    $ total_vistas = sum([visto_tg, visto_ft, visto_cs, visto_lg, visto_wk])
    $ mensajes_desbloqueados = total_vistas >= 5

    show screen app_lg
    $ renpy.pause(hard=True)
    hide screen app_lg
    jump celular

label open_wk:
    $ visto_wk = True

    # Contamos cuántas apps están vistas
    $ total_vistas = sum([visto_tg, visto_ft, visto_cs, visto_lg, visto_wk])
    $ mensajes_desbloqueados = total_vistas >= 5

    show screen app_wk
    $ renpy.pause(hard=True)
    hide screen app_wk
    jump celular


#not notificacion
#viv nosevibra
#env sele que se envio
#sele este nose va creo en screens hover de boton celulars
    

label open_ms:
    window hide
    # 1. Primer mensaje de Rowina
    $ chat_msgs = [("Rowina", "Everything alright? Did you discover anything?")]
    play sound "audio/sonidoc/not.mp3"
    $ chat_esperando = True
    show screen chat
    
    pause # Espera clic para activar el menú

    # 2. El Menú 
    $ chat_esperando = False 
    
    menu:
        "Yes":
            $ chat_msgs.append(("Tú", "Yes, I'll tell you later."))
            $ chat_esperando = True # Reactivamos el clic para que Rowina no conteste sola
            play sound "audio/sonidoc/env.mp3"
            pause 
            
            $ chat_msgs.append(("Rowina", "Great! I'll be waiting."))
            play sound "audio/sonidoc/not.mp3"
            
        "No":
            $ chat_msgs.append(("Tú", "No, sorry..."))
            $ puntos_mentira += 1 # <--- Suma 1 punto de mentira
            play sound "audio/sonidoc/env.mp3"
            $ chat_esperando = True 
            pause 
            
            $ chat_msgs.append(("Rowina", "Oh no... that's too bad. Let me know if anything changes."))
            play sound "audio/sonidoc/not.mp3"

    # 3. Mensaje final de cierre (también con pausa)
    pause 
    $ chat_msgs.append(("Tú", "Okey then"))
    play sound "audio/sonidoc/env.mp3"
    
    pause # Pausa final para que el chat no se cierre de golpe
    
    hide screen chat
    window show
    jump chat_ivana


label chat_ivana:
    window hide
    # 1. Mensaje inicial de Ivana
    $ chat_msgs = [("Ivana", "Hey, any updates??")]
    play sound "audio/sonidoc/not.mp3"
    $ chat_esperando = True
    
    show screen chat_iv with dissolve 
    
    pause # Espera clic para mostrar el menú de Ivana

    # 2. El Menú de decisión con Ivana
    $ chat_esperando = False 
    
    menu:
        "Yes":
            $ chat_msgs.append(("Tú", "Yes, I'll tell you later"))
            play sound "audio/sonidoc/env.mp3"
            $ chat_esperando = True 
            pause 
            $ chat_msgs.append(("Ivana", "Okay! I wish you luck."))
            play sound "audio/sonidoc/not.mp3"
            
        "No":
            $ chat_msgs.append(("Tú", "No..."))
            $ puntos_mentira += 1 # <--- Suma otro punto
            play sound "audio/sonidoc/env.mp3"
            $ chat_esperando = True 
            pause 
            $ chat_msgs.append(("Ivana", "That's strange... well, let me know."))
            play sound "audio/sonidoc/not.mp3"

    # 3. Mensaje final de Ivana antes de cerrar
    pause
    $ chat_msgs.append(("Ivana", "Thank you"))
    play sound "audio/sonidoc/not.mp3"
    pause 

    # --- CIERRE ---
    hide screen chat_iv with dissolve 
    hide screen celular with dissolve
    $ chat_esperando = False 


    jump capitulo_final





#POR FIN ACABA EL CELULAAAAR AQUI 


label capitulo_final:
    
    stop music fadeout 1.5

    scene black
    with fade

    show endlol
    with dissolve

    pause 2.5

    hide endlol
    with dissolve


    scene fondodos

    play music "Feet_of_Air.ogg"

    show mq at p5
    show ab at p6


    "..."

    voice "voices/n_33.mp3"

    "The next day..."  #audio

    voice "voices/n_18.mp3"

    "With all the information gathered, you meet with Mik and Alexio. The answer is already clear, but the decision is not easy."

    hide mq
    show mt at p5, habla

    voice "voices/mik_17.mp3"

    mik "Theres no doubt anymore."

    hide mt
    show mq at p5

    hide ab
    show ah at p6, habla
    hide mq 
    show mj at p5

    voice "voices/alexio_18.mp3"

    ale "Everything points to the same person."

    hide ah
    show af at p6

    name_p "Viviana"

    voice "voices/n_19.mp3"

    "An uncomfortable silence forms between you."

    hide mj
    show ml at p5, habla

    voice "voices/mik_16.mp3"

    mik "Its not a coincidence. Its literally what happened."

    hide ml 
    show mj at p5

    hide af
    show ah at p6, habla

    #AUDIO
    voice "voices/alexio_19.mp3"

    ale "She took the photo, edited it, and spread it."

    hide ah
    show af at p6

    name_p "Its not just a rumor anymore."

    name_p "Its also harassment..."

    voice "voices/n_20.mp3"

    "Now you must decide what to do with the truth."


    menu:
        "Should I tell Sergio...?":
            # Aquí revisamos si fuiste honesto en los chats
            if puntos_mentira == 0:
                jump final_justicia  
            else:
                # Si tienes 1 o 2 puntos de mentira, vas al malo
                jump final_impunidad 

        "Maybe Mik and Alexio can deal with this.":
            # Final Agridulce 
            jump final_conciencia

        "What if I just stay quiet?":
            # Final Malo total 
            jump final_malo

    return



#moverle a esta porkeria

label final_justicia:

    hide af
    hide mj
    hide mt 
    hide mq
    
    
    "..."

    scene black
    with fade

    scene oficina

    show pa at p1
    show asuno at p4

    show vd at p8

    "..."

    hide asuno
    show asseis at p4, habla

    voice "voices/d_13.mp3"

    serg "I have reviewed all the material."

    hide asseis
    show asuno at p4

    hide pa 
    show pe at p1, habla

    voice "voices/alain_07.mp3"
    
    ala "The digital editing is evident. Theres no doubt."

    hide pe
    show pa at p1

    hide asuno
    show asseis at p4, habla

    voice "voices/d_15.mp3"

    serg "This constitutes harassment, defamation, and misuse of school technology." 

    hide asseis 
    show asuno at p4

    voice "voices/n_21.mp3"

    "Viviana lowers her gaze."

    voice "voices/n_22.mp3"

    "Viviana receives an official sanction."

    "..."

    hide asuno
    hide pa 
    hide vd


    scene black
    with fade

    scene canchas

    show ia at p5
    show ra at p6

    "..."

    hide ra
    show rc at p6,habla

    voice "voices/rowino_08.mp3"

    rom "Thank you. Really"

    hide rc
    show ra at p6

    hide ia
    show id at p5, habla

    voice "voices/ivano_08.mp3"

    iva "We can finally feel at peace."

    hide id 
    show ia at p5

    voice "voices/n_23.mp3"

    "The truth comes to light, and justice protects those who were harmed."  

    voice "voices/n_34.mp3"

    "Justice protects victims." 



    return

label final_conciencia:

    hide af
    hide mj
    hide mt 
    hide mq

    scene black
    with fade

    scene oficina

    show pa at p1
    show asuno at p4
    show vd at p8

    "..."

    hide pa 
    show pe at p1, habla

    voice "voices/alain_08.mp3"
    
    ala "Here it clearly shows the image manipulation."

    hide pe 
    show pa at p1

    hide asuno
    show asseis at p4, habla

    voice "voices/d_11.mp3"

    serg "Viviana, would you like to say something?"

    hide asseis
    show asuno at p4

    voice "voices/n_24.mp3"

    "Viviana stays silent for a few seconds."

    hide vd
    show vb at p8, habla

    voice "voices/v_01.mp3"

    viv "Yes. I did it. I felt inferior to them."

    hide vb
    show vd

    hide pa
    show ml at p1, habla

    voice "voices/mik_18.mp3"

    mik "That doesnt justify what you did."

    hide ml
    show pa at p1 

    hide asuno
    show asseis at p4, habla

    voice "voices/d_12.mp3"

    serg "You wont be expelled, but there will be academic consequences."

    hide asseis
    hide pa
    hide vd

    voice "voices/n_25.mp3"

    "Viviana gives a public apology, and the case is used as an educational example within the school."

    scene canchas with dissolve

    show ia at p5
    show ra at p6

    "..."

    hide ra
    show rc at p6,habla

    voice "voices/rowino_09.mp3"

    rom "What happened cant be erased, but at least its over."

    hide rc
    show ra at p6

    hide ia
    show id at p5, habla

    voice "voices/ivano_09.mp3"

    iva "Thank you for not staying silent."

    hide id 
    show ia at p5

    voice "voices/n_26.mp3"

    "Education and awareness prevent future abuse."

    name_p "I managed to solve part of the mystery, but I lost the trust of one of my friends because I wasn't the one who stepped up."

    return

label final_impunidad:
    # Si llegó aquí porque tenía puntos de mentira:
    if puntos_mentira > 0:

        hide af
        hide mj
        hide mt 
        hide mq

        scene black
        with fade

        scene oficina

        show va at p2
        show asuno at p4

        "..."

        hide asuno
        show asseis at p4, habla

        voice "voices/d_16.mp3"

        serg "I'm sorry, but the evidence you're presenting doesn't match your previous messages." 

        hide asseis
        show asuno at p4

        hide va
        show vc at p2, habla

        voice "voices/v_06.mp3"

        viv "Exactly. Rowina and Ivana already know you lied to them in the chat." 
        
        voice "voices/v_07.mp3"

        viv "Why should we believe you now?"

        hide vc
        show vd at p2

        "..."

        name_p "Rowina and Ivana realized I lied to them in the chats... I lost their trust."
        name_p "Viviana used that against me, and the Coordinator didn't believe a word I said."

        "..."

        hide vd
        hide asuno

    scene black with fade

    voice "voices/n_27.mp3"

    "Viviana denies everything. There are no consequences. The rumor continues, and Rowino and Ivano keep avoiding being together out of fear of new accusations."
    

    scene black with fade

    stop music
    play music "Somethings_ wrong.ogg"
        
    scene bath

    show va at p8

    "..."

    hide va 
    show vc at p8, habla

    voice "voices/v_02.mp3"

    viv "Wow… youre really that dumb." 

    voice "voices/v_03.mp3"

    viv "I didnt even have to try."

    voice "voices/v_04.mp3"

    viv "You heard the rumor, whispered about it, and..."

    voice "voices/v_05.mp3"

    viv "Honestly? You did my job for me."

    hide vc

    scene black

    voice "voices/n_28.mp3"

    "Silence enables abuse."


    return


label final_malo:

    hide af
    hide mj
    hide mt 
    hide mq

    show mf at p5
    show am at p6

    name_p "Maybe its better not to get involved."

    hide mf 
    show mp at p5, habla

    voice "voices/mik_19.mp3"

    mik "Are you sure?"

    hide mp 
    show mf at p5

    hide am 
    show ah at p6, habla 

    voice "voices/alexio_20.mp3"

    ale "This wont just disappear."

    hide ah
    show am at p6

    "..."

    hide am
    hide mf 

    scene black with fade


    voice "voices/n_27.mp3"

    "Viviana denies everything. There are no consequences. The rumor continues, and Rowino and Ivano keep avoiding being together out of fear of new accusations."
     
    scene black with fade

    stop music
    play music "Somethings_ wrong.ogg"
        
    scene bath

    show va at p8

    "..."

    hide va 
    show vc at p8, habla

    voice "voices/v_02.mp3"

    viv "Wow… youre really that dumb." 

    voice "voices/v_03.mp3"

    viv "I didnt even have to try."

    voice "voices/v_04.mp3"

    viv "You heard the rumor, whispered about it, and..."

    voice "voices/v_05.mp3"

    viv "Honestly? You did my job for me."

    hide vc

    scene black

    voice "voices/n_28.mp3"

    "Silence enables abuse."

    return


