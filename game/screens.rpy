# --- Input device tracking (drives the Help screen) ---
default last_input_device = "keyboard"

init python:
    import pygame_sdl2 as pygame

    EXTRA_PROFILE_CHEAT_SEQUENCE = ("forward", "left", "back", "back", "left", "forward") #Reference to HillThorn, Burnt House shortcut
    EXTRA_PROFILE_KEY_DIRECTIONS = {
        pygame.K_UP: "forward",
        pygame.K_w: "forward",
        pygame.K_LEFT: "left",
        pygame.K_a: "left",
        pygame.K_DOWN: "back",
        pygame.K_s: "back",
    }

    def input_device_from_event(ev):
        t = ev.type
        if t == pygame.KEYDOWN:
            return "keyboard"
        if t == pygame.MOUSEBUTTONDOWN:
            return "mouse"
        pad_events = [getattr(pygame, n) for n in ("JOYBUTTONDOWN", "CONTROLLERBUTTONDOWN", "JOYHATMOTION") if hasattr(pygame, n)]
        if t in pad_events:
            return "gamepad"
        pad_axes = [getattr(pygame, n) for n in ("JOYAXISMOTION", "CONTROLLERAXISMOTION") if hasattr(pygame, n)]
        if t in pad_axes and abs(getattr(ev, "value", 0)) > 16000:
            return "gamepad"
        return None

    def profile_cheat_direction_from_event(ev):
        if ev.type == pygame.KEYDOWN:
            return EXTRA_PROFILE_KEY_DIRECTIONS.get(getattr(ev, "key", None))

        if ev.type in (
                getattr(pygame, "JOYAXISMOTION", None),
                getattr(pygame, "CONTROLLERAXISMOTION", None)):
            axis = getattr(ev, "axis", None)
            value = getattr(ev, "value", 0)
            threshold = 0.5 if abs(value) <= 1 else 16000
            if axis == 0 and value < -threshold:
                return "left"
            if axis == 1 and value < -threshold:
                return "forward"
            if axis == 1 and value > threshold:
                return "back"

        if ev.type == getattr(pygame, "JOYHATMOTION", None):
            x, y = getattr(ev, "value", (0, 0))
            if y > 0:
                return "forward"
            if x < 0:
                return "left"
            if y < 0:
                return "back"

        if ev.type == getattr(pygame, "CONTROLLERBUTTONDOWN", None):
            button_directions = {
                getattr(pygame, "CONTROLLER_BUTTON_DPAD_UP", None): "forward",
                getattr(pygame, "CONTROLLER_BUTTON_DPAD_LEFT", None): "left",
                getattr(pygame, "CONTROLLER_BUTTON_DPAD_DOWN", None): "back",
            }
            return button_directions.get(getattr(ev, "button", None))

        return None

    def profile_cheat_input(ev):
        progress = getattr(store, "_extra_profile_cheat_progress", [])
        if not (getattr(store, "menu_notebook_open", False)
                and getattr(store, "menu_notebook_tab", None) == "help"
                and not bool(getattr(persistent, "extra_profiles_unlocked", False))):
            store._extra_profile_cheat_progress = []
            return

        direction = profile_cheat_direction_from_event(ev)
        if direction is None:
            return

        progress = list(progress)
        progress.append(direction)
        sequence = EXTRA_PROFILE_CHEAT_SEQUENCE
        while progress and tuple(progress) != sequence[:len(progress)]:
            progress.pop(0)

        if tuple(progress) == sequence:
            persistent.extra_profiles_unlocked = True
            store._extra_profile_cheat_progress = []
            renpy.save_persistent()
            renpy.notify("Six profiles unlocked.")
            renpy.restart_interaction()
        else:
            store._extra_profile_cheat_progress = progress

    class InputDeviceWatcher(renpy.Displayable):
        # Invisible; records which kind of input was used last without consuming the event.
        def __init__(self, **kwargs):
            super(InputDeviceWatcher, self).__init__(**kwargs)

        def render(self, width, height, st, at):
            return renpy.Render(0, 0)

        def event(self, ev, x, y, st):
            profile_cheat_input(ev)
            device = input_device_from_event(ev)
            if device is not None and device != store.last_input_device:
                store.last_input_device = device
                renpy.restart_interaction()
            return None

    config.overlay_screens.append("input_device_tracker")

screen input_device_tracker():
    add InputDeviceWatcher()

# --- Cinematic Textbox Shift Toggle ---
default cinematic_textbox_shift = True
default cinematic_textbox_shift_last_size = 0
default cinematic_textbox_shift_prev_shift = 0
default cinematic_bars_state = {"sides": [], "size": 0, "target_size": 0, "animate": False, "duration": 0.3, "hide_duration": 0.3, "retracting": False, "retract_from": 0, "retract_pending": False, "curve": None, "block_dismiss_until": 0.0}
default persistent.menu_choice_history = {}
default persistent.menu_choice_history_display = {}
default persistent.menu_choice_history_current = {}
default persistent.menu_choice_history_loop = {}
default persistent.inline_choice_grow = True
default persistent.number_keys = False
default persistent.auto_pick_underlined_choice = False
define INLINE_CHOICE_BULLET_ZOOM = 0.09
screen cinematic_bars():
    zorder 200
    $ size = cinematic_bars_state["target_size"]
    $ duration = cinematic_bars_state["duration"] if cinematic_bars_state["animate"] else 0.0
    if "top" in cinematic_bars_state["sides"] and size > 0:
        fixed:
            xysize (config.screen_width, size)
            align (0, 0)
            at bar_grow_ysize(duration, size)
            add Solid("#000") xysize (config.screen_width, size)
    if "bottom" in cinematic_bars_state["sides"]:
        fixed:
            xysize (config.screen_width, max(size, 1))
            at bar_grow_ysize_bottom(duration, size)
            add Solid("#000") xysize (config.screen_width, max(size, 1))
            # Always add a 1px black line at the very bottom to cover any gap
            add Solid("#000") xysize (config.screen_width, 1) ypos config.screen_height - 1
    if "left" in cinematic_bars_state["sides"] and size > 0:
        fixed:
            xysize (size, config.screen_height)
            align (0, 0)
            at bar_grow_xsize(duration, size)
            add Solid("#000") xysize (size, config.screen_height)
    if "right" in cinematic_bars_state["sides"]:
        fixed:
            xysize (max(size, 1), config.screen_height)
            at bar_grow_xsize_right(duration, size)
            add Solid("#000") xysize (max(size, 1), config.screen_height)
            # Always add a 1px black line at the very right to cover any gap
            add Solid("#000") xysize (1, config.screen_height) xpos config.screen_width - 1

# Animate ysize for vertical bars

# Top bar grows down from the top
transform bar_grow_ysize(duration, target):
    on show:
        ysize 0
        cinematic_ease duration ysize target
    on hide:
        cinematic_ease cinematic_bars_state.get("hide_duration", duration) ysize 0
    ysize target

# Bottom bar grows up from the bottom (by animating ysize and ypos)
transform bar_grow_ysize_bottom(duration, target):
    on show:
        ysize 0
        ypos config.screen_height
        cinematic_ease duration ysize target+1 ypos config.screen_height - target
    on hide:
        cinematic_ease cinematic_bars_state.get("hide_duration", duration) ysize 0 ypos config.screen_height
    ysize target+1
    ypos config.screen_height - target


# Animate xsize for left bar (grows from left)
transform bar_grow_xsize(duration, target):
    on show:
        xsize 0
        cinematic_ease duration xsize target
    on hide:
        cinematic_ease cinematic_bars_state.get("hide_duration", duration) xsize 0
    xsize target

# Animate xsize and xpos for right bar (grows from right, +1px to prevent gap)
transform bar_grow_xsize_right(duration, target):
    on show:
        xsize 1
        xpos config.screen_width
        cinematic_ease duration xsize target+1 xpos config.screen_width - target
    on hide:
        cinematic_ease cinematic_bars_state.get("hide_duration", duration) xsize 1 xpos config.screen_width
    xsize target+1
    xpos config.screen_width - target


init python:
    import time as _cinematic_time

    def show_cinematic_bars(sides, size, animate=True, duration=0.3, curve=None):
        """
        Shows the cinematic bars, optionally animating them in.
        """
        global cinematic_bars_state, cinematic_textbox_shift_prev_shift, cinematic_textbox_shift_last_size
        cinematic_bars_state["sides"] = sides
        cinematic_bars_state["size"] = size
        cinematic_bars_state["target_size"] = size
        cinematic_bars_state["animate"] = animate
        cinematic_bars_state["duration"] = duration if animate else 0.0
        cinematic_bars_state["curve"] = curve
        cinematic_bars_state["retracting"] = False
        cinematic_bars_state["retract_pending"] = False
        cinematic_bars_state["retract_from"] = 0
        if animate and duration > 0:
            cinematic_bars_state["block_dismiss_until"] = _cinematic_time.time() + duration
        if cinematic_textbox_shift and "bottom" in sides and size > 0:
            cinematic_textbox_shift_prev_shift = cinematic_textbox_shift_last_size
        else:
            cinematic_textbox_shift_prev_shift = 0
        cinematic_textbox_shift_last_size = size
        renpy.show_screen("cinematic_bars")

    def hide_cinematic_bars(animate=True, duration=0.3, curve=None):
        """
        Hides the cinematic bars (animates out if animate equals True).
        curve: same options as show_cinematic_bars (None/"linear", "ease", etc.)
        """
        global cinematic_bars_state, cinematic_textbox_shift_prev_shift, cinematic_textbox_shift_last_size
        hide_dur = duration if animate else 0.0
        cinematic_bars_state["target_size"] = 0
        cinematic_bars_state["animate"] = animate
        cinematic_bars_state["duration"] = hide_dur
        cinematic_bars_state["hide_duration"] = hide_dur
        cinematic_bars_state["curve"] = curve
        if animate and hide_dur > 0:
            cinematic_bars_state["block_dismiss_until"] = _cinematic_time.time() + hide_dur
        if cinematic_textbox_shift and "bottom" in cinematic_bars_state["sides"]:
            cinematic_bars_state["retracting"] = True
            cinematic_bars_state["retract_pending"] = True
            cinematic_bars_state["retract_from"] = cinematic_textbox_shift_last_size
        cinematic_textbox_shift_last_size = 0
        renpy.hide_screen("cinematic_bars")

    def reset_to_default_family_terms():
        for npc_var, name_d, nick_d in _NPC_DEFAULTS:
            setattr(persistent, npc_var, name_d)
            setattr(persistent, npc_var + "_nickname", nick_d)
            setattr(persistent, npc_var + "_family_terms", dict(_FAMILY_DEFAULTS.get(npc_var, {})))
            setattr(persistent, npc_var + "_pronouns", dict(_PRONOUN_DEFAULTS.get(npc_var, {})))
        updateFamilyTerms()
        updatePronouns()

    def updateFamilyTerms():
        _prefix_map = [
            ("date",       "date"),
            ("date_sis",   "sis"),
            ("date_dad",   "dad"),
            ("date_mom",   "mom"),
            ("date_ghost", "ghost"),
        ]
        for npc_var, prefix in _prefix_map:
            defaults = _FAMILY_DEFAULTS.get(npc_var, {})
            f = _get_family_dict(npc_var)
            for form in defaults.keys():
                setattr(store, prefix + "_" + form, f.get(form, defaults.get(form, "")))
            # Also update names and nicknames in store for UI
            name = getattr(persistent, npc_var, "")
            nickname = getattr(persistent, npc_var + "_nickname", "")
            setattr(store, prefix + "_name", name)
            setattr(store, prefix + "_nickname", nickname)
        sync_family_term_shorthands()

    def sync_family_term_shorthands():
        # Safely assign all family term shorthands with fallback defaults
        # Date
        store.date_sibShort = persistent.date_family_terms.get("sibShort", "sis")
        store.date_sib = persistent.date_family_terms.get("sib", "sister")
        store.date_child = persistent.date_family_terms.get("child", "daughter")
        # Sis
        store.sis_sibShort = persistent.date_sis_family_terms.get("sibShort", "sis")
        store.sis_sib = persistent.date_sis_family_terms.get("sib", "sister")
        store.sis_child = persistent.date_sis_family_terms.get("child", "daughter")
        # Dad
        store.dad_parShort = persistent.date_dad_family_terms.get("parShort", "dad")
        store.dad_par = persistent.date_dad_family_terms.get("par", "father")
        # Mom
        store.mom_parShort = persistent.date_mom_family_terms.get("parShort", "mom")
        store.mom_par = persistent.date_mom_family_terms.get("par", "mother")
        # Ghost
        store.ghost_sibShort = persistent.date_ghost_family_terms.get("sibShort", "bro")
        store.ghost_sib = persistent.date_ghost_family_terms.get("sib", "brother")
        store.ghost_child = persistent.date_ghost_family_terms.get("child", "son")

    def sync_pronoun_shorthands():
        # Assign all pronoun shorthands (excluding verbs except vs)
        _prefix_map = [
            ("date",       "date"),
            ("date_sis",   "sis"),
            ("date_dad",   "dad"),
            ("date_mom",   "mom"),
            ("date_ghost", "ghost"),
        ]
        for npc_var, prefix in _prefix_map:
            p = _get_pronoun_dict(npc_var)
            for form in ("sub", "obj", "pos", "ref", "pred", "vs"):
                setattr(store, f"{prefix}_{form}", p.get(form, ""))

screen show_family_input_screen(npc_var, term_key, term_label, term_default):
    frame:
        style_prefix "menu"
        xalign 0.5
        yalign 0.5
        vbox:
            spacing 10
            text f"Enter {term_label}:" size 28
            input:
                default _get_family_dict(npc_var).get(term_key, term_default)
                changed (lambda v, nv=npc_var, tk=term_key: set_family_term(nv, tk, v))
            hbox:
                spacing 10
                textbutton "Save" action [Function(updateFamilyTerms), Hide('show_family_input_screen')]
                textbutton "Cancel" action Hide('show_family_input_screen')

screen change_family_terms_menu():
    tag menu
    frame:
        style_prefix "menu"
        xalign 0.5
        yalign 0.5
        xsize 1150
        ysize 720
        vbox:
            spacing 8
            text "Change Family Terms" size 26 xalign 0.5
            viewport:
                scrollbars "vertical"
                mousewheel True
                draggable True
                xsize 1110
                ysize 620
                vbox:
                    spacing 10
                    xsize 1090
                    for npc_var, npc_default, _ in _NPC_DEFAULTS:
                        $ _f = _get_family_dict(npc_var)
                        $ _defs = _FAMILY_DEFAULTS.get(npc_var, {})
                        frame:
                            background "#CCCCCC"
                            padding (12, 10)
                            margin (4, 4)
                            xfill True
                            vbox:
                                spacing 6
                                text npc_default size 20
                                for term_key, term_label in _defs.items():
                                    hbox:
                                        spacing 8
                                        yalign 0.5
                                        text f"{term_key}: {_f.get(term_key, term_label)}" yalign 0.5 size 18
                                        textbutton "Edit" yalign 0.5 action Show("show_family_input_screen", npc_var=npc_var, term_key=term_key, term_label=term_key, term_default=term_label)
            hbox:
                spacing 16
                xalign 0.5
                textbutton "Reset to Defaults" action [Function(reset_all_character_defaults), Function(renpy.restart_interaction)] style "menu_button"
                textbutton "Return" action Return() style "menu_button"
################################################################################
## Initialization
################################################################################

init offset = -1

define _game_menu_screen = "notebook_closed_menu"
define config.auto_load = None


################################################################################
## Styles
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Solid(gui.hover_color)
    right_bar Solid(gui.hover_muted_color)

style vbar:
    xsize gui.bar_size
    top_bar Solid(gui.hover_color)
    bottom_bar Solid(gui.hover_muted_color)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize 72
    ypadding 0
    unscrollable "hide"
    base_bar Transform(Frame("gui/scrollbar/vertical_idle_bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile), matrixcolor=ColorizeMatrix("#000000", gui.hover_muted_color))
    thumb Transform("gui/scrollbar/vertical_idle_thumb.png", matrixcolor=ColorizeMatrix("#000000", gui.hover_color))
    thumb_offset 36

style slider:
    ysize gui.slider_size
    base_bar Solid(gui.hover_muted_color)
    thumb Solid(gui.hover_color)

style slider_bar is bar:
    left_bar "gui/horizontal bar filling.png"
    right_bar "gui/horizontal bar empty.png"

style vslider:
    xsize gui.slider_size
    base_bar Solid(gui.hover_muted_color)
    thumb Solid(gui.hover_color)


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)



################################################################################
## In-game screens
################################################################################






## Say screen ##################################################################
##
## The say screen is used to display dialogue to the player. It takes two
## parameters, who and what, which are the name of the speaking character and
## the text to be displayed, respectively. (The who parameter can be None if no
## name is given.)
##
## This screen must create a text displayable with id "what", as Ren'Py uses
## this to manage text display. It can also create displayables with id "who"
## and id "window" to apply style properties.
##
## https://www.renpy.org/doc/html/screen_special.html#say

init python:
    def dialogue_punctuation_pacing(what):
        result = []
        pending = None
        i = 0
        while i < len(what):
            char = what[i]
            if char == "{" and i + 1 < len(what) and what[i + 1] == "{":
                token = "{{"
                i += 2
            elif char == "{":
                end = what.find("}", i + 1)
                if end == -1:
                    token = char
                    i += 1
                else:
                    token = what[i:end + 1]
                    if token[1:-1].partition("=")[0] in ("w", "p", "nw", "fast"):
                        pending = None
                    result.append(token)
                    i = end + 1
                    continue
            elif char in ",.!?…":
                end = i + 1
                while end < len(what) and what[end] in ",.!?…":
                    end += 1
                punctuation = what[i:end]
                previous = what[i - 1] if i else ""
                following = what[end] if end < len(what) else ""
                if (punctuation in (".", ",") and previous.isdigit() and following.isdigit()) or (punctuation == "." and previous.isalpha() and following.isalpha()):
                    result.append(punctuation)
                    i = end
                    continue
                if "…" in punctuation or punctuation.count(".") >= 3:
                    delay = 0.12
                elif any(c in punctuation for c in ".!?"):
                    delay = 0.2
                else:
                    delay = 0.35
                pending = min(pending, delay) if pending is not None else delay
                result.append(punctuation)
                i = end
                continue
            else:
                token = char
                i += 1

            # Slow the next visible character, leaving the punctuation visible during the pause.
            if pending is not None and not char.isspace() and char not in "\"'”’)]}":
                result.append("{dialogue_pause=%s}%s{/dialogue_pause}" % (pending, token))
                pending = None
            else:
                result.append(token)
        return "".join(result)

    def dialogue_pause_tag(tag, argument, contents):
        return [(renpy.TEXT_TAG, "cps=*" + argument)] + contents + [(renpy.TEXT_TAG, "/cps")]

    def dialogue_pause_history(entry):
        entry.what = renpy.filter_text_tags(entry.what, deny={"dialogue_pause"})

    config.custom_text_tags["dialogue_pause"] = dialogue_pause_tag
    config.history_callbacks.insert(0, dialogue_pause_history)

    def paced_dialogue_say(who, what, *args, **kwargs):
        if isinstance(what, str):
            what = dialogue_punctuation_pacing(what)
        return _original_say(who, what, *args, **kwargs)

screen say(who, what, nametag=None, **kwargs):
    style_prefix "say"

    if notebook_content_revealing() and what:
        timer 0.5 action Function(notebook_finish_reveal)

    # Text fills the free space below first; then it climbs into the free space above (never into the torn edge, which ends ~34px below the box top) before the box grows.
    $ _say_text_top_min = 50
    $ _say_text_top_default = gui.dialogue_ypos + 18
    $ _say_content_height = measure_dialogue_height(what, gui.dialogue_width, gui.text_size)
    $ _say_box_height = dialogue_box_height(_say_content_height)
    $ _say_text_top = max(_say_text_top_min, min(_say_text_top_default, _say_box_height - 10 - _say_content_height))



    $ shift = 0
    $ prev_shift = 0
    $ duration = 0.0
    $ animate_shift = False
    if cinematic_textbox_shift and "bottom" in cinematic_bars_state["sides"]:
        if cinematic_bars_state["target_size"] > 0:
            $ shift = cinematic_bars_state["target_size"]
            $ prev_shift = cinematic_textbox_shift_prev_shift
            $ duration = cinematic_bars_state["duration"] if cinematic_bars_state["animate"] else 0.0
            $ animate_shift = (prev_shift != shift and duration > 0.0)
        elif cinematic_bars_state.get("retracting", False):
            $ prev_shift = cinematic_bars_state.get("retract_from", 0)
            $ duration = cinematic_bars_state["duration"]
            $ animate_shift = (prev_shift > 0 and duration > 0.0)

    if what:
        $ notebook_set_textbox_target("say", what, shift)

    if what is not None and what != "" and persistent.cheddar and cheddar_state["open"]:
        fixed:
            at [(textbox_shift_smooth(prev_shift, shift, duration) if animate_shift else textbox_shift_static(shift)), (notebook_ink_in if notebook_content_revealing() else notebook_ink_static)]
            use cheddar_tab_piece

    $ _nt = nametag_track(who, what)
    if what is not None and what != "" and who is not None:
        $ _tag_render_w = int(round(202 * menu_notebook_zoom))
        $ _tag_render_h = int(round(63 * menu_notebook_zoom))
        fixed:
            at [(textbox_shift_smooth(prev_shift, shift, duration) if animate_shift else textbox_shift_static(shift)), (notebook_ink_in if notebook_content_revealing() else notebook_ink_static)]
            if _nt["swap"] and _nt["prev"] is not None:
                use nametag_piece(_nt["prev"], nametag_color(_nt["prev"]), _tag_render_w, _tag_render_h, nametag_retract(nametag_shown(_nt["prev"]), nametag_hidden()), False)
                use nametag_piece(who, nametag_color(who, nametag), _tag_render_w, _tag_render_h, nametag_extend(nametag_hidden(), nametag_shown(who), 0.8), True)
            elif _nt["swap"]:
                use nametag_piece(who, nametag_color(who, nametag), _tag_render_w, _tag_render_h, nametag_extend(nametag_hidden(), nametag_shown(who), 0.0), True)
            else:
                use nametag_piece(who, nametag_color(who, nametag), _tag_render_w, _tag_render_h, nametag_static(nametag_shown(who)), True)

    if what is not None and what != "":
        window:
            id "window"
            at (textbox_shift_smooth(prev_shift, shift, duration) if animate_shift else textbox_shift_static(shift))
            ysize _say_box_height
            background notebook_textbox_background(_say_box_height)

            use say_side_icons(_say_box_height)

            text what id "what" ypos _say_text_top at (notebook_ink_in if notebook_content_revealing() else notebook_ink_static)

screen say_side_icons(box_height):
    fixed:
        at (notebook_ink_in if notebook_content_revealing() else notebook_ink_static)
        xalign 1.0
        xoffset -300
        yalign 0.0
        yoffset 60 + (box_height - gui.textbox_height)
        xsize 80
        vbox:
            xalign 1.0
            spacing 18
            imagebutton:
                idle Transform("gui/side.png", crop=(764, 380, 26, 29), zoom=1.4, matrixcolor=ColorizeMatrix("#000000", "#000000"), xalign=0.5)
                hover Transform("gui/side.png", crop=(764, 380, 26, 29), zoom=1.4, matrixcolor=ColorizeMatrix("#000000", "#2E9F53"), xalign=0.5)
                selected_idle Transform("gui/side.png", crop=(764, 380, 26, 29), zoom=1.4, matrixcolor=ColorizeMatrix("#000000", "#2E9F53"), xalign=0.5)
                selected_hover Transform("gui/side.png", crop=(764, 380, 26, 29), zoom=1.4, matrixcolor=ColorizeMatrix("#000000", "#2E9F53"), xalign=0.5)
                selected skip_is_armed()
                action Function(toggle_skip_armed) alternate Skip(fast=True, confirm=True)
            imagebutton:
                idle Transform("gui/side.png", crop=(764, 413, 31, 40), zoom=1.4, matrixcolor=ColorizeMatrix("#000000", "#000000"), xalign=0.5)
                hover Transform("gui/side.png", crop=(764, 413, 31, 40), zoom=1.4, matrixcolor=ColorizeMatrix("#000000", "#2E9F53"), xalign=0.5)
                selected Transform("gui/side.png", crop=(764, 413, 31, 40), zoom=1.4, matrixcolor=ColorizeMatrix("#000000", "#2E9F53"), xalign=0.5)
                action ShowMenu("notebook_closed_menu", initial_tab="history")
            imagebutton:
                idle Transform("gui/side.png", crop=(764, 461, 30, 30), zoom=1.4, matrixcolor=ColorizeMatrix("#000000", "#000000"), xalign=0.5)
                hover Transform("gui/side.png", crop=(764, 461, 30, 30), zoom=1.4, matrixcolor=ColorizeMatrix("#000000", "#2E9F53"), xalign=0.5)
                selected Transform("gui/side.png", crop=(764, 461, 30, 30), zoom=1.4, matrixcolor=ColorizeMatrix("#000000", "#2E9F53"), xalign=0.5)
                action ShowMenu("notebook_closed_menu", initial_tab="settings")

init python:
    _nametag_state = {"line": None, "who": None, "prev": None, "swap": False}

    def skip_is_armed():
        return bool(renpy.session.get("skip_armed", False))

    def toggle_skip_armed():
        # Armed skip stays on until toggled off; it only advances over seen text.
        # Kept in renpy.session so rollback doesn't revert the player's choice.
        renpy.session["skip_armed"] = not skip_is_armed()
        if skip_is_armed():
            renpy.config.skipping = "slow"
        else:
            renpy.config.skipping = None
        renpy.restart_interaction()

    # Tab now toggles the armed skip instead of Ren'Py's built-in toggle.
    config.keymap["toggle_skip"] = []
    config.overlay_screens.append("skip_toggle_key")

    def skip_delay_seconds():
        afm = float(getattr(preferences, "afm_time", 15.0) or 0.0)
        return 1.0 - 0.8 * max(0.0, min(1.0, afm / 30.0))

    def skip_apply_speed():
        # Skip delay follows the auto-forward slider: left = 1.0s (slowest), right = 0.2s (fastest).
        afm = float(getattr(preferences, "afm_time", 15.0) or 0.0)
        config.skip_delay = int(round(skip_delay_seconds() * 1000))

    config.start_interact_callbacks.append(lambda: skip_apply_speed())

    def skip_rearm_callback():
        if not skip_is_armed() or renpy.config.skipping:
            return
        try:
            node = renpy.game.script.lookup(renpy.game.context().current)
            if isinstance(node, renpy.ast.Say) and renpy.game.context().seen_current(True):
                renpy.config.skipping = "slow"
        except Exception:
            pass

    config.start_interact_callbacks.append(skip_rearm_callback)

    def nametag_plain(who):
        if who is None:
            return None
        return renpy.filter_text_tags(who, allow=[])

    def nametag_paper_left():
        # Left edge of the opaque textbox paper on screen (paper art: x=114 of 912, centred).
        return int((config.screen_width - 912 * menu_notebook_zoom) / 2 + 114 * menu_notebook_zoom)

    def nametag_hidden(who=None):
        # Whole tag tucked behind the paper.
        return nametag_paper_left() - 18 + 6

    def nametag_shown(who):
        # Stops once the last letter has cleared the paper edge.
        tw = Text(who, style="say_label").size()[0]
        return max(-18, nametag_paper_left() - 18 - 24 - int(tw) - 24)

    _nametag_explicit = {}

    def resolve_nametag_color(explicit):
        if explicit in ("player", "real_player"):
            color = normalize_hex_color(gui.hover_color, "#336600")
            return color[:-2] + "39" if explicit == "real_player" else color
        return explicit

    def nametag_color(who, explicit=None):
        # Remember the resolved color so the outgoing tag keeps it.
        name = nametag_plain(who)
        if explicit:
            explicit = resolve_nametag_color(explicit)
            _nametag_explicit[name] = explicit
            return explicit
        if name in _nametag_explicit:
            return _nametag_explicit[name]
        return gui.hover_color

    def nametag_text_color(color):
        # Black text on light tags (white is unreadable there); white otherwise.
        try:
            c = Color(color)
        except Exception:
            return "#ffffff"
        def lin(v):
            return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
        lum = 0.2126 * lin(c.rgb[0]) + 0.7152 * lin(c.rgb[1]) + 0.0722 * lin(c.rgb[2])
        return "#000000" if lum > 0.4 else "#ffffff"

    def nametag_track(who, what):
        # Recomputed only when the line changes, so redraws don't restart the animation.
        st = _nametag_state
        name = nametag_plain(who)
        if renpy.predicting():
            return {"swap": name != st["who"], "prev": st["who"]}
        if st["line"] != what:
            st["swap"] = (name != st["who"])
            st["prev"] = st["who"]
            st["line"] = what
            st["who"] = name
        return st

transform nametag_static(x):
    xoffset x

transform nametag_retract(x_from, x_to):
    xoffset x_from
    easein 0.8 xoffset x_to

transform nametag_extend(x_from, x_to, wait):
    xoffset x_from
    pause wait
    easeout 0.8 xoffset x_to

screen skip_toggle_key():
    key "K_TAB" action Function(toggle_skip_armed)

screen nametag_piece(name, color, w, h, anim, main, right=False):
    window:
        if main:
            id "namebox"
        style "namebox"
        at anim
        xpos (config.screen_width - 18 - w if right else 18)
        yalign 1.0
        yoffset -100
        xsize w
        ysize h
        background At(Transform("gui/nametag tab.png", crop=(117, 352, 202, 63), xalign=0.0, yalign=1.0, zoom=menu_notebook_zoom, xzoom=(-1 if right else 1), matrixcolor=ColorizeMatrix("#000000", color)), Transform(alpha=gui.textbox_alpha))
        fixed:
            xsize w
            ysize h
            $ _nt_text_color = nametag_text_color(color)
            if main:
                text name id "who":
                    style "say_label"
                    color _nt_text_color
                    xanchor (1.0 if right else 0.0)
                    yanchor 0.5
                    xpos (w - 24 if right else 24)
                    ypos int(round(h / 2.0))
                    text_align (1.0 if right else 0.0)
            else:
                text name:
                    style "say_label"
                    color _nt_text_color
                    xanchor (1.0 if right else 0.0)
                    yanchor 0.5
                    xpos (w - 24 if right else 24)
                    ypos int(round(h / 2.0))
                    text_align (1.0 if right else 0.0)

default interrupted_dialogue_height = 0

# Pass translated strings with _(); substitutions and text tags work as in dialogue.
label interrupted_dialogue(first_speaker, first_line, second_speaker, second_line):
    $ _interrupted_half_width = int(352 * menu_notebook_zoom)
    $ _interrupted_paper_left = int((config.screen_width - 912 * menu_notebook_zoom) / 2 + 114 * menu_notebook_zoom)
    $ _interrupted_right_width = max(1, min(_interrupted_half_width - 100, config.screen_width - 380 - (_interrupted_paper_left + _interrupted_half_width + 50) - 16))
    $ interrupted_dialogue_height = max(measure_dialogue_height(renpy.substitute(first_line), _interrupted_half_width - 100, gui.text_size), measure_dialogue_height(renpy.substitute(second_line), _interrupted_right_width, gui.text_size))
    first_speaker "[first_line!i]{nw}{done}"
    $ burger_interrupted_dialogue = True
    first_speaker "[first_line!i]{fast}" (multiple=2)
    second_speaker "[second_line!i]" (multiple=2)
    $ burger_interrupted_dialogue = False
    $ interrupted_dialogue_height = 0
    return

screen multiple_say(who, what, multiple, nametag=None, **kwargs):
    if burger_interrupted_dialogue and multiple and multiple[1] == 2:
        use burger_interrupted_say(who, what, multiple, nametag)
    elif multiple and multiple[1] == 2:
        $ _block = int(multiple[0])
        $ _say_base_viewport_height = max(120, gui.textbox_height - gui.dialogue_ypos - 10)
        $ _say_cap_box_height = int(config.screen_height * 0.92)
        $ _say_cap_viewport_height = max(120, _say_cap_box_height - gui.dialogue_ypos - 10)
        $ _say_content_height = estimate_dialogue_content_height(what, gui.dialogue_width, gui.text_size)
        $ _say_viewport_height = min(_say_cap_viewport_height, max(_say_base_viewport_height, _say_content_height))
        $ _say_box_height = gui.dialogue_ypos + _say_viewport_height + 10

        # Match split placement to the textbox's rendered width at current y-size.
        $ _src_w, _src_h = _multiple_textbox_source_size_safe()
        $ _src_left_w = max(1, int(_src_w / 2))
        $ _src_right_w = max(1, int(_src_w - _src_left_w))
        $ _scale = (float(_say_box_height) / float(max(1, _src_h)))
        $ _render_w = max(2, int(round(float(_src_w) * _scale)))
        $ _left_w = max(1, int(round(float(_src_left_w) * _scale)))
        $ _right_w = max(1, int(_render_w - _left_w))

        $ _split_gap = 18
        $ _split_shift_x = 220
        $ _box_base_x = int((config.screen_width - _render_w) / 2) + _split_shift_x
        $ _left_gap_push = int(_split_gap / 2)
        $ _right_gap_push = int(_split_gap - _left_gap_push)
        $ _panel_x = ((_box_base_x - _left_gap_push) if _block == 1 else (_box_base_x + _left_w + _right_gap_push))
        $ _panel_w = (_left_w if _block == 1 else _right_w)

        $ _text_pad_x = int(max(24, round(44.0 * _scale)))
        $ _namebox_x = _panel_x + int(max(12, round(24.0 * _scale)))
        $ _bg_crop = _multiple_textbox_half_crop(_block)
        $ _content_w = max(120, _panel_w - (_text_pad_x * 2))

        $ shift = 0
        $ prev_shift = 0
        $ duration = 0.0
        $ animate_shift = False
        if cinematic_textbox_shift and "bottom" in cinematic_bars_state["sides"]:
            if cinematic_bars_state["target_size"] > 0:
                $ shift = cinematic_bars_state["target_size"]
                $ prev_shift = cinematic_textbox_shift_prev_shift
                $ duration = cinematic_bars_state["duration"] if cinematic_bars_state["animate"] else 0.0
                $ animate_shift = (prev_shift != shift and duration > 0.0)
            elif cinematic_bars_state.get("retracting", False):
                $ prev_shift = cinematic_bars_state.get("retract_from", 0)
                $ duration = cinematic_bars_state["duration"]
                $ animate_shift = (prev_shift > 0 and duration > 0.0)

        if who is not None:
            window:
                id "namebox"
                style "namebox"
                at (textbox_shift_smooth(prev_shift, shift, duration) if animate_shift else textbox_shift_static(shift))
                xpos _namebox_x
                yoffset -(_say_box_height) - 20
                xminimum max(180, int(_panel_w * 0.40))
                text who id "who"

        if what is not None and what != "":
            window:
                id "window"
                style "empty"
                at (textbox_shift_smooth(prev_shift, shift, duration) if animate_shift else textbox_shift_static(shift))
                xfill False
                xpos _panel_x
                xsize _panel_w
                yalign gui.textbox_yalign
                yoffset -40
                ysize _say_box_height
                background At(Transform("gui/textbox paper unripped.png", crop=_bg_crop, xalign=0.0, yalign=1.0, xsize=_panel_w * 1.5, ysize=_say_box_height + 120, zoom=menu_notebook_zoom), Transform(alpha=gui.textbox_alpha))

                text what id "what":
                    style "say_dialogue"
                    xpos _text_pad_x
                    xsize _content_w
    else:
        use say(who, what, nametag=nametag)


transform burger_split_paper(direction):
    xoffset 0
    easeout 0.35 xoffset (direction * 18)


screen burger_interrupted_say(who, what, multiple, nametag):
    $ _block = int(multiple[0])
    $ _direction = -1 if _block == 1 else 1
    $ _paper = "gui/textbox rip left.png" if _block == 1 else "gui/textbox rip right.png"
    $ _paper_color = IdentityMatrix() if _block == 1 else TintMatrix("#fafbff") * BrightnessMatrix(6.0 / 255.0)
    $ _paper_left = int((config.screen_width - 912 * menu_notebook_zoom) / 2 + 114 * menu_notebook_zoom)
    $ _half_width = int(352 * menu_notebook_zoom)
    $ _text_width = _half_width - 100
    $ _panel_left = _paper_left + (_block - 1) * _half_width
    if _block == 2:
        $ _text_width = max(1, min(_text_width, config.screen_width - 380 - (_panel_left + 50) - 16))
    $ _box_height = min(int(config.screen_height * 0.92), max(gui.textbox_height, gui.dialogue_ypos + 18 + 4 * (gui.text_size + 10) + 20, gui.dialogue_ypos + 28 + interrupted_dialogue_height))
    $ _shift = cinematic_bars_state["target_size"] if cinematic_textbox_shift and "bottom" in cinematic_bars_state["sides"] else 0

    fixed:
        at [textbox_shift_static(_shift), burger_split_paper(_direction)]

        if who is not None:
            $ _tag_width = int(round(202 * menu_notebook_zoom))
            $ _tag_height = int(round(63 * menu_notebook_zoom))
            if _block == 1:
                use nametag_piece(who, nametag_color(who, nametag), _tag_width, _tag_height, nametag_static(nametag_shown(who)), True)
            else:
                $ _right_adjust = _paper_left + 2 * _half_width - (config.screen_width - _paper_left)
                $ _right_shown = min(18, -nametag_shown(who) + _right_adjust)
                use nametag_piece(who, nametag_color(who, nametag), _tag_width, _tag_height, nametag_extend(-nametag_hidden() + _right_adjust, _right_shown, 0.0), True, right=True)

        window:
            id "window"
            style "window"
            ysize _box_height
            background At(Frame(Transform(Crop((0, 330, 912, 187), _paper), zoom=menu_notebook_zoom, matrixcolor=_paper_color), 240, 170, 240, 40, tile=False, xsize=int(912 * menu_notebook_zoom), xalign=0.5, ysize=_box_height + 96, yalign=1.0), Transform(alpha=gui.textbox_alpha))

            if _block == 2:
                use say_side_icons(_box_height)

            viewport:
                xpos _panel_left + 50
                xsize _text_width
                ypos gui.dialogue_ypos + 18
                ymaximum _box_height - gui.dialogue_ypos - 28
                mousewheel True
                draggable "touch"

                text what id "what":
                    style "say_dialogue"
                    xpos 0
                    ypos 0
                    xsize _text_width

transform textbox_shift_smooth(prev, new, duration):
    yoffset -prev
    cinematic_ease duration yoffset -new

## Two transforms: one animated, one static
transform textbox_shift_animated(shift, duration):
    on show:
        yoffset 0
        linear duration yoffset -shift
    yoffset -shift

transform textbox_shift_static(shift):
    yoffset -shift

init python:
    _multiple_textbox_source_size = None

    def _multiple_textbox_source_size_safe():
        global _multiple_textbox_source_size

        if _multiple_textbox_source_size is None:
            try:
                _multiple_textbox_source_size = renpy.image_size("gui/textbox.png")
            except Exception:
                _multiple_textbox_source_size = (config.screen_width, gui.textbox_height)

        src_w, src_h = _multiple_textbox_source_size
        return (int(src_w), int(src_h))

    def _multiple_textbox_half_crop(block):
        """Return a crop rect for left/right half of the textbox source image."""
        src_w, src_h = _multiple_textbox_source_size_safe()
        left_w = max(1, int(src_w / 2))
        right_w = max(1, int(src_w - left_w))
        if int(block) == 1:
            return (0, 0, left_w, src_h)
        return (left_w, 0, right_w, src_h)

init python:
    def enable_cinematic_textbox_shift(enable=True):
        """
        Enables or disables shifting the textbox and namebox up with the bottom bar.
        """
        global cinematic_textbox_shift
        cinematic_textbox_shift = enable

    def _cinematic_after_say(event, interact=True, **kwargs):
        if event == "end" and interact:
            setattr(store, "cinematic_textbox_shift_prev_shift", getattr(store, "cinematic_textbox_shift_last_size", 0))
            _cinematic_bars_state = getattr(store, "cinematic_bars_state", {})
            if _cinematic_bars_state.get("retract_pending", False):
                # First click after retract — the animation played, now clear everything
                _cinematic_bars_state["retracting"] = False
                _cinematic_bars_state["retract_from"] = 0
                _cinematic_bars_state["retract_pending"] = False
    config.all_character_callbacks.append(_cinematic_after_say)

    def _cinematic_say_allow_dismiss():
        _cinematic_bars_state = getattr(store, "cinematic_bars_state", {})
        until = _cinematic_bars_state.get("block_dismiss_until", 0.0)
        if until > 0.0:
            if _cinematic_time.time() < until:
                return False
            _cinematic_bars_state["block_dismiss_until"] = 0.0
        return True
    config.say_allow_dismiss = _cinematic_say_allow_dismiss

    ## If there's a side image, display it above the text. Do not display on the
    ## phone variant - there's no room.
    # Side image support is currently disabled due to syntax issues.
    # if not renpy.variant("small"):
    #     fixed:
    #         add SideImage() xalign 0.0 yalign 1.0


## Make the namebox available for styling through the Character object.
init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height
    yoffset -40

    background At(Transform("gui/textbox paper unripped.png", xalign=0.5, yalign=1.0, zoom=menu_notebook_zoom), Transform(alpha=gui.textbox_alpha))

style namebox:
    xanchor 0.0
    xminimum 202
    xsize 202
    yanchor 1.0
    yalign 1.0
    yoffset 0
    ysize 63
    background At(Transform("gui/nametag tab.png", crop=(117, 352, 202, 63), xalign=0.0, yalign=1.0, zoom=menu_notebook_zoom, matrixcolor=ColorizeMatrix("#000000", gui.hover_color)), Transform(alpha=gui.textbox_alpha))
    padding (0, 0, 0, 0)

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign 0.5
    text_align 0.0
    yalign 0.5
    color "#ffffff"

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos + 18

    adjust_spacing False

## Input screen ################################################################
##
## This screen is used to display renpy.input. The prompt parameter is used to
## pass a text prompt in.
##
## This screen must create an input displayable with id "input" to accept the
## various input parameters.
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos + 18

            text prompt style "input_prompt"
            input id "input" default_focus True


style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


init python:
    def speak_player_reply(text, literal=False, speaker=None):
        if not text or not getattr(store, "_profile_context_active", True):
            return

        if literal:
            text = text.replace("[", "[[").replace("{", "{{")

        renpy.say(p if speaker is None else speaker, text)

    # Screen actions can't start an interaction, so the picked caption is
    # stored here and spoken once the menu interaction has returned.
    _pending_player_reply = [None]

    def set_pending_player_reply(caption, speaker=None):
        _pending_player_reply[0] = (caption, speaker)

    _display_menu = renpy.display_menu

    def menu(items, *args, **kwargs):
        # Use `menu (reply_speaker=pr):` or `"Choice" (reply_speaker=pr):`.
        reply_speaker = renpy.get_menu_args()[1].get("reply_speaker")
        _pending_player_reply[0] = None
        rv = _display_menu(items, *args, **kwargs)
        reply = _pending_player_reply[0]
        _pending_player_reply[0] = None
        if reply and not kwargs.get("predict_only", False):
            caption, choice_speaker = reply
            speak_player_reply(caption, speaker=choice_speaker if choice_speaker is not None else reply_speaker)
        return rv

    _renpy_input = renpy.input

    def player_input(*args, **kwargs):
        reply_speaker = kwargs.pop("reply_speaker", None)
        result = _renpy_input(*args, **kwargs)
        speak_player_reply(result, literal=True, speaker=reply_speaker)
        return result


## Choice screen ###############################################################
##
## This screen is used to display the in-game choices presented by the menu
## statement. The one parameter, items, is a list of objects, each with caption
## and action fields.
##
## https://www.renpy.org/doc/html/screen_special.html#choice

init python:
    import math
    import re

    _renpy_text_tag_re = re.compile(r"\{[^\}]*\}")

    def _choice_menu_id():
        filename, line = renpy.get_filename_line()
        return "%s:%s" % (filename, line)

    def _choice_caption_key(caption):
        return renpy.substitute(caption)

    def _ensure_menu_choice_history():
        legacy = getattr(persistent, "menu_choice_history", None)

        if getattr(persistent, "menu_choice_history_display", None) is None or not isinstance(persistent.menu_choice_history_display, dict):
            # Migrate legacy storage so existing data remains visible.
            persistent.menu_choice_history_display = legacy if isinstance(legacy, dict) else {}

        if getattr(persistent, "menu_choice_history_current", None) is None or not isinstance(persistent.menu_choice_history_current, dict):
            persistent.menu_choice_history_current = {}

        if not isinstance(getattr(persistent, "menu_choice_history_loop", None), dict):
            persistent.menu_choice_history_loop = {}

        if not isinstance(legacy, dict):
            persistent.menu_choice_history = {}

    def start_menu_choice_session(menu_id):
        _ensure_menu_choice_history()

        loop_id = getattr(persistent, "retry_counter", 0) or 0
        loops = persistent.menu_choice_history_loop
        previous = persistent.menu_choice_history_current.get(menu_id, [])

        # Revisiting a menu inside the same loop keeps showing the previous loop's path.
        if loops.get(menu_id) == loop_id and isinstance(previous, list):
            return

        if isinstance(previous, list) and previous:
            persistent.menu_choice_history_display[menu_id] = list(previous)

        persistent.menu_choice_history_current[menu_id] = []
        loops[menu_id] = loop_id

    def build_choice_keys(items):
        """Map id(item) -> caption key. Identical captions share one key, so history never depends on their order."""
        return {id(i): _choice_caption_key(i.caption) for i in items if i.action}

    def build_choice_dupe_index(items):
        """Map id(item) -> its position among items with the same caption."""
        seen = {}
        index = {}
        for i in items:
            if not i.action:
                continue
            base = _choice_caption_key(i.caption)
            index[id(i)] = seen.get(base, 0)
            seen[base] = seen.get(base, 0) + 1
        return index

    def is_choice_marked(marks, key, dupe_index):
        # Identical choices are interchangeable: if one was picked, the first copy is marked; two, the first two; and so on.
        return dupe_index < len(marks.get(key, []))

    def remember_menu_choice(menu_id, caption, key=None):
        _ensure_menu_choice_history()
        caption_key = key if key is not None else _choice_caption_key(caption)

        choices = persistent.menu_choice_history_current.get(menu_id, [])
        if not isinstance(choices, list):
            choices = []

        choices.append(caption_key)
        persistent.menu_choice_history_current[menu_id] = choices

    def get_menu_choice_order_marks(menu_id):
        _ensure_menu_choice_history()

        marks = {}
        choices = persistent.menu_choice_history_display.get(menu_id, [])
        if not isinstance(choices, list):
            return marks

        for idx, cap in enumerate(choices, 1):
            marks.setdefault(cap, []).append(idx)

        return marks

    def get_auto_pick_item(items, marks, keys=None):
        """Return the marked item that was chosen latest in the previous encounter."""
        if not marks:
            return None

        # The profile select menu must never auto-pick: a quit-save taken there would reload itself forever.
        if any(_choice_caption_key(i.caption).startswith("Profile ") for i in items if i.action):
            return None

        best_item = None
        best_order = -1

        for i in items:
            if not i.action:
                continue

            key = keys.get(id(i)) if keys else _choice_caption_key(i.caption)
            order_marks = marks.get(key, [])
            if not order_marks:
                continue

            last_order = order_marks[-1]
            if last_order > best_order:
                best_order = last_order
                best_item = i

        return best_item

    def underline_if_marked(text, is_marked):
        if not is_marked:
            return text
        return "{u}%s{/u}" % text

    def estimate_inline_choice_content_height(items, text_pixel_width, number_keys=False, text_size=34):
        """Estimate inline-choice content height so the textbox can grow before scrolling."""
        width = max(120.0, float(text_pixel_width))
        size = max(16.0, float(text_size))
        avg_char_px = max(7.0, size * 0.56)
        chars_per_line = max(10, int(width / avg_char_px))
        line_height = int(size + 10)
        row_padding = 6
        spacing = 4
        bullet_height = int(math.ceil(renpy.image_size("gui/bullet_loop.png")[1] * INLINE_CHOICE_BULLET_ZOOM))

        total = 0
        for i in items:
            caption = renpy.substitute(i.caption)
            prefix_chars = 3 if (number_keys and i.action is not None) else 0
            raw_lines = max(1, int(math.ceil(float(len(caption) + prefix_chars) / chars_per_line)))

            # Action rows are truncated in the resting state, so fully wrapped
            # estimates push the list too high. Cap at 2 lines to preserve
            # baseline alignment while still allowing tall menus to grow.
            if i.action is not None:
                lines = min(2, raw_lines)
            else:
                lines = raw_lines

            if i.action is None:
                total += (lines * line_height)
            else:
                total += max(lines * line_height, bullet_height) + row_padding

            total += spacing

        return max(0, total)

    def inline_choice_dimensions(items):
        width = max(120, gui.dialogue_width - gui.scrollbar_size - 120)
        padding = gui.dialogue_ypos + 15
        base = max(120, gui.textbox_height - padding - 10)
        cap = max(120, min(int(config.screen_height * 0.72), gui.textbox_height + 420) - padding - 10)
        content = estimate_inline_choice_content_height(items, width, persistent.number_keys, gui.text_size)
        viewport = min(cap, max(base, content)) if persistent.inline_choice_grow else base
        return padding + viewport + 10, viewport, content

    def dialogue_box_height(content_height):
        return min(int(config.screen_height * 0.92), max(gui.textbox_height, 50 + content_height + 10))

    def notebook_textbox_background(height):
        paper = Transform(Crop((0, 330, 912, 187), "gui/textbox paper unripped.png"), zoom=menu_notebook_zoom)
        return At(Frame(paper, 240, 170, 240, 40, tile=False, xsize=int(912 * menu_notebook_zoom), xalign=0.5, ysize=height + 96, yalign=1.0), Transform(alpha=gui.textbox_alpha))

    _dialogue_measure_cache = {}

    def measure_dialogue_height(text, text_pixel_width, text_size=34):
        # Real rendered height of the wrapped dialogue; falls back to the estimate.
        key = (text, text_pixel_width, text_size, gui.text_font, gui.text_letter_spacing, persistent.text_outline)
        if key in _dialogue_measure_cache:
            return _dialogue_measure_cache[key]
        try:
            d = Text(text or "", style="say_dialogue", xpos=0, ypos=0, xsize=text_pixel_width)
            h = int(renpy.render(d, text_pixel_width, 4000, 0, 0).get_size()[1])
            if h <= 0:
                raise ValueError("empty")
        except Exception:
            return estimate_dialogue_content_height(text, text_pixel_width, text_size)
        if len(_dialogue_measure_cache) > 300:
            _dialogue_measure_cache.clear()
        _dialogue_measure_cache[key] = h
        return h

    def estimate_dialogue_content_height(text, text_pixel_width, text_size=34):
        """Estimate dialogue content height for adaptive say-window growth."""
        width = max(140.0, float(text_pixel_width))
        size = max(16.0, float(text_size))
        avg_char_px = max(7.0, size * 0.6)
        chars_per_line = max(12, int((width - 16.0) / avg_char_px))
        line_height = int(size * 1.55)

        raw = renpy.substitute(text or "")
        cleaned = _renpy_text_tag_re.sub("", raw)
        line_count = max(1, int(math.ceil(float(len(cleaned)) / chars_per_line)))

        # Keep a little extra breathing room so larger fonts don't clip.
        return max(line_height + 12, (line_count * line_height) + int(line_height * 0.35) + 12)

screen choice(items, reply_speaker=None):
    style_prefix "choice"
    zorder 100

    if notebook_content_revealing():
        timer 0.5 action Function(notebook_finish_reveal)

    default _inline_hovered = ""
    default _menu_session_initialized = False
    default _auto_pick_scheduled = False

    if persistent.cheddar and cheddar_state["open"] and not renpy.get_screen("say"):
        fixed:
            at (notebook_ink_in if notebook_content_revealing() else notebook_ink_static)
            use cheddar_tab_piece

    ## Shift choices up when cinematic bottom bar is active.
    $ _choice_shift = cinematic_bars_state["target_size"] if cinematic_textbox_shift and "bottom" in cinematic_bars_state["sides"] and cinematic_bars_state["target_size"] > 0 else 0

    ## Number keys and choice history only apply to active items.
    $ _active = [i for i in items if i.action]

    ## Number-key map: maps each active item's id to its 1-based choice number.
    $ _num_map = {id(i): idx+1 for idx, i in enumerate(_active)}
    $ _menu_id = _choice_menu_id()

    if not _menu_session_initialized:
        $ start_menu_choice_session(_menu_id)
        $ _menu_session_initialized = True

    $ _choice_keys = build_choice_keys(_active)
    $ _choice_dupes = build_choice_dupe_index(_active)
    $ _menu_choice_marks = get_menu_choice_order_marks(_menu_id)
    $ _auto_pick_item = get_auto_pick_item(_active, _menu_choice_marks, _choice_keys)
    $ _auto_pick_delay = max(0.25, min(2.0, float(getattr(preferences, "afm_time", 15.0) or 15.0) / 15.0))

    if persistent.auto_pick_underlined_choice and preferences.afm_enable and _auto_pick_item is not None and not _auto_pick_scheduled:
        $ _auto_pick_scheduled = True
        timer _auto_pick_delay action [Function(remember_menu_choice, _menu_id, _auto_pick_item.caption, _choice_keys.get(id(_auto_pick_item))), Function(set_pending_player_reply, _auto_pick_item.caption, _auto_pick_item.kwargs.get("reply_speaker")), _auto_pick_item.action] repeat False

    ## Bind number keys 1–9 (main and numpad) to the corresponding active choice when enabled.
    if persistent.number_keys:
        for _kidx, _kitem in enumerate(_active):
            if _kidx < 9:
                key "K_%d" % (_kidx + 1) action [Function(remember_menu_choice, _menu_id, _kitem.caption, _choice_keys.get(id(_kitem))), Function(set_pending_player_reply, _kitem.caption, _kitem.kwargs.get("reply_speaker")), _kitem.action]
                key "K_KP%d" % (_kidx + 1) action [Function(remember_menu_choice, _menu_id, _kitem.caption, _choice_keys.get(id(_kitem))), Function(set_pending_player_reply, _kitem.caption, _kitem.kwargs.get("reply_speaker")), _kitem.action]

    $ _inline_text_max = max(120, gui.dialogue_width - gui.scrollbar_size - 120)
    $ _inline_top_padding = gui.dialogue_ypos + 15
    $ _inline_box_height, _inline_viewport_height, _inline_content_height = inline_choice_dimensions(items)
    $ _inline_needs_scroll = (_inline_content_height > (_inline_viewport_height + 2))
    $ _inline_top_spacer = 0

    $ notebook_set_textbox_target("choice", items, _choice_shift)

    window:
        style "window"
        at textbox_shift_static(_choice_shift)
        ysize _inline_box_height
        background notebook_textbox_background(_inline_box_height)

        viewport:
            at (notebook_ink_in if notebook_content_revealing() else notebook_ink_static)
            mousewheel True
            draggable "touch"
            scrollbars ("vertical" if _inline_needs_scroll else None)
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos _inline_top_padding
            ymaximum _inline_viewport_height

            vbox:
                style "inline_choice_vbox"
                xoffset 10
                yoffset _inline_top_spacer
                for i in items:
                    if i.action is None:
                        text i.caption style "inline_choice_caption"
                    else:
                        $ safe_caption = renpy.substitute(i.caption)
                        $ _short = truncate_to_width(safe_caption, _inline_text_max)
                        $ _choice_key = _choice_keys.get(id(i), _choice_caption_key(i.caption))
                        $ _was_marked = is_choice_marked(_menu_choice_marks, _choice_key, _choice_dupes.get(id(i), 0))
                        $ _hovering = (_inline_hovered == id(i))
                        $ _nprefix = ("%d. " % _num_map[id(i)]) if persistent.number_keys and id(i) in _num_map else ""
                        $ _base_caption = (safe_caption if _hovering else _short)
                        $ _caption_display = _nprefix + underline_if_marked(_base_caption, _was_marked)
                        button:
                            alt i.caption
                            style "inline_choice_button"
                            hovered SetScreenVariable("_inline_hovered", id(i))
                            unhovered SetScreenVariable("_inline_hovered", "")
                            action [Function(remember_menu_choice, _menu_id, i.caption, _choice_key), Function(set_pending_player_reply, i.caption, i.kwargs.get("reply_speaker")), i.action]
                            hbox:
                                spacing 20
                                $ _bullet_deaths = profile_choice_bullet_deaths(i.caption, persistent.lildeaths)
                                $ _bullet_num = min(7, max(0, _bullet_deaths))
                                $ _bullet_img = "gui/bullet_loop.png" if _bullet_num == 0 else "gui/bullet_loop%s.png" % _bullet_num
                                yalign 0.5

                                add Transform(
                                    _bullet_img,
                                    zoom=INLINE_CHOICE_BULLET_ZOOM,
                                    matrixcolor=(
                                        ColorizeMatrix(gui.hover_color, "#ffffff")
                                        if _inline_hovered == id(i)
                                        else ColorizeMatrix("#000000", "#ffffff") ##707070 is also pretty for the dark color
                                    )
                                ):
                                    yalign 0.5

                                text _caption_display:
                                    style "inline_choice_button_text"
                                    xmaximum _inline_text_max
                                    xfill True
                                    yalign 0.5

## Inline choices — choices displayed inside the dialogue box
style inline_choice_vbox:
    spacing 4
    xsize (gui.dialogue_width - gui.scrollbar_size)

style inline_choice_caption is say_dialogue:
    italic True

style inline_choice_button is default:
    background None
    padding (0, 3, 0, 3)
    xfill True

style inline_choice_button_text is default:
    properties gui.text_properties("dialogue")
    idle_color "#000000"
    hover_color gui.inline_choice_hover_text_color
    insensitive_color "#6060607f"


## Quick Menu screen ###########################################################
##
## The quick menu is displayed in-game to provide easy access to the out-of-game
## menus.

            


## This code ensures that the quick_menu screen is displayed in-game, whenever
## the player has not explicitly hidden the interface.
init python:
    def start_over_reset():
        _active_slot = int(getattr(persistent, "active_profile_slot", 1) or 1)
        _pref_keys = [
            "font_choice",
            "text_size_offset",
            "text_outline",
            "dialogue_text_color",
            "inline_hover_text_color",
            "talking_animation_mode",
            "inline_choice_grow",
            "number_keys",
            "auto_pick_underlined_choice",
            "pictureBookUnlocked",
            "gallery_unlocked",
            "menu_choice_history",
            "menu_choice_history_display",
            "menu_choice_history_current",
            "menu_choice_history_loop",
            "cheddar",
            "active_profile_slot",
            "profile_slot_data",
            "profile_preference_overrides",
            "profile_template_state",
            "profile_playtime_seconds",
            "total_playtime_seconds",
            "profile_schema_version",
        ]
        _saved = {k: getattr(persistent, k, None) for k in _pref_keys}
        persistent._clear()
        for k, v in _saved.items():
            if v is not None:
                setattr(persistent, k, v)

        # Start Over should not continue from an old quit-save; wipe active profile saves.
        try:
            profile_delete_slot(_active_slot, save_persistent=False)
        except Exception:
            try:
                qslot = profile_quitsave_slot(_active_slot)
                if renpy.can_load(qslot):
                    renpy.unlink_save(qslot)
            except Exception:
                pass

        renpy.save_persistent()

default quick_menu = True

style quick_button is default
style quick_button_text is button_text

style quick_button:
    properties gui.button_properties("quick_button")

style quick_button_text:
    properties gui.button_text_properties("quick_button")


################################################################################
## Main and Game Menu Screens
################################################################################

## Navigation screen ###########################################################
##
## This screen is included in the main and game menus, and provides navigation
## to other menus, and to start the game.

screen navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        yalign 0.5

        spacing gui.navigation_spacing

        if main_menu:

            textbutton _("Start") action [Function(set_profile_save_context), Function(profile_sync_active, True), Function(profile_save_quitsave), Start()]
            textbutton _("Profiles") action ShowMenu("profiles")
        else:

            textbutton _("History") action ShowMenu("history")
            if persistent.canSave:
                textbutton _("Save") action ShowMenu("save")
        if persistent.canSave:
            textbutton _("Load") action ShowMenu("load")

        textbutton _("Preferences") action ShowMenu("preferences")

        if main_menu and getattr(persistent, "gallery_unlocked", True):
            textbutton _("Gallery") action Start("gallery")

        if _in_replay:

            textbutton _("End Replay") action EndReplay(confirm=True)

        elif not main_menu:

            textbutton _("Main Menu") action [Function(set_profile_save_context), Function(profile_sync_active, True), Function(profile_save_quitsave), MainMenu()]

        textbutton _("About") action ShowMenu("about")
        textbutton _("Fake Credits") action ShowMenu("fake_credits")
        textbutton _("Credits") action ShowMenu("real_credits")

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

            ## Help isn't necessary or relevant to mobile devices.
            textbutton _("Help") action ShowMenu("help")
        
        if not main_menu or getattr(store, "_profile_context_active", False):
            textbutton _("Start Over") action Show("start_over_confirm")



        if renpy.variant("pc"):

            ## The quit button is banned on iOS and unnecessary on Android and
            ## Web.
            textbutton _("Quit") action [Function(set_profile_save_context), Function(profile_sync_active, True), Function(profile_save_quitsave), Quit(confirm=not main_menu)]

        if main_menu:
            null height 8
            text _("Total Playtime\n(All Profiles): \n[format_playtime_hms(profile_total_playtime_seconds(True))]")


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")

style navigation_button_text:
    properties gui.button_text_properties("navigation_button")


## Main Menu screen ############################################################
##
## Used to display the main menu when Ren'Py starts.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu

screen main_menu():

    ## This ensures that any other menu screen is replaced.
    tag menu

    use menu_notebook_backdrop
    use menu_notebook_page_content

    ## Show an update notification banner if a newer version is available.
    use update_notification

    if gui.show_name:

        vbox:
            style "main_menu_vbox"

            text "[config.name!t]":
                style "main_menu_title"

            if format_version() != config.name:
                text "[format_version()]":
                    style "main_menu_version"

    use menu_notebook_tabs_overlay


screen notebook_closed_menu(initial_tab=None):

    tag menu
    default notebook_closing = False
    default notebook_rip_reused = False
    default notebook_rip_target = (gui.textbox_height, 0)

    on "show" action If(renpy.get_screen("notebook_page_turn") is None, [SetVariable("menu_notebook_open", initial_tab is not None), SetVariable("menu_notebook_tab", initial_tab or "game"), SetVariable("menu_notebook_history_available", initial_tab == "history"), SetVariable("menu_notebook_settings_page", "main"), SetVariable("menu_notebook_game_page", "main")])

    if notebook_closing:
        timer (1.65 if notebook_rip_reused else 1.15) action [Function(notebook_start_reveal), Return()]
        use notebook_rip_art(notebook_rip_reused, *notebook_rip_target)
    else:
        fixed:
            at notebook_descend_short
            use menu_notebook_backdrop
            use menu_notebook_page_content
            use menu_notebook_tabs_overlay

    use update_notification

    key "game_menu" action (
        NullAction() if notebook_closing else
        [
            SetScreenVariable("notebook_rip_reused", notebook_rip_is_reused(notebook_current_page())),
            SetScreenVariable("notebook_rip_target", notebook_get_textbox_target()),
            Function(notebook_record_rip, notebook_current_page()),
            SetScreenVariable("notebook_closing", True),
        ]
    )
    key "mouseup_3" action (
        NullAction() if notebook_closing else
        [
            SetScreenVariable("notebook_rip_reused", notebook_rip_is_reused(notebook_current_page())),
            SetScreenVariable("notebook_rip_target", notebook_get_textbox_target()),
            Function(notebook_record_rip, notebook_current_page()),
            SetScreenVariable("notebook_closing", True),
        ]
    )


style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 420
    yfill True
    background None

style main_menu_vbox:
    xalign 1.0
    xoffset -30
    xmaximum 1200
    yalign 1.0
    yoffset -30

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")


## Game Menu screen ############################################################
##
## This lays out the basic common structure of a game menu screen. It's called
## with the screen title, and displays the background, title, and navigation.
##
## The scroll parameter can be None, or one of "viewport" or "vpgrid".
## This screen is intended to be used with one or more children, which are
## transcluded (placed) inside it.

screen game_menu(title, scroll=None, yinitial=0.0):

    style_prefix "game_menu"

    use menu_notebook_backdrop

    frame:
        style "game_menu_outer_frame"

        hbox:

            ## Reserve space for the navigation section.
            frame:
                style "game_menu_navigation_frame"

            frame:
                style "game_menu_content_frame"

                if scroll == "viewport":

                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        vbox:
                            transclude

                elif scroll == "vpgrid":

                    vpgrid:
                        cols 1
                        yinitial yinitial

                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        transclude

                else:

                    transclude

    use navigation

    textbutton _("Return"):
        style "return_button"

        action Return()

    label title

    use menu_notebook_tabs_overlay

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 45
    top_padding 180
    background None

style game_menu_navigation_frame:
    xsize 420
    yfill True

style game_menu_content_frame:
    left_margin 60
    right_margin 30
    top_margin 15

style game_menu_viewport:
    xsize 1300

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 15

style game_menu_label:
    xpos 75
    ysize 180

style game_menu_label_text:
    size gui.title_text_size
    color gui.accent_color
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -45


define menu_notebook_zoom = 2
define notebook_tape_color = "#d9c39a"
define notebook_tape_images = ("tape2.png", "tape3.png", "tape4.png", "tape5.png")
default persistent.notebook_ripped_pages = []

init python:
    renpy.session["notebook_rips_before_launch"] = list(getattr(persistent, "notebook_ripped_pages", None) or [])
default persistent.notebook_last_page = "game:main"
default menu_notebook_tab = "game"
default menu_notebook_open = False
default menu_notebook_history_available = False
default menu_notebook_hovered_tab = ""
default menu_notebook_settings_page = "main"
default menu_notebook_game_page = "main"
default profiles_copy_source = 1
define menu_notebook_tab_hover_push = 70
define menu_notebook_tab_1_x = 0
define menu_notebook_tab_2_x = 0
define menu_notebook_tab_3_x = -60
define menu_notebook_tab_4_x = 0
define menu_notebook_tab_label_4_x = 604
define menu_notebook_tab_label_4_y = 18
define menu_notebook_tab_hitbox_x_adjust = 22
define menu_notebook_tab_label_1_x = 604
define menu_notebook_tab_label_2_x = 604
define menu_notebook_tab_label_3_x = 676
define menu_notebook_tab_label_x_adjust = 0
define menu_notebook_tab_label_y_adjust = 0
define menu_notebook_tab_label_1_y = -112
define menu_notebook_tab_label_2_y = -242
define menu_notebook_tab_label_3_y = -378
define menu_notebook_tab_label_box_w = int(round(202 * menu_notebook_zoom))
define menu_notebook_tab_label_box_h = int(round(63 * menu_notebook_zoom))
define menu_notebook_tab_text_pad = 24
define menu_notebook_tab_labels = {1: (_("Info"), 30), 2: (_("Settings"), 28), 3: (_("Game"), 27), 4: (_("Help"), 30), 5: (_("History"), 28)}
define menu_notebook_tab_art_right = {1: 806, 2: 806, 3: 818, 4: 806, 5: 806}

init python:
    def menu_notebook_tab_push(n):
        # Like the nametag: slide the tab out just far enough for its label to clear the paper edge.
        label, size = menu_notebook_tab_labels[n]
        tw = Text(label, font="custom_fonts/Scribble Show.ttf", size=size).size()[0]
        paper_right = (818 - 456) * menu_notebook_zoom
        visible = menu_notebook_tab_art_right[n] - paper_right
        return max(0, int(tw) + 2 * menu_notebook_tab_text_pad - visible)
define menu_notebook_postit_grid_center_x = 0
define menu_notebook_postit_grid_center_y = 60
define menu_notebook_postit_center_spacing = 410
define menu_notebook_postit_col_spacing = int(menu_notebook_postit_center_spacing / 2)
define menu_notebook_postit_row_spacing = menu_notebook_postit_center_spacing
define menu_notebook_settings_page_col_spacing = 395
define menu_notebook_settings_page_col_left_x = -menu_notebook_settings_page_col_spacing
define menu_notebook_settings_page_col_mid_x = 0
define menu_notebook_settings_page_col_right_x = menu_notebook_settings_page_col_spacing
define menu_notebook_postit_crop = (556, 111, 190, 192)
define menu_notebook_postit_col_left_x = menu_notebook_postit_grid_center_x - menu_notebook_postit_col_spacing
define menu_notebook_postit_col_mid_x = menu_notebook_postit_grid_center_x
define menu_notebook_postit_col_right_x = menu_notebook_postit_grid_center_x + menu_notebook_postit_col_spacing
define menu_notebook_postit_row_top_y = menu_notebook_postit_grid_center_y - int(menu_notebook_postit_row_spacing / 2)
define menu_notebook_postit_row_bottom_y = menu_notebook_postit_grid_center_y + int(menu_notebook_postit_row_spacing / 2)
define menu_notebook_postit_content_y = -40
define menu_notebook_postit_font = "defaultFonts/IndieFlower-Regular.ttf"
define menu_notebook_postit_title_text_size = 34
define menu_notebook_postit_body_text_size = 28
define menu_notebook_postit_slider_text_size = 28
define menu_notebook_postit_dropdown_main_size = 32
define menu_notebook_postit_dropdown_option_size = 30


transform notebook_page_flip_right:
    # Prevent the tilted cover note's rotation from carrying over to a page.
    rotate 0

transform notebook_turn_sheet:
    yanchor 0.0
    yzoom 1.0
    easein 0.28 yzoom 0.001

transform notebook_turn_sheet_reverse:
    yanchor 0.0
    yzoom 0.001
    pause 0.16
    easeout 0.28 yzoom 1.0

transform notebook_turn_backside:
    yanchor 1.0
    yzoom 0.001
    alpha 0.0
    pause 0.28
    alpha 1.0
    easeout 0.16 yzoom 0.35
    linear 0.10 alpha 0.0

transform notebook_turn_backside_reverse:
    yanchor 1.0
    yzoom 0.35
    alpha 1.0
    easein 0.16 yzoom 0.001
    alpha 0.0

transform notebook_descend_short:
    on show:
        alpha 1.0
        yoffset -1200
        easeout 0.58 yoffset 0

transform notebook_ascend_close:
    yoffset 0
    linear 0.42 yoffset -1200

transform notebook_ink_in:
    alpha 0.0
    linear 0.45 alpha 1.0

transform notebook_ink_static:
    alpha 1.0

transform notebook_rip_upper(reused):
    yoffset 0
    pause (0.50 if reused else 0.65)
    easein 0.5 yoffset -1200

transform notebook_rip_lower(shift):
    yoffset 0
    xoffset 0
    pause 0.10
    easeout 0.08 yoffset 5 xoffset 3
    easein 0.07 yoffset 2 xoffset -2
    easeout 0.25 yoffset notebook_rip_drop(shift) xoffset 0

transform notebook_tape_release:
    alpha 1.0
    pause 0.8
    linear 0.8 alpha 0.0

init python:
    def notebook_content_revealing():
        return bool(renpy.session.get("notebook_reveal_content", False))

    def notebook_start_reveal():
        renpy.session["notebook_reveal_content"] = True

    def notebook_finish_reveal():
        renpy.session["notebook_reveal_content"] = False

    def notebook_set_textbox_target(kind, content, shift):
        if not renpy.predicting():
            renpy.session["notebook_textbox_target"] = (kind, content, shift)

    def notebook_get_textbox_target():
        target = renpy.session.get("notebook_textbox_target")
        if target is None:
            return (gui.textbox_height, 0)
        kind, content, shift = target
        if kind == "choice":
            height = inline_choice_dimensions(content)[0]
        else:
            height = dialogue_box_height(measure_dialogue_height(content, gui.dialogue_width, gui.text_size))
        return (height, shift)

    def notebook_rip_drop(shift):
        return int((config.screen_height + 517 * menu_notebook_zoom) / 2 - 513 * menu_notebook_zoom - 40 - shift)

    class NotebookFreshPeel(renpy.Displayable):
        def __init__(self, box_height, shift, **kwargs):
            super(NotebookFreshPeel, self).__init__(**kwargs)
            self.drop = notebook_rip_drop(shift)
            self.start_time = None
            self.paper = renpy.display.layout.Fixed()
            self.paper.add(renpy.display.layout.Window(
                renpy.display.layout.Null(), style="window", ysize=box_height, yoffset=-40 - shift,
                background=notebook_textbox_background(box_height)))
            self.shadow = Transform(self.paper, matrixcolor=ColorizeMatrix("#222222", "#222222"), alpha=0.35)

        def visit(self):
            return [self.paper, self.shadow]

        def render(self, width, height, st, at):
            # A tear added to an open menu inherits that menu's show time.
            if self.start_time is None:
                self.start_time = st
            st = max(0.0, st - self.start_time)
            paper = renpy.render(self.paper, width, height, st, at)
            shadow = renpy.render(self.shadow, width, height, st, at)
            result = renpy.Render(width, height)
            count = 64
            paper_left = (width - 912 * menu_notebook_zoom) / 2.0 + 114 * menu_notebook_zoom
            paper_width = 704 * menu_notebook_zoom
            settle = max(0.0, min(1.0, (st - 0.58) / 0.20))
            settle = 1.0 - (1.0 - settle) ** 2
            for index in range(count):
                left = width * index // count
                right = width * (index + 1) // count
                if right <= left:
                    continue
                position = max(0.0, min(1.0, ((left + right) / 2.0 - paper_left) / paper_width))
                start = 0.10 + 0.38 * position
                progress = max(0.0, min(1.0, (st - start) / 0.10))
                eased = 1.0 - (1.0 - progress) ** 2
                offset = int(round((-self.drop * (1.0 - eased) + 22 * eased) * (1.0 - settle)))
                if progress > 0 and settle < 1:
                    shadow_offset = offset - int(round(8 * eased * (1.0 - settle)))
                    result.blit(shadow.subsurface((left, 0, right - left, height)), (left, shadow_offset))
                result.blit(paper.subsurface((left, 0, right - left, height)), (left, offset))
            if st < 0.78:
                renpy.redraw(self, 0)
            return result

    def notebook_profile_choice_height():
        class ProfileChoice:
            action = True

            def __init__(self, caption):
                self.caption = caption

        items = [ProfileChoice("Profile %d (%s)" % (slot, profile_slot_label(slot)))
                for slot in range(1, profile_available_slot_count() + 1)]
        return inline_choice_dimensions(items)[0]

    def notebook_current_page():
        if not menu_notebook_open:
            return persistent.notebook_last_page
        if menu_notebook_tab == "game":
            return "game:" + menu_notebook_game_page
        if menu_notebook_tab == "settings":
            return "settings:" + menu_notebook_settings_page
        return menu_notebook_tab + ":main"

    def notebook_remember_page():
        persistent.notebook_last_page = notebook_current_page()

    def notebook_history_line(entry):
        dialogue = renpy.filter_text_tags(entry.what, allow=gui.history_allow_tags)
        if not entry.who:
            return dialogue
        if "{color=" in entry.who:
            missing_closes = max(0, entry.who.count("{color=") - entry.who.count("{/color}"))
            return entry.who + "{/color}" * missing_closes + ": " + dialogue
        nametag = getattr(entry, "show_args", {}).get("nametag")
        color = resolve_nametag_color(nametag) if nametag else gui.hover_color
        return "{color=%s}%s{/color}: %s" % (color, entry.who, dialogue)

    def notebook_turn_to(actions, target_tab=None, reverse=False):
        if renpy.get_screen("notebook_page_turn") is None:
            if target_tab is not None and menu_notebook_open:
                order = ("game", "settings", "info", "help", "history")
                if target_tab != menu_notebook_tab:
                    reverse = order.index(target_tab) < order.index(menu_notebook_tab)
                elif target_tab == "game":
                    reverse = menu_notebook_game_page != "main"
                elif target_tab == "settings":
                    reverse = menu_notebook_settings_page != "main"
            notebook_screen = renpy.get_screen("main_menu") is not None or renpy.get_screen("notebook_closed_menu") is not None
            if not notebook_screen:
                actions = [ShowMenu("main_menu" if main_menu else "notebook_closed_menu")] + actions
            renpy.show_screen("notebook_page_turn", actions=actions, prepare=notebook_screen, reverse=reverse)

    def notebook_begin_turn(actions):
        snapshot = renpy.screenshot_to_bytes((config.screen_width, config.screen_height))
        if snapshot is None:
            raise RuntimeError("Cannot capture the notebook page before turning it.")
        renpy.set_screen_variable("snapshot", im.Data(snapshot, "notebook-page.png"), screen="notebook_page_turn")
        renpy.run(actions)

    def notebook_page_is_ripped(page):
        return page in persistent.notebook_ripped_pages

    def notebook_main_log():
        return renpy.game.log

    def notebook_valid_rips():
        # Each rip is tied to the rollback entry that was current when it happened. A rollback
        # discards that entry, so the rip then never took place in the restored timeline.
        log = notebook_main_log()
        alive = set(id(entry) for entry in log.log)
        alive.add(id(log.current))
        records = renpy.session.get("notebook_rip_records", [])
        records[:] = [record for record in records if id(record[1]) in alive]
        return [record[0] for record in records]

    def notebook_rip_is_reused(page):
        # Persistent data can't roll back, so a page counts as already ripped only if it was
        # ripped in an earlier launch or in the current rollback timeline.
        return notebook_page_is_ripped(page) and (page in renpy.session.get("notebook_rips_before_launch", []) or page in notebook_valid_rips())

    def notebook_record_rip(page):
        if page not in persistent.notebook_ripped_pages:
            persistent.notebook_ripped_pages.append(page)
        renpy.session.setdefault("notebook_rip_records", []).append((page, notebook_main_log().current))
        persistent.notebook_last_page = page
        renpy.save_persistent()

screen notebook_rip_art(reused, box_height, shift):
    default _fresh_peel = NotebookFreshPeel(box_height, shift)
    $ _growth = box_height - gui.textbox_height
    $ _page_top = int((config.screen_height - 517 * menu_notebook_zoom) / 2)
    $ _drop = notebook_rip_drop(shift)
    fixed:
        at notebook_rip_upper(reused)
        if menu_notebook_history_available and not main_menu:
            add Transform("gui/tab 4.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, yoffset=130, matrixcolor=ColorizeMatrix("#000000", "#8E44AD"))
        add Transform("gui/tab 4.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_4_x, matrixcolor=ColorizeMatrix("#000000", "#43A047"))
        add Transform("gui/tab 1.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_1_x, matrixcolor=ColorizeMatrix("#000000", "#E53935"))
        add Transform("gui/tab 2.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_2_x, matrixcolor=ColorizeMatrix("#000000", "#1E88E5"))
        add Transform("gui/tab 3.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_3_x, matrixcolor=ColorizeMatrix("#000000", "#FDD835"))
        add Transform("gui/notebook paper full.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5)
        add Frame(Transform(Crop((0, 0, 912, 403), "gui/notebook paper ripped upper.png"), zoom=menu_notebook_zoom), 0, 80, 0, 110, tile=False, xsize=int(912 * menu_notebook_zoom), ysize=max(1, int(403 * menu_notebook_zoom - _growth)), xalign=0.5, ypos=_page_top)
        add Transform("gui/rings.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, matrixcolor=ColorizeMatrix("#000000", "#909090"))
    if reused:
        fixed:
            at notebook_rip_lower(shift)
            use notebook_rip_paper(box_height, shift, _drop)
            fixed:
                at notebook_tape_release
                for tape in notebook_tape_images:
                    add Transform("gui/" + tape, zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, yoffset=-_growth, matrixcolor=ColorizeMatrix("#000000", notebook_tape_color))
    else:
        add _fresh_peel

screen notebook_rip_paper(box_height, shift, drop):
    fixed:
        yoffset -drop
        window:
            style "window"
            at textbox_shift_static(shift)
            ysize box_height
            background notebook_textbox_background(box_height)

screen notebook_start_rip(box_height):
    modal True
    default reused = notebook_rip_is_reused("game:main")
    on "show" action Function(notebook_record_rip, "game:main")
    use notebook_rip_art(reused, box_height, 0)
    timer (1.65 if reused else 1.15) action [Function(notebook_start_reveal), Return()]

screen notebook_page_turn(actions, prepare, reverse):
    modal True
    zorder 100
    default snapshot = None

    key "game_menu" action NullAction()
    key "mouseup_3" action NullAction()
    timer 0.04 action Function(notebook_begin_turn, actions)
    timer 0.58 action Hide("notebook_page_turn")

    if snapshot is None:
        if prepare:
            if menu_notebook_open:
                add Transform("gui/notebook paper full.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5)
                if notebook_page_is_ripped(notebook_current_page()):
                    for tape in notebook_tape_images:
                        add Transform("gui/" + tape, zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, matrixcolor=ColorizeMatrix("#000000", notebook_tape_color))
            else:
                add Transform("gui/notebook paper full.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, matrixcolor=ColorizeMatrix("#7A5A32", "#E8D7BE"))
            use menu_notebook_page_content
            use menu_notebook_settings_content
    else:
        $ _zoom = menu_notebook_zoom
        $ _left = int((config.screen_width - 912 * _zoom) / 2 + 114 * _zoom)
        $ _top = int((config.screen_height - 517 * _zoom) / 2 + 40 * _zoom)
        $ _width = int(704 * _zoom)
        $ _height = int(472 * _zoom)
        $ _mask = Transform(Crop((114, 40, 704, 472), "gui/notebook paper full.png"), zoom=_zoom)
        $ _page = AlphaMask(Crop((_left, _top, _width, _height), snapshot), _mask)
        if reverse:
            add _page xpos _left ypos _top
        add Transform("gui/rings.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, matrixcolor=ColorizeMatrix("#000000", "#909090"))
        if reverse:
            add Transform(_mask, matrixcolor=ColorizeMatrix("#aaa39a", "#f0ece4")) xpos _left ypos _top at notebook_turn_backside_reverse
            fixed:
                xpos _left
                ypos _top
                xsize _width
                ysize _height
                at notebook_turn_sheet_reverse
                add Transform(_mask, yoffset=10, matrixcolor=ColorizeMatrix("#000000", "#000000"), alpha=0.25)
                fixed:
                    xsize _width
                    ysize _height
                    clipping True
                    fixed:
                        xoffset -_left
                        yoffset -_top
                        xsize config.screen_width
                        ysize config.screen_height
                        add Transform("gui/notebook paper full.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5)
                        if notebook_page_is_ripped(notebook_current_page()):
                            for tape in notebook_tape_images:
                                add Transform("gui/" + tape, zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, matrixcolor=ColorizeMatrix("#000000", notebook_tape_color))
                        use menu_notebook_page_content
                        use menu_notebook_settings_content
        else:
            fixed:
                xpos _left
                ypos _top
                xsize _width
                ysize _height
                at notebook_turn_sheet
                add Transform(_mask, yoffset=10, matrixcolor=ColorizeMatrix("#000000", "#000000"), alpha=0.25)
                add _page
            add Transform(_mask, matrixcolor=ColorizeMatrix("#aaa39a", "#f0ece4")) xpos _left ypos _top at notebook_turn_backside

    if snapshot is None:
        add Transform("gui/rings.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, matrixcolor=ColorizeMatrix("#000000", "#909090"))
    if snapshot is not None:
        use menu_notebook_active_tab

    button:
        xfill True
        yfill True
        background None
        action NullAction()


screen menu_notebook_backdrop():
    $ _tab_1_active = (menu_notebook_hovered_tab == "info")
    $ _tab_2_active = (menu_notebook_hovered_tab == "settings")
    $ _tab_3_active = (menu_notebook_hovered_tab == "game")
    $ _tab_1_on_top = menu_notebook_open and menu_notebook_tab == "info"
    $ _tab_2_on_top = menu_notebook_open and menu_notebook_tab == "settings"
    $ _tab_3_on_top = menu_notebook_open and menu_notebook_tab == "game"
    $ _tab_1_extend = _tab_1_active and not _tab_1_on_top
    $ _tab_2_extend = _tab_2_active and not _tab_2_on_top
    $ _tab_3_extend = _tab_3_active and not _tab_3_on_top
    $ _tab_4_active = (menu_notebook_hovered_tab == "help")
    $ _tab_4_on_top = menu_notebook_open and menu_notebook_tab == "help"
    $ _tab_4_extend = _tab_4_active and not _tab_4_on_top

    if menu_notebook_history_available and not main_menu:
        use menu_notebook_history_tab(menu_notebook_hovered_tab == "history" or (menu_notebook_open and menu_notebook_tab == "history"))
    add Transform("gui/tab 4.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_4_x + (menu_notebook_tab_push(4) if _tab_4_extend else 0), matrixcolor=ColorizeMatrix("#000000", "#43A047"))
    add Transform("gui/tab 1.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_1_x + (menu_notebook_tab_push(1) if _tab_1_extend else 0), matrixcolor=ColorizeMatrix("#000000", "#E53935"))
    add Transform("gui/tab 2.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_2_x + (menu_notebook_tab_push(2) if _tab_2_extend else 0), matrixcolor=ColorizeMatrix("#000000", "#1E88E5"))
    add Transform("gui/tab 3.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_3_x + (menu_notebook_tab_push(3) if _tab_3_extend else 0), matrixcolor=ColorizeMatrix("#000000", "#FDD835"))

    fixed:
        xalign 0.5
        yalign 0.5
        xoffset menu_notebook_tab_4_x + (menu_notebook_tab_push(4) if _tab_4_extend else 0) + menu_notebook_tab_label_4_x + menu_notebook_tab_label_x_adjust
        yoffset menu_notebook_tab_label_4_y + menu_notebook_tab_label_y_adjust
        xsize menu_notebook_tab_label_box_w
        ysize menu_notebook_tab_label_box_h
        text _("Help"):
            xanchor 1.0
            yanchor 0.5
            xpos menu_notebook_tab_label_box_w - menu_notebook_tab_text_pad
            ypos int(round(menu_notebook_tab_label_box_h / 2.0))
            text_align 1.0
            font "custom_fonts/Scribble Show.ttf"
            size 30
            color "#ffffff"
            outlines [(2, "#00000088", 0, 0)]

    fixed:
        xalign 0.5
        yalign 0.5
        xoffset menu_notebook_tab_1_x + (menu_notebook_tab_push(1) if _tab_1_extend else 0) + menu_notebook_tab_label_1_x + menu_notebook_tab_label_x_adjust
        yoffset menu_notebook_tab_label_1_y + menu_notebook_tab_label_y_adjust
        xsize menu_notebook_tab_label_box_w
        ysize menu_notebook_tab_label_box_h
        text _("Info"):
            xanchor 1.0
            yanchor 0.5
            xpos menu_notebook_tab_label_box_w - menu_notebook_tab_text_pad
            ypos int(round(menu_notebook_tab_label_box_h / 2.0))
            text_align 1.0
            font "custom_fonts/Scribble Show.ttf"
            size 30
            color "#ffffff"
            outlines [(2, "#00000088", 0, 0)]

    fixed:
        xalign 0.5
        yalign 0.5
        xoffset menu_notebook_tab_2_x + (menu_notebook_tab_push(2) if _tab_2_extend else 0) + menu_notebook_tab_label_2_x + menu_notebook_tab_label_x_adjust
        yoffset menu_notebook_tab_label_2_y + menu_notebook_tab_label_y_adjust
        xsize menu_notebook_tab_label_box_w
        ysize menu_notebook_tab_label_box_h
        text _("Settings"):
            xanchor 1.0
            yanchor 0.5
            xpos menu_notebook_tab_label_box_w - menu_notebook_tab_text_pad
            ypos int(round(menu_notebook_tab_label_box_h / 2.0))
            text_align 1.0
            font "custom_fonts/Scribble Show.ttf"
            size 28
            color "#ffffff"
            outlines [(2, "#00000088", 0, 0)]

    fixed:
        xalign 0.5
        yalign 0.5
        xoffset menu_notebook_tab_3_x + (menu_notebook_tab_push(3) if _tab_3_extend else 0) + menu_notebook_tab_label_3_x + menu_notebook_tab_label_x_adjust
        yoffset menu_notebook_tab_label_3_y + menu_notebook_tab_label_y_adjust
        xsize menu_notebook_tab_label_box_w
        ysize menu_notebook_tab_label_box_h
        text _("Game"):
            xanchor 1.0
            yanchor 0.5
            xpos menu_notebook_tab_label_box_w - menu_notebook_tab_text_pad
            ypos int(round(menu_notebook_tab_label_box_h / 2.0))
            text_align 1.0
            font "custom_fonts/Scribble Show.ttf"
            size 27
            color "#ffffff"
            outlines [(2, "#00000088", 0, 0)]

    if menu_notebook_open:
        add Transform("gui/notebook paper full.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5)
        if notebook_page_is_ripped(notebook_current_page()):
            for tape in notebook_tape_images:
                add Transform("gui/" + tape, zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, matrixcolor=ColorizeMatrix("#000000", notebook_tape_color))
    else:
        add Transform("gui/notebook paper full.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, matrixcolor=ColorizeMatrix("#7A5A32", "#E8D7BE"))
    add Transform("gui/rings.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, matrixcolor=ColorizeMatrix("#000000", "#909090"))
    use menu_notebook_active_tab
    use menu_notebook_settings_content


screen menu_notebook_history_tab(extend=False):
    $ _push = menu_notebook_tab_push(5) if extend else 0
    add Transform("gui/tab 4.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=_push, yoffset=130, matrixcolor=ColorizeMatrix("#000000", "#8E44AD"))
    fixed:
        xalign 0.5
        yalign 0.5
        xoffset menu_notebook_tab_label_4_x + menu_notebook_tab_label_x_adjust + _push
        yoffset menu_notebook_tab_label_4_y + menu_notebook_tab_label_y_adjust + 130
        xsize menu_notebook_tab_label_box_w
        ysize menu_notebook_tab_label_box_h
        text _("History"):
            xanchor 1.0
            yanchor 0.5
            xpos menu_notebook_tab_label_box_w - menu_notebook_tab_text_pad
            ypos int(round(menu_notebook_tab_label_box_h / 2.0))
            text_align 1.0
            font "custom_fonts/Scribble Show.ttf"
            size 28
            color "#ffffff"
            outlines [(2, "#00000088", 0, 0)]


screen menu_notebook_active_tab():
    # Draw the selected tab above the paper so it appears attached to the active page.
    if menu_notebook_open and menu_notebook_tab == "info":
        add Transform("gui/tab 1.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_1_x, matrixcolor=ColorizeMatrix("#000000", "#E53935"))

        fixed:
            xalign 0.5
            yalign 0.5
            xoffset menu_notebook_tab_1_x + menu_notebook_tab_label_1_x + menu_notebook_tab_label_x_adjust
            yoffset menu_notebook_tab_label_1_y + menu_notebook_tab_label_y_adjust
            xsize menu_notebook_tab_label_box_w
            ysize menu_notebook_tab_label_box_h
            text _("Info"):
                xanchor 1.0
                yanchor 0.5
                xpos menu_notebook_tab_label_box_w - menu_notebook_tab_text_pad
                ypos int(round(menu_notebook_tab_label_box_h / 2.0))
                text_align 1.0
                font "custom_fonts/Scribble Show.ttf"
                size 30
                color "#ffffff"
                outlines [(2, "#00000088", 0, 0)]

    elif menu_notebook_open and menu_notebook_tab == "settings":
        add Transform("gui/tab 2.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_2_x, matrixcolor=ColorizeMatrix("#000000", "#1E88E5"))

        fixed:
            xalign 0.5
            yalign 0.5
            xoffset menu_notebook_tab_2_x + menu_notebook_tab_label_2_x + menu_notebook_tab_label_x_adjust
            yoffset menu_notebook_tab_label_2_y + menu_notebook_tab_label_y_adjust
            xsize menu_notebook_tab_label_box_w
            ysize menu_notebook_tab_label_box_h
            text _("Settings"):
                xanchor 1.0
                yanchor 0.5
                xpos menu_notebook_tab_label_box_w - menu_notebook_tab_text_pad
                ypos int(round(menu_notebook_tab_label_box_h / 2.0))
                text_align 1.0
                font "custom_fonts/Scribble Show.ttf"
                size 28
                color "#ffffff"
                outlines [(2, "#00000088", 0, 0)]

    elif menu_notebook_open and menu_notebook_tab == "game":
        add Transform("gui/tab 3.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_3_x, matrixcolor=ColorizeMatrix("#000000", "#FDD835"))

        fixed:
            xalign 0.5
            yalign 0.5
            xoffset menu_notebook_tab_3_x + menu_notebook_tab_label_3_x + menu_notebook_tab_label_x_adjust
            yoffset menu_notebook_tab_label_3_y + menu_notebook_tab_label_y_adjust
            xsize menu_notebook_tab_label_box_w
            ysize menu_notebook_tab_label_box_h
            text _("Game"):
                xanchor 1.0
                yanchor 0.5
                xpos menu_notebook_tab_label_box_w - menu_notebook_tab_text_pad
                ypos int(round(menu_notebook_tab_label_box_h / 2.0))
                text_align 1.0
                font "custom_fonts/Scribble Show.ttf"
                size 27
                color "#ffffff"
                outlines [(2, "#00000088", 0, 0)]

    if menu_notebook_open and menu_notebook_tab == "help":
        add Transform("gui/tab 4.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_4_x, matrixcolor=ColorizeMatrix("#000000", "#43A047"))

        fixed:
            xalign 0.5
            yalign 0.5
            xoffset menu_notebook_tab_4_x + menu_notebook_tab_label_4_x + menu_notebook_tab_label_x_adjust
            yoffset menu_notebook_tab_label_4_y + menu_notebook_tab_label_y_adjust
            xsize menu_notebook_tab_label_box_w
            ysize menu_notebook_tab_label_box_h
            text _("Help"):
                xanchor 1.0
                yanchor 0.5
                xpos menu_notebook_tab_label_box_w - menu_notebook_tab_text_pad
                ypos int(round(menu_notebook_tab_label_box_h / 2.0))
                text_align 1.0
                font "custom_fonts/Scribble Show.ttf"
                size 30
                color "#ffffff"
                outlines [(2, "#00000088", 0, 0)]

screen menu_notebook_settings_content():
    if menu_notebook_open and menu_notebook_tab == "settings":
        # 2x2 corner layout: top-left/top-right and bottom-left/bottom-right.
        if menu_notebook_settings_page == "text_appearance":
            use notebook_text_appearance_page(back_action=Function(notebook_turn_to, [SetVariable("menu_notebook_settings_page", "main"), Function(notebook_remember_page)], reverse=True))
        else:
            use notebook_sound_settings_postit(menu_notebook_postit_col_left_x, menu_notebook_postit_row_top_y)
            use notebook_display_choices_postit(menu_notebook_postit_col_right_x, menu_notebook_postit_row_top_y)
            use notebook_character_postit(menu_notebook_postit_col_left_x, menu_notebook_postit_row_bottom_y)
            use notebook_text_flow_postit(menu_notebook_postit_col_right_x, menu_notebook_postit_row_bottom_y)


screen menu_notebook_tabs_overlay():
    $ _tab_1_active = (menu_notebook_hovered_tab == "info")
    $ _tab_2_active = (menu_notebook_hovered_tab == "settings")
    $ _tab_3_active = (menu_notebook_hovered_tab == "game")

    if menu_notebook_history_available and not main_menu:
        imagebutton:
            idle Transform("gui/tab 4.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_hitbox_x_adjust, yoffset=130, alpha=0.01)
            hover Transform("gui/tab 4.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_hitbox_x_adjust, yoffset=130, alpha=0.01)
            action Function(notebook_turn_to, [SetVariable("menu_notebook_tab", "history"), SetVariable("menu_notebook_open", True), Function(notebook_remember_page)], target_tab="history")
            hovered SetVariable("menu_notebook_hovered_tab", "history")
            unhovered SetVariable("menu_notebook_hovered_tab", "")
            focus_mask True

    imagebutton:
        idle Transform("gui/tab 4.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_4_x + menu_notebook_tab_hitbox_x_adjust, alpha=0.01)
        hover Transform("gui/tab 4.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_4_x + menu_notebook_tab_hitbox_x_adjust, alpha=0.01)
        action Function(notebook_turn_to, [SetVariable("menu_notebook_tab", "help"), SetVariable("menu_notebook_open", True), Function(notebook_remember_page)], target_tab="help")
        hovered SetVariable("menu_notebook_hovered_tab", "help")
        unhovered SetVariable("menu_notebook_hovered_tab", "")
        focus_mask True

    imagebutton:
        idle Transform("gui/tab 1.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_1_x + menu_notebook_tab_hitbox_x_adjust, alpha=0.01)
        hover Transform("gui/tab 1.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_1_x + menu_notebook_tab_hitbox_x_adjust, alpha=0.01)
        action Function(notebook_turn_to, [SetVariable("menu_notebook_tab", "info"), SetVariable("menu_notebook_open", True), Function(notebook_remember_page)], target_tab="info")
        hovered SetVariable("menu_notebook_hovered_tab", "info")
        unhovered SetVariable("menu_notebook_hovered_tab", "")
        focus_mask True

    imagebutton:
        idle Transform("gui/tab 2.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_2_x + menu_notebook_tab_hitbox_x_adjust, alpha=0.01)
        hover Transform("gui/tab 2.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_2_x + menu_notebook_tab_hitbox_x_adjust, alpha=0.01)
        action Function(notebook_turn_to, [SetVariable("menu_notebook_tab", "settings"), SetVariable("menu_notebook_open", True), SetVariable("menu_notebook_settings_page", "main"), Function(notebook_remember_page)], target_tab="settings")
        hovered SetVariable("menu_notebook_hovered_tab", "settings")
        unhovered SetVariable("menu_notebook_hovered_tab", "")
        focus_mask True

    imagebutton:
        idle Transform("gui/tab 3.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_3_x + menu_notebook_tab_hitbox_x_adjust, alpha=0.01)
        hover Transform("gui/tab 3.png", zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, xoffset=menu_notebook_tab_3_x + menu_notebook_tab_hitbox_x_adjust, alpha=0.01)
        action Function(notebook_turn_to, [SetVariable("menu_notebook_tab", "game"), SetVariable("menu_notebook_open", True), SetVariable("menu_notebook_game_page", "main"), Function(notebook_remember_page)], target_tab="game")
        hovered SetVariable("menu_notebook_hovered_tab", "game")
        unhovered SetVariable("menu_notebook_hovered_tab", "")
        focus_mask True


screen menu_notebook_page_content():
    frame:
        background None
        xalign 0.5
        yalign 0.5
        xsize (1320 if menu_notebook_open and menu_notebook_tab == "history" else 1280)
        ysize (900 if menu_notebook_open and menu_notebook_tab == "history" else 760)

        if not menu_notebook_open:
            if main_menu:
                use thanks_note

        elif menu_notebook_tab == "game" and menu_notebook_game_page == "profiles":
            use notebook_profiles_page

        elif menu_notebook_tab == "game":
            vbox:
                style_prefix "postit"
                at notebook_page_flip_right
                spacing 18
                xalign 0.48
                yalign 0.56

                text _("Game") size 52 color "#2d2d2d"

                textbutton _("Start") action [Function(set_profile_save_context), Function(profile_sync_active, True), Function(profile_save_quitsave), Start()] style "postit_button"
                if persistent.canSave:
                    textbutton _("Load") action ShowMenu("load") style "postit_button"
                textbutton _("Profiles") action Function(notebook_turn_to, [Function(profile_sync_active), SetVariable("profiles_copy_source", int(persistent.active_profile_slot)), SetVariable("menu_notebook_game_page", "profiles"), Function(notebook_remember_page)]) style "postit_button"
                textbutton _("Quit") action [Function(set_profile_save_context), Function(profile_sync_active, True), Function(profile_save_quitsave), Quit(confirm=False)] style "postit_button"

        elif menu_notebook_tab == "info":
            vbox:
                style_prefix "postit"
                at notebook_page_flip_right
                spacing 14
                xalign 0.48
                yalign 0.56

                text _("Info") size 52 color "#2d2d2d"

                textbutton _("About") action ShowMenu("about") style "postit_button"
                textbutton _("Fake Credits") action ShowMenu("fake_credits") style "postit_button"
                textbutton _("Credits") action ShowMenu("real_credits") style "postit_button"
                if main_menu and getattr(persistent, "gallery_unlocked", True):
                    textbutton _("Gallery") action Start("gallery") style "postit_button"
                if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):
                    textbutton _("Help") action ShowMenu("help") style "postit_button"

        elif menu_notebook_tab == "help":
            use notebook_help_page

        elif menu_notebook_tab == "history":
            use notebook_history_page

        else:
            fixed:
                at notebook_page_flip_right
                xalign 0.48
                yalign 0.56
                xsize 1060
                ysize 620


screen notebook_history_page():
    vbox:
        at notebook_page_flip_right
        xpos -85
        yalign 0.5
        xsize 1280
        ysize 850
        spacing 16

        text _("History") size 52 color "#2d2d2d"

        viewport:
            yinitial 1.0
            scrollbars "vertical"
            mousewheel True
            draggable True
            pagekeys True
            xfill True
            yfill True

            vbox:
                xfill True
                spacing 12
                for h in _history_list:
                    text notebook_history_line(h):
                        substitute False
                        color "#2d2d2d"

                if not _history_list:
                    text _("The dialogue history is empty.") color "#2d2d2d"


screen notebook_help_page():
    add InputDeviceWatcher()

    vbox:
        style_prefix "nbhelp"
        at notebook_page_flip_right
        xalign 0.48
        xoffset 90
        yalign 0.56
        xsize 760
        ysize 600
        spacing 14

        text _("Help") size 52 color "#2d2d2d" xalign 0.25

        hbox:
            xalign 0.25
            spacing 24
            textbutton _("Keyboard") action SetVariable("last_input_device", "keyboard")
            textbutton _("Mouse") action SetVariable("last_input_device", "mouse")
            if GamepadExists():
                textbutton _("Gamepad") action SetVariable("last_input_device", "gamepad")

        viewport:
            scrollbars "vertical"
            mousewheel True
            draggable True
            xalign 0.0
            xsize 500
            yfill True

            vbox:
                xsize 400
                spacing 10
                if last_input_device == "keyboard":
                    use keyboard_help
                elif last_input_device == "mouse":
                    use mouse_help
                elif last_input_device == "gamepad":
                    use gamepad_help


style nbhelp_vbox is vbox
style nbhelp_hbox is hbox
style nbhelp_button is default
style nbhelp_button_text is default
style nbhelp_label is default
style nbhelp_label_text is default
style nbhelp_text is default

style nbhelp_hbox:
    spacing 24
    xalign 0.0
    yalign 0.0

style nbhelp_button_text:
    font menu_notebook_postit_font
    size 32
    color "#2d2d2d"
    hover_color "#0b5cad"
    selected_color "#0b5cad"
    selected_underline True

style nbhelp_label:
    xsize 130
    yalign 0.0
    padding (0, 0)

style nbhelp_label_text:
    font menu_notebook_postit_font
    size 28
    color "#0b5cad"
    xalign 0.0
    textalign 0.0
    yalign 0.0

style nbhelp_text:
    font menu_notebook_postit_font
    size 28
    color "#2d2d2d"
    xsize 240
    yalign 0.0
    line_spacing 0


screen notebook_overlay_slider(slider_value, slider_width=160):
    fixed:
        xsize slider_width
        ysize 14

        bar:
            value slider_value
            style "notebook_pref_slider_core"
            xsize slider_width

        # Keep the empty bar art on top so fill appears underneath it.
        add Frame(Transform("gui/horizontal bar empty.png", crop=(575, 177, 83, 14), matrixcolor=ColorizeMatrix("#000000", "#111111")), 7, 0, 7, 0, tile=False) xsize slider_width ysize 14


screen notebook_sound_settings_postit(xpos, ypos):
    fixed:
        xalign 0.5
        yalign 0.5
        xoffset xpos
        yoffset ypos
        xsize 260
        ysize 220

        add Transform("gui/post it 1.png", crop=menu_notebook_postit_crop, zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, matrixcolor=ColorizeMatrix("#000000", "#F4E7A3"))

        vbox:
            style_prefix "postit"
            xalign 0.5
            ypos menu_notebook_postit_content_y
            xsize 220
            spacing 8

            text _("Sound"):
                xalign 0.5
                style "postit_title_text"

            fixed:
                xalign 0.5
                xsize 220
                ysize 158

                $ _col_w = 96
                $ _left_x = 4
                $ _right_x = 120
                $ _top_y = 4
                $ _bottom_y = 78
                $ _bar_y = 34

                if config.has_music or config.has_sound or config.has_voice:
                    fixed:
                        xpos _left_x
                        ypos _top_y
                        xsize _col_w
                        ysize 72
                        text _("Main"):
                            xsize _col_w
                            size menu_notebook_postit_slider_text_size
                            color "#2d2d2d"
                            font menu_notebook_postit_font
                            layout "subtitle"
                        fixed:
                            ypos _bar_y
                            xsize _col_w
                            use notebook_overlay_slider(slider_value=Preference("mixer main volume"), slider_width=_col_w)

                if config.has_music:
                    fixed:
                        xpos _right_x
                        ypos _bottom_y
                        xsize _col_w
                        ysize 72 #TODO: Do not make this a fixed height if possible, it should be possible to be adaptable.
                        text _("Music"):
                            xsize _col_w
                            size menu_notebook_postit_slider_text_size
                            color "#2d2d2d"
                            font menu_notebook_postit_font
                            layout "subtitle"
                        fixed:
                            ypos _bar_y
                            xsize _col_w
                            use notebook_overlay_slider(slider_value=Preference("music volume"), slider_width=_col_w)

                if config.has_voice:
                    fixed:
                        xpos _right_x
                        ypos _top_y
                        xsize _col_w
                        ysize 72
                        text _("Voice"):
                            xsize _col_w
                            size menu_notebook_postit_slider_text_size
                            color "#2d2d2d"
                            font menu_notebook_postit_font
                            layout "subtitle"
                        fixed:
                            ypos _bar_y
                            xsize _col_w
                            use notebook_overlay_slider(slider_value=Preference("voice volume"), slider_width=_col_w)

                if config.has_sound:
                    fixed:
                        xpos _left_x
                        ypos _bottom_y
                        xsize _col_w
                        ysize 72
                        text _("Effects"):
                            xsize _col_w
                            size menu_notebook_postit_slider_text_size
                            color "#2d2d2d"
                            font menu_notebook_postit_font
                            layout "subtitle"
                        fixed:
                            ypos _bar_y
                            xsize _col_w
                            use notebook_overlay_slider(slider_value=Preference("sound volume"), slider_width=_col_w)

                

            if config.has_music or config.has_sound or config.has_voice:
                textbutton _("Mute All"):
                    xalign 0.5
                    action Preference("all mute", "toggle")
                    style "postit_mute_all_button"


screen notebook_display_choices_postit(xpos, ypos):
    default display_open = False
    default choices_open = False

    fixed:
        xalign 0.5
        yalign 0.5
        xoffset xpos
        yoffset ypos
        xsize 260
        ysize 220

        add Transform("gui/post it 1.png", crop=menu_notebook_postit_crop, zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, matrixcolor=ColorizeMatrix("#000000", "#F4E7A3"))

        vbox:
            style_prefix "postit"
            xalign 0.5
            ypos menu_notebook_postit_content_y
            xsize 232
            spacing 3

            text _("Display"):
                xalign 0.5
                style "postit_title_text"

            if renpy.variant("pc") or renpy.variant("web"):
                vbox:
                    spacing 1

                    textbutton _("Display"):
                        action [ToggleLocalVariable("display_open"), SetLocalVariable("choices_open", False)]
                        style "postit_dropdown_toggle_button"

                    if display_open:
                        textbutton _("Window") action Preference("display", "window") style "postit_dropdown_button"
                        textbutton _("Fullscreen") action Preference("display", "fullscreen") style "postit_dropdown_button"

            textbutton _("Text Appearance..."):
                action Function(notebook_turn_to, [SetVariable("menu_notebook_settings_page", "text_appearance"), Function(notebook_remember_page)])
                style "postit_dropdown_button"

            vbox:
                spacing 1

                textbutton _("Choice Options"):
                    action [ToggleLocalVariable("choices_open"), SetLocalVariable("display_open", False)]
                    style "postit_dropdown_toggle_button"

                if choices_open:
                    textbutton _("Grow Inline") action ToggleField(persistent, "inline_choice_grow") style "postit_dropdown_button"
                    textbutton _("Number Keys") action ToggleField(persistent, "number_keys") style "postit_dropdown_button"
                    textbutton _("Auto Pick") action ToggleField(persistent, "auto_pick_underlined_choice") style "postit_dropdown_button"


screen notebook_character_postit(xpos, ypos):
    fixed:
        xalign 0.5
        yalign 0.5
        xoffset xpos
        yoffset ypos
        xsize 260
        ysize 220

        add Transform("gui/post it 1.png", crop=menu_notebook_postit_crop, zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, matrixcolor=ColorizeMatrix("#000000", "#F4E7A3"))

        vbox:
            style_prefix "postit"
            xalign 0.5
            ypos menu_notebook_postit_content_y
            xsize 220
            spacing 10

            text _("Character"):
                xalign 0.5
                style "postit_title_text"

            textbutton _("Change Character Info") action Show("change_names_menu")
            textbutton _("Change Your Name") action [SetVariable("from_menu", True), Start("nameSelect")]


screen notebook_text_flow_postit(xpos, ypos):
    fixed:
        xalign 0.5
        yalign 0.5
        xoffset xpos
        yoffset ypos
        xsize 260
        ysize 220

        add Transform("gui/post it 1.png", crop=menu_notebook_postit_crop, zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, matrixcolor=ColorizeMatrix("#000000", "#F4E7A3"))

        vbox:
            style_prefix "postit"
            xalign 0.5
            ypos menu_notebook_postit_content_y
            xsize 220
            spacing 6

            text _("Text Flow"):
                xalign 0.5
                style "postit_title_text"

            fixed:
                xalign 0.5
                xsize 220
                ysize 112

                $ _col_w = 90
                $ _left_x = 0
                $ _right_x = 130
                $ _label_y = 0
                $ _bar_y = 34
                $ _value_y = 66

                fixed:
                    xpos _left_x
                    ypos _label_y
                    xsize _col_w
                    ysize 100

                    text _("Text Speed"):
                        xsize _col_w
                        size 24
                        color "#2d2d2d"
                        font menu_notebook_postit_font
                        layout "nobreak"

                    fixed:
                        ypos _bar_y
                        xsize _col_w
                        use notebook_overlay_slider(slider_value=Preference("text speed"), slider_width=_col_w)

                    if preferences.text_cps == 0:
                        text _("Instant"):
                            xpos 0
                            ypos _value_y
                            xsize _col_w
                            size 22
                            color "#2d2d2d"
                            layout "nobreak"
                    else:
                        text "[int(preferences.text_cps)] chars/sec":
                            xpos 0
                            ypos _value_y
                            xsize _col_w
                            size 22
                            color "#2d2d2d"
                            layout "nobreak"

                fixed:
                    xpos _right_x
                    ypos _label_y
                    xsize _col_w
                    ysize 100

                    text _("Auto-Forward"):
                        xsize _col_w
                        size 24
                        color "#2d2d2d"
                        font menu_notebook_postit_font
                        layout "nobreak"

                    fixed:
                        ypos _bar_y
                        xsize _col_w
                        use notebook_overlay_slider(slider_value=Preference("auto-forward time"), slider_width=_col_w)

                    text "[skip_delay_seconds():.1f] sec/line":
                        xpos 0
                        ypos _value_y
                        xsize _col_w
                        size 22
                        color "#2d2d2d"
                        layout "nobreak"

            vbox:
                xalign 0.5
                xsize 220
                spacing 0

                text _("Skip Options"):
                    xalign 0.5
                    size 22
                    color "#2d2d2d"
                    font menu_notebook_postit_font

                textbutton _("Unseen Text"):
                    action Preference("skip", "toggle")
                    xalign 0.5
                    xsize 220
                    style "postit_mute_all_button"
                    text_style "postit_skip_button_text"

                textbutton _("After Choices"):
                    action Preference("after choices", "toggle")
                    xalign 0.5
                    xsize 220
                    style "postit_mute_all_button"
                    text_style "postit_skip_button_text"

                textbutton _("Transitions"):
                    action InvertSelected(Preference("transitions", "toggle"))
                    xalign 0.5
                    xsize 220
                    style "postit_mute_all_button"
                    text_style "postit_skip_button_text"


screen notebook_text_appearance_fonts_postit(xpos, ypos):
    default font_open = False
    default customfont_open = False
    default outline_open = False

    fixed:
        xalign 0.5
        yalign 0.5
        xoffset xpos
        yoffset ypos
        xsize 260
        ysize 220

        add Transform("gui/post it 1.png", crop=menu_notebook_postit_crop, zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, matrixcolor=ColorizeMatrix("#000000", "#F4E7A3"))

        vbox:
            style_prefix "postit"
            xalign 0.5
            ypos menu_notebook_postit_content_y
            xsize 220
            spacing 2

            text _("Text"):
                xalign 0.5
                size 30
                style "postit_title_text"

            textbutton ("[current_font().replace('-Regular','').replace('-',' ').replace('.ttf','').replace('.otf','').split('/')[-1]]  {font=DejaVuSans.ttf}[u'▲' if font_open else u'▼']{/font}"):
                action ToggleLocalVariable("font_open")
                style "postit_dropdown_toggle_button"
                text_size 26

            if font_open:
                frame:
                    padding (8, 6, 8, 6)
                    vbox:
                        style_prefix "postit_radio"
                        textbutton _("Default (DejaVu)"):
                            action [SetFont("DejaVuSans.ttf"), SetLocalVariable("font_open", False)]
                            text_font "DejaVuSans.ttf"
                            text_size 24
                        textbutton _("Pacifico"):
                            action [SetFont("defaultFonts/Pacifico-Regular.ttf"), SetLocalVariable("font_open", False)]
                            text_font "defaultFonts/Pacifico-Regular.ttf"
                            text_size 24
                        textbutton _("Indie Flower"):
                            action [SetFont("defaultFonts/IndieFlower-Regular.ttf"), SetLocalVariable("font_open", False)]
                            text_font "defaultFonts/IndieFlower-Regular.ttf"
                            text_size 24
                        textbutton _("Shadows Into Light"):
                            action [SetFont("defaultFonts/ShadowsIntoLight-Regular.ttf"), SetLocalVariable("font_open", False)]
                            text_font "defaultFonts/ShadowsIntoLight-Regular.ttf"
                            text_size 24

                        if CUSTOM_FONTS:
                            null height 4
                            for _cname, _cfile in CUSTOM_FONTS:
                                textbutton _(_cname):
                                    action [SetFont(_cfile), SetLocalVariable("font_open", False)]
                                    text_font _cfile
                                    text_size 24

            text _("Text Size"):
                size 24
                color "#2d2d2d"
                font menu_notebook_postit_font

            use notebook_overlay_slider(slider_value=TextSizeValue(), slider_width=160)

            textbutton ("[persistent.text_outline.capitalize()]  {font=DejaVuSans.ttf}[u'▲' if outline_open else u'▼']{/font}"):
                action ToggleLocalVariable("outline_open")
                style "postit_dropdown_toggle_button"
                text_size 26

            if outline_open:
                frame:
                    padding (8, 6, 8, 6)
                    vbox:
                        style_prefix "postit_radio"
                        textbutton _("None"):
                            action [SetTextOutline("none"), SetLocalVariable("outline_open", False)]
                            text_size 24
                        textbutton _("Outline"):
                            action [SetTextOutline("outline"), SetLocalVariable("outline_open", False)]
                            text_size 24
                        textbutton _("Shadow"):
                            action [SetTextOutline("shadow"), SetLocalVariable("outline_open", False)]
                            text_size 24

            hbox:
                spacing 10

                vbox:
                    xsize 100
                    spacing 2

                    text _("Textbox Spacing"):
                        size 22
                        color "#2d2d2d"
                        font menu_notebook_postit_font

                    use notebook_overlay_slider(slider_value=LetterSpacingValue(), slider_width=100)

                vbox:
                    xsize 100
                    spacing 2

                    text _("Textbox Opacity"):
                        size 22
                        color "#2d2d2d"
                        font menu_notebook_postit_font

                    use notebook_overlay_slider(slider_value=TextboxOpacityValue(), slider_width=100)


screen notebook_text_appearance_colors_postit(xpos, ypos):
    default color_picker_open = None
    default dialogue_text_color_draft = getattr(persistent, "dialogue_text_color", "#404040")
    default inline_hover_text_color_draft = getattr(persistent, "inline_hover_text_color", "#336600")

    fixed:
        xalign 0.5
        yalign 0.5
        xoffset xpos
        yoffset ypos
        xsize 260
        ysize 220

        add Transform("gui/post it 1.png", crop=menu_notebook_postit_crop, zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, matrixcolor=ColorizeMatrix("#000000", "#F4E7A3"))

        vbox:
            style_prefix "postit"
            xalign 0.5
            ypos menu_notebook_postit_content_y
            xsize 220
            spacing 3

            text _("Colors"):
                xalign 0.5
                size 30
                style "postit_title_text"

            textbutton _("Text Color"):
                action SetLocalVariable("color_picker_open", None if color_picker_open == "text" else "text")
                style "postit_dropdown_toggle_button"
                text_size 26

            if color_picker_open == "text":
                frame:
                    padding (10, 8, 10, 8)
                    background Transform(Frame("gui/frame_outline.png", gui.frame_borders, tile=gui.frame_tile), matrixcolor=ColorizeMatrix("#ffffff", getattr(persistent, "dialogue_text_color", "#404040")))
                    vbox:
                        spacing 8
                        hbox:
                            spacing 10
                            frame:
                                background Solid("#ffffff18")
                                padding (8, 4)
                                xsize 170
                                yminimum 40
                                input:
                                    id "dialogue_text_color_input"
                                    color getattr(persistent, "dialogue_text_color", "#404040")
                                    value LocalVariableInputValue("dialogue_text_color_draft")
                                    length 7
                                    allow "#0123456789abcdefABCDEF"
                                    xfill True
                                    yalign 0.5
                                    style "input"
                            textbutton _("Apply"):
                                action Function(request_dialogue_text_color_apply, dialogue_text_color_draft)
                                text_size 24
                            textbutton _("Default"):
                                action [SetLocalVariable("dialogue_text_color_draft", "#404040"), Function(sync_color_input, "dialogue_text_color_input", "#404040"), Function(request_dialogue_text_color_apply, "#404040")]
                                text_size 24

                        hbox:
                            spacing 8
                            for _label, _color in DIALOGUE_COLOR_PRESETS:
                                button:
                                    xsize 34
                                    ysize 24
                                    padding (0, 0)
                                    background Solid(_color)
                                    hover_background Solid(_color)
                                    focus_mask None
                                    action [SetLocalVariable("dialogue_text_color_draft", _color), Function(pick_color_preset, "dialogue_text_color", _color)]
                                    tooltip _label

            textbutton _("Hover Color"):
                action SetLocalVariable("color_picker_open", None if color_picker_open == "hover" else "hover")
                style "postit_dropdown_toggle_button"
                text_size 26

            if color_picker_open == "hover":
                frame:
                    padding (10, 8, 10, 8)
                    background Transform(Frame("gui/frame_outline.png", gui.frame_borders, tile=gui.frame_tile), matrixcolor=ColorizeMatrix("#ffffff", getattr(persistent, "inline_hover_text_color", "#336600")))
                    vbox:
                        spacing 8
                        hbox:
                            spacing 10
                            frame:
                                background Solid("#ffffff18")
                                padding (8, 4)
                                xsize 170
                                yminimum 40
                                input:
                                    id "inline_hover_text_color_input"
                                    color getattr(persistent, "inline_hover_text_color", "#336600")
                                    value LocalVariableInputValue("inline_hover_text_color_draft")
                                    length 7
                                    allow "#0123456789abcdefABCDEF"
                                    xfill True
                                    yalign 0.5
                                    style "input"
                            textbutton _("Apply"):
                                action Function(request_inline_hover_text_color_apply, inline_hover_text_color_draft)
                                text_size 24
                            textbutton _("Default"):
                                action [SetLocalVariable("inline_hover_text_color_draft", "#336600"), Function(sync_color_input, "inline_hover_text_color_input", "#336600"), Function(request_inline_hover_text_color_apply, "#336600")]
                                text_size 24

                        hbox:
                            spacing 8
                            for _label, _color in INLINE_HOVER_COLOR_PRESETS:
                                button:
                                    xsize 34
                                    ysize 24
                                    padding (0, 0)
                                    background Solid(_color)
                                    hover_background Solid(_color)
                                    focus_mask None
                                    action [SetLocalVariable("inline_hover_text_color_draft", _color), Function(pick_color_preset, "inline_hover_text_color", _color)]
                                    tooltip _label


screen notebook_text_appearance_extra_postit(xpos, ypos):
    default talking_mode_open = False

    fixed:
        xalign 0.5
        yalign 0.5
        xoffset xpos
        yoffset ypos
        xsize 260
        ysize 260

        add Transform("gui/post it 1.png", crop=menu_notebook_postit_crop, zoom=menu_notebook_zoom, xalign=0.5, yalign=0.5, matrixcolor=ColorizeMatrix("#000000", "#F4E7A3"))

        vbox:
            style_prefix "postit"
            xalign 0.5
            ypos menu_notebook_postit_content_y
            xsize 220
            spacing 3

            text _("Extra"):
                xalign 0.5
                size 30
                style "postit_title_text"

            textbutton _("High Contrast Text"):
                action Preference("high contrast text", "toggle")
                style "postit_radio_button"
                text_size 24
                xalign 0.5

            textbutton ("[get_talking_animation_mode_label()]  {font=DejaVuSans.ttf}[u'▲' if talking_mode_open else u'▼']{/font}"):
                action ToggleLocalVariable("talking_mode_open")
                style "postit_dropdown_toggle_button"
                text_size 26

            if talking_mode_open:
                frame:
                    padding (8, 6, 8, 6)
                    vbox:
                        style_prefix "postit_radio"
                        textbutton _("Count + Text Speed"):
                            action [SetField(persistent, "talking_animation_mode", TALKING_MODE_ADAPTIVE), SetLocalVariable("talking_mode_open", False)]
                            text_size 24
                        textbutton _("Fixed Interval"):
                            action [SetField(persistent, "talking_animation_mode", TALKING_MODE_FIXED), SetLocalVariable("talking_mode_open", False)]
                            text_size 24
                        textbutton _("Count + Fixed Speed"):
                            action [SetField(persistent, "talking_animation_mode", TALKING_MODE_MIXED), SetLocalVariable("talking_mode_open", False)]
                            text_size 24


screen notebook_text_appearance_page(back_action=None):
    fixed:
        xalign 0.5
        yalign 0.5
        xsize 1060
        ysize 620

        use notebook_text_appearance_fonts_postit(menu_notebook_settings_page_col_left_x, menu_notebook_postit_row_top_y)
        use notebook_text_appearance_colors_postit(menu_notebook_settings_page_col_mid_x, menu_notebook_postit_row_top_y)
        use notebook_text_appearance_extra_postit(menu_notebook_settings_page_col_right_x, menu_notebook_postit_row_top_y)

        if back_action is not None:
            textbutton _("Back to Settings"):
                action back_action
                style "postit_button"
                xalign 0.5
                yalign 1.0
                yoffset -20


screen notebook_profiles_page():
    fixed:
        at notebook_page_flip_right
        xalign 0.48
        yalign 0.56
        xsize 760
        ysize 620

        vbox:
            style_prefix "postit"
            xalign 0.5
            spacing 10

            text _("Profiles") size 52 xalign 0.5
            text _("Copied: Profile [profiles_copy_source]") size 24 xalign 0.5

            hbox:
                xalign 0.5
                spacing 12

                for first_slot in (1, 4):
                    if first_slot == 1 or persistent.extra_profiles_unlocked:
                        vbox:
                            spacing 8

                            for slot in range(first_slot, first_slot + 3):
                                if slot <= profile_available_slot_count():
                                    use notebook_profile_card(slot, profiles_copy_source)

        textbutton _("Back"):
            action Function(notebook_turn_to, [SetVariable("menu_notebook_game_page", "main"), Function(notebook_remember_page)], reverse=True)
            style "postit_button"
            xalign 0.5
            yalign 1.0


screen notebook_profile_card(slot, copy_source):
    $ _used = profile_slot_is_used(slot)
    $ _source_used = profile_slot_can_copy(copy_source)
    $ _deaths = int(profile_slot_state_value(slot, "lildeaths", 0) or 0)
    $ _retries = int(profile_slot_state_value(slot, "retry_counter", 0) or 0)
    $ _ptime = format_playtime_hms(profile_slot_playtime_seconds(slot, include_live=True))

    frame:
        xsize 350
        ysize 142
        padding (8, 5)

        vbox:
            spacing 2
            text _("Profile [slot] - [profile_slot_label(slot)]") size 24 bold True xalign 0.5 text_align 0.5
            if _deaths >= PROFILE_DEATH_COUNTER_THRESHOLD:
                text _("Deaths: [_deaths]") size 17 xalign 0.5 text_align 0.5
            if _deaths > 0:
                text _("Loops: [_retries]") size 17 xalign 0.5 text_align 0.5
            text _("Playtime: [_ptime]") size 17 xalign 0.5 text_align 0.5

            hbox:
                xalign 0.5
                spacing 2

                textbutton _("Copy") action SetVariable("profiles_copy_source", slot) text_size 18 padding (2, 0)
                if copy_source != slot:
                    if _used:
                        textbutton _("Paste") action Show("profile_copy_overwrite_confirm", source_slot=copy_source, target_slot=slot) sensitive _source_used text_size 18 padding (2, 0)
                    else:
                        textbutton _("Paste") action [Function(profile_copy_slot_ui, copy_source, slot), Function(renpy.restart_interaction)] sensitive _source_used text_size 18 padding (2, 0)
                textbutton _("Delete") action Show("profile_delete_confirm", slot=slot) text_size 18 padding (2, 0)







screen profiles():

    tag menu
    default copy_source = int(getattr(persistent, "active_profile_slot", 1))

    use game_menu(_("Profiles"), scroll="viewport"):

        vbox:
            spacing 22
            #TODO: Rewrite this text, also probably not show the amount of loops and deaths to the player as to not really spoil as much.
            text _("Manage profile slots. Delete clears a slot. Copy duplicates one slot into another.")
            text _("Copy Source: Profile [copy_source]")

            hbox:
                spacing 20
                for first_slot in (1, 4):
                    if first_slot == 1 or persistent.extra_profiles_unlocked:
                        vbox:
                            spacing 10
                            for slot in range(first_slot, first_slot + 3):
                                if slot <= profile_available_slot_count():
                                    $ _used = profile_slot_is_used(slot)
                                    $ _deaths = int(profile_slot_state_value(slot, "lildeaths", 0) or 0)
                                    $ _retries = int(profile_slot_state_value(slot, "retry_counter", 0) or 0)
                                    $ _ptime = format_playtime_hms(profile_slot_playtime_seconds(slot, include_live=True))
                                    $ _source_used = profile_slot_is_used(copy_source)
                                    $ _bullet_num = min(7, max(0, _deaths))
                                    $ _bullet_img = "gui/bullet_loop.png" if _bullet_num == 0 else "gui/bullet_loop%s.png" % _bullet_num

                                    frame:
                                        xsize 460

                                        vbox:
                                            spacing 4

                                            hbox:
                                                spacing 12
                                                yalign 0.5

                                                add Transform(
                                                    _bullet_img,
                                                    zoom=0.11,
                                                    matrixcolor=ColorizeMatrix("#000000", "#ffffff")
                                                ):
                                                    yalign 0.5

                                                text _("Profile [slot] - [profile_slot_label(slot)]"):
                                                    yalign 0.5

                                            if _deaths >= PROFILE_DEATH_COUNTER_THRESHOLD:
                                                text _("Deaths: [_deaths]")
                                            if _deaths > 0:
                                                text _("Loops: [_retries]")
                                            text _("Playtime: [_ptime]")

                                            hbox:
                                                spacing 8

                                                textbutton _("Use As Copy Source") action SetScreenVariable("copy_source", slot)

                                                if copy_source != slot:
                                                    if _used:
                                                        textbutton _("Copy Here (Overwrite)") action Show("profile_copy_overwrite_confirm", source_slot=copy_source, target_slot=slot) sensitive _source_used
                                                    else:
                                                        textbutton _("Copy Here") action [Function(profile_copy_slot, copy_source, slot, False, True), Function(renpy.restart_interaction)] sensitive _source_used

                                                textbutton _("Delete Slot") action Show("profile_delete_confirm", slot=slot)

            text _("Tip: Overwrite only appears when the target profile is already used.")
            
## About screen ################################################################
##
## This screen gives credit and copyright information about the game and Ren'Py.
##
## There's nothing special about this screen, and hence it also serves as an
## example of how to make a custom screen.
screen about():
    tag menu

    ## This use statement includes the game_menu screen inside this one. The
    ## vbox child is then included inside the viewport inside the game_menu
    ## screen.
    use game_menu(_("About"), scroll="viewport"):

        style_prefix "about"

        vbox:

            label "[config.name!t]"
            if format_version() != config.name:
                text "[format_version()]\n"
            else:
                text "\n"

            ## gui.about is usually set in options.rpy.
            if gui.about:
                if persistent.lildeaths == 0:
                    $ persistent.fakeAbout_knowledge = True
                    text "[gui.about!t]\n"
                else:
                    $ persistent.trueAbout_knowledge = True
                    if persistent.fakeAbout_knowledge == True:
                        $ gui.about = _p("""
                        As you've already noticed I may have lied a little...

                        This is not really the game I said it would be.

                        It's more about choice, or the lack thereof.

                        No matter how much we try to branch off to different choices in games like this, they always tend to come together towards the same few endings with maybe a variation or two in it.

                        The game is also about something else but I don't want to spoil that for you, you'll need to learn it yourself.

                        To conclude this info I'd like to thank Chris Cornell/Paper Dino for making *Save the Date*, a work that heavily touched me and inspired this game (or these games — I went through a few iterations of this project before I ended up with this one.)

                        Thank you for reading this and for playing my game, I hope you are enjoying it.

                        - Red Semele
                        """)
                    else:
                        $ gui.about = _p("""
                        This is a game about choice, or the lack thereof, and how the players deal with that.

                        No matter how much we try to branch off to different choices in games like this, they always tend to come together towards the same few endings with maybe a variation or two in it.

                        The game is also about something else but I don't want to spoil that for you, you'll need to learn it yourself.

                        To conclude this info I'd like to thank Chris Cornell/Paper Dino for making *Save the Date*, a work that heavily touched me and inspired this game (or these games — I went through a few iterations of this project before I ended up with this one.)

                        Thank you for reading this and for playing my game, I hope you are enjoying it.

                        - Red Semele
                        """)
                    text "[gui.about!t]\n"

            text _("Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]")


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size gui.label_text_size


## Load and Save screens #######################################################
##
## These screens are responsible for letting the player save the game and load
## it again. Since they share nearly everything in common, both are implemented
## in terms of a third screen, file_slots.
##
## https://www.renpy.org/doc/html/screen_special.html#save https://
## www.renpy.org/doc/html/screen_special.html#load

screen save():

    tag menu

    use file_slots("save", _("Save"))


screen load():

    tag menu

    use file_slots("load", _("Load"))


screen file_slots(mode, title):

    $ _active_profile = int(getattr(persistent, "active_profile_slot", 1))

    use game_menu(title):

        on "show" action FilePage(profile_page_name(1))

        fixed:

            text "Profile [_active_profile]":
                style "page_label_text"
                xalign 0.5

            ## The grid of file slots.
            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.5

                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1

                    button:
                        action ([Function(profile_prepare_save), FileSave(slot)] if mode == "save" else FileLoad(slot))

                        has vbox

                        add FileScreenshot(slot) xalign 0.5

                        text FileTime(slot, format=_("{#file_time}%A, %B %d %Y, %H:%M"), empty=_("empty slot")):
                            style "slot_time_text"

                        text FileSaveName(slot):
                            style "slot_name_text"

                        key "save_delete" action FileDelete(slot)

            ## Buttons to access other pages.
            vbox:
                style_prefix "page"

                xalign 0.5
                yalign 1.0

                hbox:
                    xalign 0.5

                    spacing gui.page_spacing

                    textbutton _("<") action FilePagePrevious()

                    if config.has_autosave:
                        textbutton _("{#auto_page}A") action FilePage(profile_page_name("auto"))

                    if config.has_quicksave:
                        textbutton _("{#quick_page}Q") action FilePage(profile_page_name("quick"))

                    ## range(1, 10) gives the numbers from 1 to 9.
                    for page in range(1, 10):
                        textbutton "[page]" action FilePage(profile_page_name(page))

                    textbutton _(">") action FilePageNext()

                hbox:
                    xalign 0.5
                    spacing gui.page_spacing

                    textbutton _("Profile 1") action [Function(profile_switch, 1), FilePage(profile_page_name(1)), Function(renpy.restart_interaction)]
                    textbutton _("Profile 2") action [Function(profile_switch, 2), FilePage(profile_page_name(1)), Function(renpy.restart_interaction)]
                    textbutton _("Profile 3") action [Function(profile_switch, 3), FilePage(profile_page_name(1)), Function(renpy.restart_interaction)]
                    if persistent.extra_profiles_unlocked:
                        textbutton _("Profile 4") action [Function(profile_switch, 4), FilePage(profile_page_name(1)), Function(renpy.restart_interaction)]
                        textbutton _("Profile 5") action [Function(profile_switch, 5), FilePage(profile_page_name(1)), Function(renpy.restart_interaction)]
                        textbutton _("Profile 6") action [Function(profile_switch, 6), FilePage(profile_page_name(1)), Function(renpy.restart_interaction)]

                if config.has_sync:
                    if CurrentScreenName() == "save":
                        textbutton _("Upload Sync"):
                            action UploadSync()
                            xalign 0.5
                    else:
                        textbutton _("Download Sync"):
                            action DownloadSync()
                            xalign 0.5


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 75
    ypadding 5

style page_label_text:
    textalign 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_button:
    properties gui.button_properties("page_button")

style page_button_text:
    properties gui.button_text_properties("page_button")

style slot_button:
    properties gui.button_properties("slot_button")

style slot_button_text:
    properties gui.button_text_properties("slot_button")


## Preferences screen ##########################################################
##
## The preferences screen allows the player to configure the game to better suit
## themselves.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences

screen preferences():

    tag menu
    ## Apply the saved text size once when leaving preferences so gui.rebuild()
    ## only fires once, keeping the slider drag smooth while open.
    on "hide" action Function(apply_text_size_current)
    on "replaced" action Function(apply_text_size_current)
    use game_menu(_("Preferences"), scroll="viewport"):

        vbox:

            hbox:
                box_wrap True

                if renpy.variant("pc") or renpy.variant("web"):

                    vbox:
                        style_prefix "radio"
                        label _("Display")
                        textbutton _("Window") action Preference("display", "window")
                        textbutton _("Fullscreen") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    label _("Skip")
                    textbutton _("Unseen Text") action Preference("skip", "toggle")
                    textbutton _("After Choices") action Preference("after choices", "toggle")
                    textbutton _("Transitions") action InvertSelected(Preference("transitions", "toggle"))

                vbox:
                    style_prefix "check"
                    label _("Choices")
                    textbutton _("Grow Inline Textbox") action ToggleField(persistent, "inline_choice_grow")
                    textbutton _("Number Keys") action ToggleField(persistent, "number_keys")
                    textbutton _("Auto Pick Underlined") action ToggleField(persistent, "auto_pick_underlined_choice")

                ## Additional vboxes of type "radio_pref" or "check_pref" can be
                ## added here, to add additional creator-defined preferences.

            null height (4 * gui.pref_spacing)

            hbox:
                style_prefix "slider"
                box_wrap True

                vbox:

                    label _("Text Speed")

                    bar value Preference("text speed")

                    ## Show the exact characters-per-second rate next to the bar.
                    if preferences.text_cps == 0:
                        text _("Instant") size (gui.label_text_size - 8) color gui.idle_color
                    else:
                        text "[int(preferences.text_cps)] chars/sec" size (gui.label_text_size - 8) color gui.idle_color

                    label _("Auto-Forward Time")

                    bar value Preference("auto-forward time")

                vbox:

                    if config.has_music:
                        label _("Music Volume")

                        hbox:
                            bar value Preference("music volume")

                    if config.has_sound:

                        label _("Sound Volume")

                        hbox:
                            bar value Preference("sound volume")

                            if config.sample_sound:
                                textbutton _("Test") action Play("sound", config.sample_sound)


                    if config.has_voice:
                        label _("Voice Volume")

                        hbox:
                            bar value Preference("voice volume")

                            if config.sample_voice:
                                textbutton _("Test") action Play("voice", config.sample_voice)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing

                        textbutton _("Mute All"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"

            ## Add the new button here
            null height gui.pref_spacing
            textbutton _("Text Appearance...") action ShowMenu("text_settings")
            textbutton _("Alter characters") action Show("change_names_menu")
            textbutton _("Alter own info") action [SetVariable("from_menu", True), Start("nameSelect")]
            


style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 3

style pref_label_text:
    yalign 1.0

style pref_vbox:
    xsize 338

style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    properties gui.button_properties("radio_button")
    foreground Null()
    selected_foreground Transform(Solid(gui.hover_color), xsize=10, ysize=42, xalign=0.0, yalign=0.5)
    selected_hover_foreground Transform(Solid(gui.hover_color), xsize=10, ysize=42, xalign=0.0, yalign=0.5)

style radio_button_text:
    properties gui.button_text_properties("radio_button")

style check_vbox:
    spacing gui.pref_button_spacing

style check_button:
    properties gui.button_properties("check_button")
    foreground Null()
    selected_foreground Transform(Solid(gui.hover_color), xsize=10, ysize=42, xalign=0.0, yalign=0.5)
    selected_hover_foreground Transform(Solid(gui.hover_color), xsize=10, ysize=42, xalign=0.0, yalign=0.5)

style check_button_text:
    properties gui.button_text_properties("check_button")

style slider_slider:
    xsize 160
    xalign 1.0
    ysize 14
    left_bar Frame(Transform("gui/horizontal bar filling.png", crop=(578, 201, 78, 14), matrixcolor=ColorizeMatrix("#000000", gui.hover_color)), 7, 0, 7, 0, tile=False)
    right_bar Frame(Transform("gui/horizontal bar empty.png", crop=(575, 177, 83, 14), matrixcolor=ColorizeMatrix("#000000", "#111111")), 7, 0, 7, 0, tile=False)
    thumb Transform(Solid(Color(gui.hover_color).shade(0.7)), xsize=12, ysize=12)

style notebook_pref_slider_core is slider_slider:
    xsize 160
    xalign 1.0
    ysize 14
    left_bar Frame(Transform("gui/horizontal bar filling.png", crop=(578, 201, 78, 14), matrixcolor=ColorizeMatrix("#000000", gui.hover_color)), 7, 0, 7, 0, tile=False)
    right_bar Solid("#0000")
    thumb Transform(Solid(Color(gui.hover_color).shade(0.7)), xsize=12, ysize=12)

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 15

style slider_button_text:
    properties gui.button_text_properties("slider_button")

style slider_vbox:
    xsize 675

style postit_text is gui_text
style postit_button is button
style postit_button_text is button_text
style postit_dropdown_toggle_button is postit_button
style postit_dropdown_toggle_button_text is postit_button_text
style postit_dropdown_button is postit_button
style postit_dropdown_button_text is postit_button_text
style postit_mute_all_button_text is mute_all_button_text
style postit_skip_button_text is postit_button_text

style postit_text:
    font menu_notebook_postit_font
    size menu_notebook_postit_body_text_size
    color "#2d2d2d"

style postit_button_text:
    font menu_notebook_postit_font
    size menu_notebook_postit_body_text_size

style postit_title_text:
    font menu_notebook_postit_font
    size menu_notebook_postit_title_text_size
    bold True
    color "#2d2d2d"

style postit_dropdown_button:
    background None
    left_padding 0
    right_padding 0
    top_padding 0
    bottom_padding 0
    top_margin 0
    bottom_margin 0
    yminimum 0

style postit_dropdown_toggle_button:
    background None
    left_padding 0
    right_padding 0
    top_padding 0
    bottom_padding 0
    top_margin 0
    bottom_margin 0
    yminimum 0

style postit_dropdown_button_text:
    font menu_notebook_postit_font
    size menu_notebook_postit_dropdown_option_size
    layout "nobreak"
    idle_color "#2d2d2d"
    hover_color gui.hover_color
    selected_idle_color gui.hover_color
    selected_hover_color gui.hover_color


style postit_dropdown_toggle_button_text:
    font menu_notebook_postit_font
    size menu_notebook_postit_dropdown_main_size
    layout "nobreak"

style postit_mute_all_button_text:
    font menu_notebook_postit_font
    size menu_notebook_postit_body_text_size
    selected_idle_color gui.hover_color
    selected_hover_color gui.hover_color

style postit_mute_all_button is mute_all_button:
    foreground Null()
    selected_foreground Null()
    selected_hover_foreground Null()

style postit_radio_button is radio_button:
    foreground Null()
    selected_foreground Null()
    selected_hover_foreground Null()

style postit_radio_button_text is radio_button_text:
    selected_idle_color gui.hover_color
    selected_hover_color gui.hover_color

style postit_skip_button_text:
    font menu_notebook_postit_font
    size 22
    idle_color "#2d2d2d"
    selected_idle_color gui.hover_color
    selected_hover_color gui.hover_color


## Text Appearance screen ######################################################
##
## A dedicated sub-menu for all text customisation: font, outline, text size,
## letter spacing, textbox opacity, and a live preview.

screen text_settings():

    tag menu

    ## Screen-local state for which dropdown is open.
    default font_open        = False
    default outline_open     = False
    default customfont_open  = False
    default talking_mode_open = False
    default color_picker_open = None
    default dialogue_text_color_draft = getattr(persistent, "dialogue_text_color", "#404040")
    default inline_hover_text_color_draft = getattr(persistent, "inline_hover_text_color", "#336600")

    ## Rebuild styles once when the player navigates away so gui.rebuild()
    ## never fires mid-drag (which would kill the drag gesture).
    on "hide"     action Function(apply_text_size_current)
    on "replaced" action Function(apply_text_size_current)

    use game_menu(_("Text Appearance"), scroll="viewport"):

        vbox:
            xfill True

            ## -- Dropdowns row ------------------------------------------------
            vbox:
                spacing 28

                hbox:
                    box_wrap True
                    xfill True
                    xmaximum 1140
                    spacing 40

                    ## Font dropdown
                    vbox:
                        spacing 4

                        label _("Font"):
                            style "pref_label"

                        textbutton ("[current_font().replace('-Regular','').replace('-',' ').replace('.ttf','').replace('.otf','')]  [u'▲' if font_open else u'▼']"):
                            action ToggleLocalVariable("font_open")
                            style "pref_label_text"
                            ypadding 6
                            xsize 338
                            text_xalign 0.0

                        if font_open:
                            frame:
                                padding (8, 6, 8, 6)
                                vbox:
                                    style_prefix "radio"
                                    textbutton _("Default (DejaVu)"):
                                        action [SetFont("DejaVuSans.ttf"), SetLocalVariable("font_open", False)]
                                        text_font "DejaVuSans.ttf"
                                    textbutton _("Pacifico"):
                                        action [SetFont("defaultFonts/Pacifico-Regular.ttf"), SetLocalVariable("font_open", False)]
                                        text_font "defaultFonts/Pacifico-Regular.ttf"
                                    textbutton _("Indie Flower"):
                                        action [SetFont("defaultFonts/IndieFlower-Regular.ttf"), SetLocalVariable("font_open", False)]
                                        text_font "defaultFonts/IndieFlower-Regular.ttf"
                                    textbutton _("Shadows Into Light"):
                                        action [SetFont("defaultFonts/ShadowsIntoLight-Regular.ttf"), SetLocalVariable("font_open", False)]
                                        text_font "defaultFonts/ShadowsIntoLight-Regular.ttf"

                    if CUSTOM_FONTS:
                        vbox:
                            spacing 4

                            label _("Custom Font"):
                                style "pref_label"

                            textbutton ("[current_font().replace('-Regular','').replace('-',' ').replace('.ttf','').replace('.otf','').split('/')[-1] if current_font().startswith('custom_fonts/') else 'None selected']  [u'▲' if customfont_open else u'▼']"):
                                action ToggleLocalVariable("customfont_open")
                                style "pref_label_text"
                                ypadding 6
                                xsize 338
                                text_xalign 0.0

                            if customfont_open:
                                frame:
                                    padding (8, 6, 8, 6)
                                    vbox:
                                        style_prefix "radio"
                                        for _cname, _cfile in CUSTOM_FONTS:
                                            textbutton _(_cname):
                                                action [SetFont(_cfile), SetLocalVariable("customfont_open", False)]
                                                text_font _cfile

                hbox:
                    box_wrap True
                    xfill True
                    xmaximum 1140
                    spacing 40

                    ## Text Outline dropdown
                    vbox:
                        spacing 4

                        label _("Text Outline"):
                            style "pref_label"

                        textbutton ("[persistent.text_outline.capitalize()]  [u'▲' if outline_open else u'▼']"):
                            action ToggleLocalVariable("outline_open")
                            style "pref_label_text"
                            ypadding 6
                            xsize 338
                            text_xalign 0.0

                        if outline_open:
                            frame:
                                padding (8, 6, 8, 6)
                                vbox:
                                    style_prefix "radio"
                                    textbutton _("None"):
                                        action [SetTextOutline("none"), SetLocalVariable("outline_open", False)]
                                    textbutton _("Outline"):
                                        action [SetTextOutline("outline"), SetLocalVariable("outline_open", False)]
                                    textbutton _("Shadow"):
                                        action [SetTextOutline("shadow"), SetLocalVariable("outline_open", False)]

                    ## Talking Animation dropdown
                    vbox:
                        spacing 4

                        label _("Talking Animation"):
                            style "pref_label"

                        textbutton ("[get_talking_animation_mode_label()]  [u'▲' if talking_mode_open else u'▼']"):
                            action ToggleLocalVariable("talking_mode_open")
                            style "pref_label_text"
                            ypadding 6
                            xsize 338
                            text_xalign 0.0

                        if talking_mode_open:
                            frame:
                                padding (8, 6, 8, 6)
                                vbox:
                                    style_prefix "radio"
                                    textbutton _("Count + Text Speed"):
                                        action [SetField(persistent, "talking_animation_mode", TALKING_MODE_ADAPTIVE), SetLocalVariable("talking_mode_open", False)]
                                    textbutton _("Fixed Interval"):
                                        action [SetField(persistent, "talking_animation_mode", TALKING_MODE_FIXED), SetLocalVariable("talking_mode_open", False)]
                                    textbutton _("Count + Fixed Speed"):
                                        action [SetField(persistent, "talking_animation_mode", TALKING_MODE_MIXED), SetLocalVariable("talking_mode_open", False)]

                    ## Dialogue Text Color custom hex
                    vbox:
                        spacing 4

                hbox:
                    box_wrap True
                    xfill True
                    xmaximum 1140
                    spacing 40

                    ## Dialogue Text Color custom hex
                    vbox:
                        spacing 4

                        textbutton _("Dialogue Text Color  [u'▲' if dialogue_text_color_open else u'▼']"):
                            action ToggleLocalVariable("dialogue_text_color_open")
                            style "pref_label_text"
                            ypadding 6
                            xsize 338
                            text_xalign 0.0

                        if dialogue_text_color_open:
                            frame:
                                padding (10, 8, 10, 8)
                                background Transform(Frame("gui/frame_outline.png", gui.frame_borders, tile=gui.frame_tile), matrixcolor=ColorizeMatrix("#ffffff", gui.hover_color))
                                vbox:
                                    spacing 8
                                    hbox:
                                        spacing 10
                                        frame:
                                            background Solid("#ffffff18")
                                            padding (8, 4)
                                            xsize 170
                                            yminimum 40
                                            input:
                                                value LocalVariableInputValue("dialogue_text_color_draft")
                                                length 7
                                                allow "#0123456789abcdefABCDEF"
                                                xfill True
                                                yalign 0.5
                                                style "input"
                                        textbutton _("Apply"):
                                            action Function(request_dialogue_text_color_apply, dialogue_text_color_draft)
                                        textbutton _("Default"):
                                            action [SetScreenVariable("dialogue_text_color_draft", "#404040"), Function(request_dialogue_text_color_apply, "#404040")]

                                    hbox:
                                        spacing 8
                                        for _label, _color in DIALOGUE_COLOR_PRESETS:
                                            button:
                                                xsize 34
                                                ysize 24
                                                background Solid(_color)
                                                action [SetScreenVariable("dialogue_text_color_draft", _color), Function(request_dialogue_text_color_apply, _color)]
                                                tooltip _label

                    ## Global Hover Color custom hex
                    vbox:
                        spacing 4

                        textbutton _("Hover Color (Global)  [u'▲' if inline_hover_text_color_open else u'▼']"):
                            action ToggleLocalVariable("inline_hover_text_color_open")
                            style "pref_label_text"
                            ypadding 6
                            xsize 338
                            text_xalign 0.0

                        if inline_hover_text_color_open:
                            frame:
                                padding (10, 8, 10, 8)
                                background Transform(Frame("gui/frame_outline.png", gui.frame_borders, tile=gui.frame_tile), matrixcolor=ColorizeMatrix("#ffffff", gui.hover_color))
                                vbox:
                                    spacing 8
                                    hbox:
                                        spacing 10
                                        frame:
                                            background Solid("#ffffff18")
                                            padding (8, 4)
                                            xsize 170
                                            yminimum 40
                                            input:
                                                id "inline_hover_text_color_input"
                                                value LocalVariableInputValue("inline_hover_text_color_draft")
                                                length 7
                                                allow "#0123456789abcdefABCDEF"
                                                xfill True
                                                yalign 0.5
                                                style "input"
                                        textbutton _("Apply"):
                                            action Function(request_inline_hover_text_color_apply, inline_hover_text_color_draft)
                                        textbutton _("Default"):
                                            action [SetScreenVariable("inline_hover_text_color_draft", "#336600"), Function(request_inline_hover_text_color_apply, "#336600")]

                                    hbox:
                                        spacing 8
                                        for _label, _color in INLINE_HOVER_COLOR_PRESETS:
                                            button:
                                                xsize 34
                                                ysize 24
                                                background Solid(_color)
                                                action [SetScreenVariable("inline_hover_text_color_draft", _color), Function(request_inline_hover_text_color_apply, _color)]
                                                tooltip _label

                hbox:
                    box_wrap True
                    xfill True
                    xmaximum 1140
                    spacing 40

                    vbox:
                        style_prefix "check"
                        spacing 4

                        label _("Skip Behavior"):
                            style "pref_label"

                        textbutton _("Unseen Text") action Preference("skip", "toggle")
                        textbutton _("After Choices") action Preference("after choices", "toggle")
                        textbutton _("Transitions") action InvertSelected(Preference("transitions", "toggle"))

            null height (4 * gui.pref_spacing)

            ## -- Sliders + live preview side by side --------------------------
            hbox:
                style_prefix "slider"
                spacing 40

                vbox:

                    label _("Text Size")
                    bar value TextSizeValue()

                    label _("Letter Spacing")
                    bar value LetterSpacingValue()

                    label _("Textbox Opacity")
                    bar value TextboxOpacityValue()

                vbox:
                    label _("Preview")
                    frame:
                        xsize 580
                        xanchor 0.0
                        padding (20, 16, 20, 16)
                        background Transform(Frame("gui/frame_outline.png", gui.frame_borders, tile=gui.frame_tile), matrixcolor=ColorizeMatrix("#ffffff", gui.hover_color))
                        text _("The quick brown fox jumps over the lazy dog.\nPack my box with five dozen liquor jugs."):
                            font current_font()
                            size (33 + (persistent.text_size_offset if persistent.text_size_offset else 0))
                            kerning (persistent.letter_spacing if persistent.letter_spacing else 0)
                            outlines ([(2, "#000000c0", 0, 0)] if persistent.text_outline == "outline" else ([(2, "#00000080", 2, 2)] if persistent.text_outline == "shadow" else []))
                            color gui.text_color
                            line_spacing 6


## History screen ##############################################################
##
## This is a screen that displays the dialogue history to the player. While
## there isn't anything special about this screen, it does have to access the
## dialogue history stored in _history_list.
##
## https://www.renpy.org/doc/html/history.html

screen history():

    tag menu

    ## Avoid predicting this screen, as it can be very large.
    predict False

    use game_menu(_("History"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0):

        style_prefix "history"

        

        for h in _history_list:

            window:

                has fixed:
                    yfit True

                    text notebook_history_line(h):
                        substitute False
                        xalign 0.0  # left-align
                        yalign 0.0

        if not _history_list:
            label _("The dialogue history is empty.")







## This determines what tags are allowed to be displayed on the history screen.

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_name is text:
    xalign 0.0
    textalign 0.0

style history_text is text:
    xalign 0.0
    textalign 0.0


style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    textalign gui.history_name_xalign

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

style history_label:
    xfill True

style history_label_text:
    xalign 0.5


## Help screen #################################################################
##
## A screen that gives information about key and mouse bindings. It uses other
## screens (keyboard_help, mouse_help, and gamepad_help) to display the actual
## help.

screen help():

    tag menu

    add InputDeviceWatcher()

    use game_menu(_("Help"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 23

            hbox:

                textbutton _("Keyboard") action SetVariable("last_input_device", "keyboard")
                textbutton _("Mouse") action SetVariable("last_input_device", "mouse")

                if GamepadExists():
                    textbutton _("Gamepad") action SetVariable("last_input_device", "gamepad")

            if last_input_device == "keyboard":
                use keyboard_help
            elif last_input_device == "mouse":
                use mouse_help
            elif last_input_device == "gamepad":
                use gamepad_help


screen keyboard_help():

    hbox:
        label _("Enter")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Space")
        text _("Advances dialogue without selecting choices.")

    hbox:
        label _("Arrow Keys")
        text _("Navigate the interface.")

    hbox:
        label _("Escape")
        text _("Accesses the game menu.")

    hbox:
        label _("Ctrl")
        text _("Skips dialogue while held down.")

    hbox:
        label _("Tab")
        text _("Toggles dialogue skipping.")

    hbox:
        label _("Page Up")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Page Down")
        text _("Rolls forward to later dialogue.")

    hbox:
        label "H"
        text _("Hides the user interface.")

    hbox:
        label "S"
        text _("Takes a screenshot.")

    hbox:
        label "V"
        text _("Toggles assistive {a=https://www.renpy.org/l/voicing}self-voicing{/a}.")

    hbox:
        label "Shift+A"
        text _("Opens the accessibility menu.")


screen mouse_help():

    hbox:
        label _("Left Click")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Middle Click")
        text _("Hides the user interface.")

    hbox:
        label _("Right Click")
        text _("Accesses the game menu.")

    hbox:
        label _("Mouse Wheel Up\nClick Rollback Side")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Mouse Wheel Down")
        text _("Rolls forward to later dialogue.")


screen gamepad_help():

    hbox:
        label _("Right Trigger\nA/Bottom Button")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Left Trigger\nLeft Shoulder")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Right Shoulder")
        text _("Rolls forward to later dialogue.")


    hbox:
        label _("D-Pad, Sticks")
        text _("Navigate the interface.")

    hbox:
        label _("Start, Guide")
        text _("Accesses the game menu.")

    hbox:
        label _("Y/Top Button")
        text _("Hides the user interface.")

    textbutton _("Calibrate") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    xmargin 12

style help_button_text:
    properties gui.button_text_properties("help_button")

style help_label:
    xsize 375
    right_padding 30

style help_label_text:
    size gui.text_size
    xalign 1.0
    textalign 1.0



################################################################################
## Additional screens
################################################################################


## Confirm screen ##############################################################
##
## The confirm screen is called when Ren'Py wants to ask the player a yes or no
## question.
##
## https://www.renpy.org/doc/html/screen_special.html#confirm

## Start Over confirmation — right-click and escape are intentionally disabled
## so the player cannot accidentally back out of a destructive action.
screen start_over_confirm():

    modal True
    zorder 200
    style_prefix "confirm"

    add "#000000"
    add "gui/overlay/confirm.png"

    frame:
        vbox:
            xalign .5
            yalign .5
            spacing 45

            label _("This will erase all progress and restart the game. Continue?"):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 150

                textbutton _("Yes") action [
                    Hide("start_over_confirm"),
                    Function(start_over_reset),
                    Function(renpy.full_restart)
                ]

                textbutton _("No") action Hide("start_over_confirm")

    ## No key binding here — right-click and escape cannot dismiss this screen.


screen profile_delete_confirm(slot):

    modal True
    zorder 205
    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:
        vbox:
            xalign .5
            yalign .5
            spacing 28

            label _("Delete Profile [slot]? This clears that profile's progress and removes its save slots."):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 60

                textbutton _("Delete") action [Function(profile_delete_slot_ui, slot), Hide("profile_delete_confirm"), Function(renpy.restart_interaction)]
                textbutton _("Cancel") action Hide("profile_delete_confirm")


screen profile_copy_overwrite_confirm(source_slot, target_slot):

    modal True
    zorder 206
    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:
        vbox:
            xalign .5
            yalign .5
            spacing 28

            label _("Profile [target_slot] is already used. Overwrite it with Profile [source_slot]?"):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 60

                textbutton _("Overwrite") action [Function(profile_copy_slot_ui, source_slot, target_slot, True), Hide("profile_copy_overwrite_confirm"), Function(renpy.restart_interaction)]
                textbutton _("Cancel") action Hide("profile_copy_overwrite_confirm")


screen preference_apply_scope_confirm(pref_key, pref_value):

    modal True
    zorder 205
    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:
        vbox:
            xalign .5
            yalign .5
            spacing 28

            label _("Apply this preference to all profiles or only this profile?"):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 60

                textbutton _("All Profiles") action Function(apply_preference_scope_choice, pref_key, pref_value, "all")
                textbutton _("Only This Profile") action Function(apply_preference_scope_choice, pref_key, pref_value, "profile")
                textbutton _("Cancel") action Hide("preference_apply_scope_confirm")


screen confirm(message, yes_action, no_action):

    ## Ensure other screens do not get input while this screen is displayed.
    modal True

    zorder 200

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:

        vbox:
            xalign .5
            yalign .5
            spacing 45

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 150

                textbutton _("Yes") action yes_action
                textbutton _("No") action no_action

    ## Right-click and escape answer "no".
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame([ "gui/confirm_frame.png", "gui/frame.png"], gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5

style confirm_prompt_text:
    textalign 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")

style confirm_button_text:
    properties gui.button_text_properties("confirm_button")


## Skip indicator screen #######################################################
##
## The skip_indicator screen is displayed to indicate that skipping is in
## progress.
##
## https://www.renpy.org/doc/html/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 9

            text _("Skipping")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


## This transform is used to blink the arrows one after another.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    background Frame("gui/skip.png", gui.skip_frame_borders, tile=gui.frame_tile)
    padding gui.skip_frame_borders.padding

style skip_text:
    size gui.notify_text_size

style skip_triangle:
    ## We have to use a font that has the BLACK RIGHT-POINTING SMALL TRIANGLE
    ## glyph in it.
    font "DejaVuSans.ttf"


## Notify screen ###############################################################
##
## The notify screen is used to show the player a message. (For example, when
## the game is quicksaved or a screenshot has been taken.)
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos

    background Frame("gui/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding gui.notify_frame_borders.padding

style notify_text:
    properties gui.text_properties("notify")


## NVL screen ##################################################################
##
## This screen is used for NVL-mode dialogue and menus.
##
## https://www.renpy.org/doc/html/screen_special.html#nvl


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        ## Displays dialogue in either a vpgrid or the vbox.
        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        ## Displays the menu, if given. The menu may be displayed incorrectly if
        ## config.narrator_menu is set to True.
        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## This controls the maximum number of NVL-mode entries that can be displayed at
## once.
define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background "gui/nvl.png"
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.button_text_properties("nvl_button")


## Bubble screen ###############################################################
##
## The bubble screen is used to display dialogue to the player when using speech
## bubbles. The bubble screen takes the same parameters as the say screen, must
## create a displayable with the id of "what", and can create displayables with
## the "namebox", "who", and "window" ids.
##
## https://www.renpy.org/doc/html/bubble.html#bubble-screen

screen bubble(who, what):
    style_prefix "bubble"

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "bubble_namebox"

                text who:
                    id "who"

        text what:
            id "what"

style bubble_window is empty
style bubble_namebox is empty
style bubble_who is default
style bubble_what is default

style bubble_window:
    xpadding 30
    top_padding 5
    bottom_padding 5

style bubble_namebox:
    xalign 0.5

style bubble_who:
    xalign 0.5
    textalign 0.5
    color "#000"

style bubble_what:
    align (0.5, 0.5)
    text_align 0.0
    layout "subtitle"
    color "#000"

define bubble.frame = Frame("gui/bubble.png", 55, 55, 55, 95)
define bubble.thoughtframe = Frame("gui/thoughtbubble.png", 55, 55, 55, 55)

define bubble.properties = {
    "bottom_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "bottom_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "top_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "top_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "thought" : {
        "window_background" : bubble.thoughtframe,
    }
}

define bubble.expand_area = {
    "bottom_left" : (0, 0, 0, 22),
    "bottom_right" : (0, 0, 0, 22),
    "top_left" : (0, 22, 0, 0),
    "top_right" : (0, 22, 0, 0),
    "thought" : (0, 0, 0, 0),
}



################################################################################
## Mobile Variants
################################################################################

style pref_vbox:
    variant "medium"
    xsize 675

## Since a mouse may not be present, we replace the quick menu with a version
## that uses fewer and bigger buttons that are easier to touch.
screen quick_menu():
    variant "touch"

    zorder 100

    if quick_menu:

        hbox:
            style_prefix "quick"

            xalign 0.5
            yalign 1.0

            textbutton _("Back") action Rollback()
            textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Menu") action ShowMenu()


style window:
    variant "small"
    background "gui/phone/textbox.png"

style radio_button:
    variant "small"
    foreground Null()
    selected_foreground Transform(Solid(gui.hover_color), xsize=10, ysize=48, xalign=0.0, yalign=0.5)
    selected_hover_foreground Transform(Solid(gui.hover_color), xsize=10, ysize=48, xalign=0.0, yalign=0.5)

style check_button:
    variant "small"
    foreground Null()
    selected_foreground Transform(Solid(gui.hover_color), xsize=10, ysize=48, xalign=0.0, yalign=0.5)
    selected_hover_foreground Transform(Solid(gui.hover_color), xsize=10, ysize=48, xalign=0.0, yalign=0.5)

style nvl_window:
    variant "small"
    background "gui/phone/nvl.png"

style main_menu_frame:
    variant "small"
    background None

style game_menu_outer_frame:
    variant "small"
    background None

style game_menu_navigation_frame:
    variant "small"
    xsize 510

style game_menu_content_frame:
    variant "small"
    top_margin 0

style pref_vbox:
    variant "small"
    xsize 600

style bar:
    variant "small"
    ysize gui.bar_size
    left_bar Solid(gui.hover_color)
    right_bar Solid(gui.hover_muted_color)

style vbar:
    variant "small"
    xsize gui.bar_size
    top_bar Solid(gui.hover_color)
    bottom_bar Solid(gui.hover_muted_color)

style scrollbar:
    variant "small"
    ysize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    variant "small"
    xsize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    variant "small"
    ysize gui.slider_size
    base_bar Solid(gui.hover_muted_color)
    thumb Solid(gui.hover_color)

style slider_bar:
    variant "small"
    left_bar "gui/horizontal bar filling.png"
    right_bar "gui/horizontal bar empty.png"

style vslider:
    variant "small"
    xsize gui.slider_size
    base_bar Solid(gui.hover_muted_color)
    thumb Solid(gui.hover_color)

style slider_vbox:
    variant "small"
    xsize None

style slider_slider:
    variant "small"
    xsize 210
    xalign 1.0
    ysize 14
    left_bar Frame(Transform("gui/horizontal bar filling.png", crop=(578, 201, 78, 14), matrixcolor=ColorizeMatrix("#000000", gui.hover_color)), 7, 0, 7, 0, tile=False)
    right_bar Frame(Transform("gui/horizontal bar empty.png", crop=(575, 177, 83, 14), matrixcolor=ColorizeMatrix("#000000", "#111111")), 7, 0, 7, 0, tile=False)
    thumb Transform(Solid(Color(gui.hover_color).shade(0.7)), xsize=12, ysize=12)


init python:

    _PRONOUN_DEFAULTS = {
        "date":       {"sub": "she",  "obj": "her",  "pos": "her",   "ref": "herself",   "pred": "hers", "vs": "s"},
        "date_sis":   {"sub": "she",  "obj": "her",  "pos": "her",   "ref": "herself",   "pred": "hers", "vs": "s"},
        "date_dad":   {"sub": "he",   "obj": "him",  "pos": "his",   "ref": "himself",   "pred": "his",  "vs": "s"},
        "date_mom":   {"sub": "she",  "obj": "her",  "pos": "her",   "ref": "herself",   "pred": "hers", "vs": "s"},
        "date_ghost": {"sub": "he",   "obj": "him",  "pos": "his",   "ref": "himself",   "pred": "his",  "vs": "s"},
    }

    _NPC_DEFAULTS = [
        ("date",       "Lilith",  "Lilly"),
        ("date_sis",   "Abigail", "Abby"),
        ("date_dad",   "David",   "Dave"),
        ("date_mom",   "Lila",    "Mom"),
        ("date_ghost", "James",   "Jay"),
    ]

    def set_pronoun_form(npc_var, form_key, value):
        """Write a single pronoun form into the character's pronoun dict."""
        d = _get_pronoun_dict(npc_var)
        d[form_key] = value
        setattr(persistent, npc_var + "_pronouns", d)

    def _get_pronoun_dict(npc_var):
        """Safely retrieve the pronoun dict for a character, handling legacy string values.
        If the stored value is not a dict (None or old string from pre-dict saves),
        the default is written back to persistent so future swaps work correctly.
        If it is a dict but is missing keys (e.g. verb keys added in a later update),
        the missing keys are filled in from defaults so previews always show correctly."""
        stored = getattr(persistent, npc_var + "_pronouns", None)
        defaults = dict(_PRONOUN_DEFAULTS.get(npc_var, {}))
        if isinstance(stored, dict):
            # Merge: defaults first, then stored on top so custom values win.
            # Any keys that exist in defaults but not in stored (e.g. new verb keys)
            # are filled in automatically.
            merged = dict(defaults)
            merged.update(stored)
            return merged
        setattr(persistent, npc_var + "_pronouns", defaults)
        return defaults

    def reset_to_default_names():
        for npc_var, name_d, nick_d in _NPC_DEFAULTS:
            if not getattr(persistent, npc_var, "") or str(getattr(persistent, npc_var, "")).strip() == "":
                setattr(persistent, npc_var, name_d)
            if not getattr(persistent, npc_var + "_nickname", "") or str(getattr(persistent, npc_var + "_nickname", "")).strip() == "":
                setattr(persistent, npc_var + "_nickname", nick_d)
            setattr(persistent, npc_var + "_pronouns", dict(_PRONOUN_DEFAULTS[npc_var]))

    def conj(npc_prefix, singular, plural):
        """Return singular or plural verb form based on the character's grammatical number.
        Uses the stored 'vs' key: 's' = singular (she/he), '' = plural (they).
        Example: conj('date', 'tries', 'try')  →  'tries' or 'try'
        conj('date', 'is',    'are')  →  'is'    or 'are'"""
        vs = getattr(store, npc_prefix + "_vs", "s")
        return singular if vs == "s" else plural

    def updatePronouns():
        """Copy persistent pronoun dicts into shorthand store variables for use in dialogue."""
        # Ensure every pronoun dict is a valid dict before reading
        # (handles saves from before the pronoun system was added, and post-swap None values)
        for npc_var, defaults in _PRONOUN_DEFAULTS.items():
            stored = getattr(persistent, npc_var + "_pronouns", None)
            if not isinstance(stored, dict):
                setattr(persistent, npc_var + "_pronouns", dict(defaults))

        _prefix_map = [
            ("date",       "date"),
            ("date_sis",   "sis"),
            ("date_dad",   "dad"),
            ("date_mom",   "mom"),
            ("date_ghost", "ghost"),
        ]
        for npc_var, prefix in _prefix_map:
            defaults = _PRONOUN_DEFAULTS.get(npc_var, {})
            p = _get_pronoun_dict(npc_var)
            for form in ("sub", "obj", "pos", "ref", "pred", "is", "was", "has", "does", "vs"):
                setattr(store, prefix + "_" + form, p.get(form, defaults.get(form, "")))


screen show_pronoun_input_screen(npc_var, form_key, pronoun_label, pronoun_default):
    frame:
        style_prefix "menu"
        xalign 0.5
        yalign 0.5
        vbox:
            spacing 10
            text f"Enter {pronoun_label}:" size 28
            input:
                default _get_pronoun_dict(npc_var).get(form_key, pronoun_default)
                changed (lambda v, nv=npc_var, fk=form_key: set_pronoun_form(nv, fk, v))
            hbox:
                spacing 10
                textbutton "Save" action [Function(updatePronouns), Hide('show_pronoun_input_screen')]
                textbutton "Cancel" action Hide('show_pronoun_input_screen')

screen show_nickname_input_screen(nickname_var, nickname_default):
    frame:
        style_prefix "menu"
        xalign 0.5
        yalign 0.5

        vbox:
            spacing 10
            text "Enter the new nickname:" size 30

            # Input field for nickname
            input:
                default getattr(persistent, nickname_var, nickname_default)
                changed (lambda value, nickname_var=nickname_var: setattr(persistent, nickname_var, value))

            hbox:
                spacing 10
                textbutton "Save" action Hide('show_nickname_input_screen')
                textbutton "Cancel" action Hide('show_nickname_input_screen')

screen change_names_menu():

    tag menu

    frame:
        style_prefix "menu"
        xalign 0.5
        yalign 0.5
        xsize 1220
        ysize 780

        vbox:
            spacing 14
            xfill True

            text "Character Info" style "charinfo_title_text" xalign 0.5
            text "Temporary menu for now" style "charinfo_subtitle_text" xalign 0.5

            $ _role_labels = {
                'date': 'Date',
                'date_sis': 'Younger Sibling',
                'date_dad': 'Lost Parent',
                'date_mom': 'Parent',
                'date_ghost': 'Lost Sibling',
            }

            viewport:
                scrollbars "vertical"
                mousewheel True
                draggable True
                xsize 1180
                ysize 590

                vbox:
                    spacing 16
                    xsize 1140


                    for npc_var, npc_default, nickname_default in _NPC_DEFAULTS:
                        $ _p = _get_pronoun_dict(npc_var)
                        $ _f = _get_family_dict(npc_var)
                        $ _family_defs = _FAMILY_DEFAULTS.get(npc_var, {})
                        $ _current_name = getattr(persistent, npc_var, npc_default)
                        $ _current_nickname = getattr(persistent, npc_var + '_nickname', nickname_default)
                        $ _vs_label = "Singular (she/he)" if _p.get('vs', 's') == 's' else "Plural (they/them)"

                        frame:
                            style "charinfo_card_frame"
                            xfill True

                            vbox:
                                spacing 14

                                hbox:
                                    spacing 24
                                    xfill True
                                    yalign 0.5

                                    vbox:
                                        spacing 4
                                        xfill True
                                        text _role_labels.get(npc_var, npc_var) style "charinfo_role_text"
                                        text _current_name style "charinfo_name_text"
                                        text "Nickname: [_current_nickname]" style "charinfo_nickname_text"

                                    textbutton "Change Pronouns":
                                        style "charinfo_action_button"
                                        action Show("change_pronouns_screen", npc_var=npc_var, npc_label=npc_default)
                                        yalign 0.5

                                hbox:
                                    box_wrap True
                                    spacing 14

                                    frame:
                                        style "charinfo_section_frame"
                                        xsize 520

                                        vbox:
                                            spacing 10
                                            text "Identity" style "charinfo_section_title_text"

                                            hbox:
                                                spacing 12
                                                yalign 0.5
                                                xalign 0.0
                                                text "Name" style "charinfo_label_text"
                                                text "[_current_name]" style "charinfo_value_text"
                                                textbutton "Edit":
                                                    style "charinfo_action_button"
                                                    action Show("show_name_input_screen", npc_var=npc_var, npc_default=npc_default)

                                            hbox:
                                                spacing 12
                                                yalign 0.5
                                                xalign 0.0
                                                text "Nickname" style "charinfo_label_text"
                                                text "[_current_nickname]" style "charinfo_value_text"
                                                textbutton "Edit":
                                                    style "charinfo_action_button"
                                                    action Show("show_nickname_input_screen", nickname_var=npc_var + "_nickname", nickname_default=nickname_default)

                                    frame:
                                        style "charinfo_section_frame"
                                        xsize 590

                                        vbox:
                                            spacing 10
                                            text "Grammar" style "charinfo_section_title_text"

                                            hbox:
                                                spacing 12
                                                yalign 0.5
                                                xalign 0.0
                                                text "Pronouns" style "charinfo_label_text"
                                                text "[_p.get('sub','')] / [_p.get('obj','')] / [_p.get('pos','')] / [_p.get('ref','')] / [_p.get('pred','')]" style "charinfo_value_text" xmaximum 360 layout "subtitle"

                                            hbox:
                                                spacing 12
                                                yalign 0.5
                                                xalign 0.0
                                                text "Verb Form" style "charinfo_label_text"
                                                text "[_vs_label]" style "charinfo_value_text"
                                                textbutton "Change":
                                                    style "charinfo_action_button"
                                                    action Show("change_verbs_screen", npc_var=npc_var, npc_label=npc_default)

                                if _family_defs:
                                    frame:
                                        style "charinfo_section_frame"

                                        vbox:
                                            spacing 8
                                            text "Family Terms" style "charinfo_section_title_text"
                                            for term_key, term_label in _family_defs.items():
                                                hbox:
                                                    spacing 12
                                                    yalign 0.5
                                                    xalign 0.0
                                                    text "[term_key]" style "charinfo_label_text"
                                                    text "[_f.get(term_key, term_label)]" style "charinfo_value_text"
                                                    textbutton "Edit":
                                                        style "charinfo_action_button"
                                                        action Show("show_family_input_screen", npc_var=npc_var, term_key=term_key, term_label=term_key, term_default=term_label)

            hbox:
                spacing 22
                xalign 0.5
                textbutton "Reset to Defaults" action [Function(reset_all_character_defaults), Function(renpy.restart_interaction)] style "menu_button"
                textbutton "Return" action Return() style "menu_button"


style charinfo_card_frame is frame
style charinfo_section_frame is frame
style charinfo_title_text is gui_label_text
style charinfo_subtitle_text is gui_text
style charinfo_role_text is gui_text
style charinfo_name_text is gui_label_text
style charinfo_nickname_text is gui_text
style charinfo_section_title_text is gui_label_text
style charinfo_label_text is gui_text
style charinfo_value_text is gui_text
style charinfo_action_button is button
style charinfo_action_button_text is button_text

style charinfo_card_frame:
    background "#F2ECE0"
    padding (22, 18)
    margin (4, 4)

style charinfo_section_frame:
    background "#FBF8F1"
    padding (14, 12)
    margin (2, 2)

style charinfo_title_text:
    size 34
    color gui.accent_color
    text_align 0.0

style charinfo_subtitle_text:
    size 17
    color "#5C5346"
    text_align 0.0

style charinfo_role_text:
    size 15
    color "#8D5A2B"

style charinfo_name_text:
    size 28
    color "#241B12"

style charinfo_nickname_text:
    size 17
    color "#6B6257"
    italic True

style charinfo_section_title_text:
    size 20
    color "#3B2E20"

style charinfo_label_text:
    size 16
    color "#7A6B59"
    xminimum 130
    yalign 0.5

style charinfo_value_text:
    size 18
    color "#1F1811"
    xalign 0.0
    text_align 0.0
    yalign 0.5
    xminimum 180
    xmaximum 360

style charinfo_action_button:
    properties gui.button_properties("button")
    xminimum 120
    ypadding 6

style charinfo_action_button_text:
    properties gui.button_text_properties("button")


screen change_verbs_screen(npc_var, npc_label):

    tag menu

    frame:
        style_prefix "menu"
        xalign 0.5
        yalign 0.5
        xsize 500
        ysize 340

        vbox:
            spacing 20

            text f"Verbs — {npc_label}" size 26 xalign 0.5

            text "Choose verb form:" size 20 xalign 0.5

            hbox:
                spacing 20
                xalign 0.5

                textbutton "Singular (she/he)" action [
                    Function(set_pronoun_form, npc_var, "vs",   "s"),
                    Function(updatePronouns),
                    Return(),
                ]

                textbutton "Plural (they/them)" action [
                    Function(set_pronoun_form, npc_var, "vs",   ""),
                    Function(updatePronouns),
                    Return(),
                ]

            textbutton "Return" action Return() style "menu_button" xalign 0.5 top_margin 8


screen change_pronouns_screen(npc_var, npc_label):

    tag menu

    frame:
        style_prefix "menu"
        xalign 0.5
        yalign 0.5
        xsize 700
        ysize 500

        vbox:
            spacing 14

            text f"Pronouns — {npc_label}" size 26 xalign 0.5

            for form_key, form_label, form_hint in [
                ("sub",  "Subject",   "e.g. she / he / they"),
                ("obj",  "Object",    "e.g. her / him / them"),
                ("pos",  "Possessive","e.g. her / his / their"),
                ("ref",  "Reflexive", "e.g. herself / himself / themselves"),
                ("pred", "Predicative","e.g. hers / his / theirs"),
            ]:
                $ _p = _get_pronoun_dict(npc_var)

                frame:
                    background "#CCCCCC"
                    padding (10, 8)
                    xfill True

                    hbox:
                        spacing 16
                        xfill True
                        yalign 0.5

                        vbox:
                            yalign 0.5
                            text form_label size 18
                            text form_hint size 14 color "#666666"

                        text f"{_p.get(form_key, '')}" size 20 yalign 0.5 xalign 0.5

                        textbutton "Edit" yalign 0.5 xalign 1.0 action Show("show_pronoun_input_screen", npc_var=npc_var, form_key=form_key, pronoun_label=form_label, pronoun_default=_p.get(form_key, ""))

            textbutton "Return" action Return() style "menu_button" xalign 0.5
    
screen retry_wall():

    tag menu

    # Fullscreen container
    frame:
        xfill True
        yfill True
        background "#000000"

        grid 20 12:
            xfill True
            yfill True

            spacing 10

            # Fill the grid with "retry"
            for i in range(240):
                text "{glitch=50}{color=#ff0000}retry{/color}{/glitch}"
                #text "retry" size 20 color "#ff4444"