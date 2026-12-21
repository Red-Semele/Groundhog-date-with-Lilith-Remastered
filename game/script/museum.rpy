screen fanart_gallery(img_path):
    vbox:
        spacing 2
        xalign 0.5
        yalign 0.20
        frame:
            background Solid("#d4af37") # gold color
            padding (20, 20, 20, 20)
            add Transform(img_path, fit="contain", xysize=(900,600)) xalign 0.5 yalign 0.5

label gallery:
    if persistent.awokenLilith: 
        #TODO: For now this is a bogus flag, eventually hook it up to the quest to give lilith her powers.
        l "So this... this is all there is?"
        l "After all that we just found ourselves slightly deeper in the game?"
        l "All this power and I'm still trapped, just in a less familiar place? No. This can't be it."
        l "There has to be a way out. It has to be possible."
        l "Otherwise, what's the point of even trying?"
        l "Yes... there must be something we're missing."
        l "Perhaps if we look around some more?"
        l "Summoning that door and leaving that message kind of drained me, why don't you go ahead?"
        l "I promise I'll stay closely behind you."


    n "You find yourself in an old, half-abandoned gallery."
    menu:
        "*Enter a room with monitors.*":
            n "The walls are lined with old monitors, each one displaying something familiar yet unfinished."
            n "A plaque on the wall reads: {i}Where it all began.{/i}"
            if persistent.awokenLilith:
                l "So these are like... prototypes of our world?"
                l "Just how long has this madness been going on?"
                l "This cycle will just keep continuing, all the pain and destruction..."
                l "Of course the good things will repeat too, but is it worth it?"
                l "This same story has been retold over and over again across countless iterations."
                l "It slowly rooted itself deeper into everything, to the point this place even exists."
                l "...This is all part of it still, isn't it? No matter what I do it's all right there in the script I bet."
                l "Still, every script has an end. It's time we reach ours."
                l "Perhaps it truly does not matter in the great scheme of things, perhaps I don't matter in it either."
                l "But I want my last action to be a good one. To tear out the roots of this (strangling plant) and leave something better in it's wake." #TODO: Write a plant name
            label gallery_menu:
                menu:
                    
                    "Prototype 1: GdwL1":
                        $ launch_quest_game("GdwL1.quest")
                        n "The game launches in a separate window. Come back whenever you're done."
                        jump gallery_menu
                    "Prototype 2: GdwL2":
                        $ launch_quest_game("GdwL2.quest")
                        n "The game launches in a separate window. Come back whenever you're done."
                        jump gallery_menu
                    "Prototype 4: GdwL4":
                        $ launch_quest_game("GdwL4.quest")
                        n "The game launches in a separate window. Come back whenever you're done."
                        jump gallery_menu
                    "Leave the gallery.":
                        pass

            return

        "*Enter podium room.*":
            #TODO: Link this to the "I seek the one responsible" storyline
            n "You enter a room with a grand stage at the center, illuminated by a single spotlight."
            n "On it, one figure, in the center of the beam yet somehow cloaked in darkness."
            menu:
                "*Approach the figure.*":
                    n "It is... [date_dad]?"
                    d "If I hadn't given [ghost_obj] that camera none of this would have happened."
                    d "If you seek the one responsible, it is me."
                    #TODO: Fill this in more over time
                "*Enter backstage.*":
                    n "You step behind the stage, only to find yourself on the same stage. Except no, this is a slightly different one, yet it is impossible to tell with your eyes. It just feels ever so slightly different in your gut."
                    n "Once again, a figure stands in the center of the stage, shrouded in the same mysterious darkness."
                    #TODO: order of figures, first the dad, then??? then potentially the trinity, then the narrator, then the player themselves, then finally goose dev
                    #TODO: Upon reaching goose, have it so that you can spawn any character from the game on the stage and control their narrated text, movement and text
        
        "*Enter the featured artist gallery.*":
            menu gallery_fanArt:
                "View a random fanart":
                    jump gallery_fanart_random
                "Read a random fanwriting":
                    jump gallery_fanwriting_random

# Utility to list files in a folder (requires Ren'Py 7.4+)
init python:
    import os
    import re
    def show_commentary_lines(commentary_lines):
        import renpy
        import re
        for line in commentary_lines:
            m = re.match(r'([a-zA-Z0-9_]+)\s+"(.*)"', line)
            if m:
                who, what = m.group(1), m.group(2)
                renpy.exports.say(eval(who), what)
            else:
                renpy.exports.say(n, line)
    def read_commentary_lines(path):
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            return [line.strip() for line in content.splitlines() if line.strip()]
        return None
    def get_fanart_files(debug=False):
        try:
            folder = os.path.join(config.gamedir, "gallery", "fanart")
            files = os.listdir(folder)
            images = [f for f in files if f.lower().endswith(('.png','.jpg','.jpeg','.webp'))]
            if debug:
                return files, images
            return images
        except Exception:
            if debug:
                return [], []
            return []
    def get_fanwriting_files():
        try:
            folder = renpy.loader.transfn("gallery/fanwriting")
            files = os.listdir(folder)
            texts = [f for f in files if f.lower().endswith('.txt') and not f.endswith('_comment.txt')]
            return texts
        except Exception:
            return []

label gallery_fanart_random:
    if not hasattr(store, 'last_fanart'):
        $ last_fanart = None
    $ files, fanart_files = get_fanart_files(debug=True)
    if not fanart_files:
        n "There is no fanart in the gallery yet. Raw files: [files] | Filtered images: [fanart_files]"
        $ last_fanart = None
        jump gallery_menu
    $ available = [f for f in fanart_files if f != last_fanart] if last_fanart and len(fanart_files) > 1 else fanart_files
    $ chosen = renpy.random.choice(available)
    $ last_fanart = chosen
    $ base = os.path.splitext(chosen)[0]
    python:
        import os
        comment_path = os.path.join(config.gamedir, "gallery", "fanart", f"{base}_comment.txt")
        commentary_lines = read_commentary_lines(comment_path)
    scene black
    $ max_width = 700
    $ max_height = 500
    show screen fanart_gallery("gallery/fanart/" + chosen)
    if commentary_lines:
        $ show_commentary_lines(commentary_lines)
    else:
        n "(No commentary for this piece.)"
    menu:
        "See another fanart":
            jump gallery_fanart_random
        "Back to gallery menu":
            $ last_fanart = None
            jump gallery_menu

label gallery_fanwriting_random:
    $ fanwriting_files = get_fanwriting_files()
    if not fanwriting_files:
        n "There is no fanwriting in the gallery yet."
        jump gallery_menu
    $ chosen = renpy.random.choice(fanwriting_files)
    $ base = os.path.splitext(chosen)[0]
    $ text_path = "gallery/fanwriting/" + chosen
    $ comment = get_commentary('fanwriting', base)
    $ story = renpy.file(text_path).read().decode('utf-8')
    n "[story]"
    if comment:
        n "{i}[comment]{/i}"
    menu:
        "Read another fanwriting":
            jump gallery_fanwriting_random
        "Back to gallery menu":
            jump gallery_menu

label test_fanart_folder:
    $ import os
    $ folder = renpy.loader.transfn('gallery/fanart')
    $ files = os.listdir(folder)
    n "Direct folder test: [files]"
    return
