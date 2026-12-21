#TODO: Known bugs:
#The previously chosen in a loop underlining underlines things if you go back to a menu a second time like in the riddle section. It should instead show the right path you took in a previous loop.
#Sometimes input menus just don't seem to detect keystrokes (as far as I am aware this is mostly upon opening a quitsave on one of these and then entering it.)

#Choices menu has more space between first choice and top than dialog box has between first line and top, fix that to have the choices one have the same kind of spacing
#When skipping/autoforwarding with the green side icon and deactivating this, upon rerolling it also rerolls the activity which is kind of annoying, have this be persistent instead of being changed by rerolls
#The info and game tab their text content on the page is slanted again
#The underlining affects the profile choice aswell
#Probably disable rerolling at the main menu since it acts a bit weird with the tape mechanic. 
#---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#When doing the riddles for some reason she doesn't ask the riddle, probs something wrong with the flag logic itself thinking the player asked to skip them.
#There is a name_real and a realName, these should probably be unified

#TODO: Ideas: Maybe add a resolution setting/choose how big you want to make the windwos?
#For the lockers, add one locker that can "melt" two keys together. Also, a locker that has persistence between each profile so if you put something in there it can be taken out in a different profile. This way you could have a puzzle of combining different number keys to add their numbers together, like 2 22 keys would make a 44 key, 3 a 66. This would mean the 22 key won't spawn under the bed anymore though. (Also, maybe do like a name fusion if you named the keys) A new 22 key will always spawn if you reset the game back to start on a profile though
#This transport mechanic can also be used to get multiple memory crystals on the same profile
#Throwing a memory crystal at the theater to find who is responsible will allow you to meet the neya man.
#Abigail hands you a memory crystal after the succesful reunion saying she somehow feels like you might need it. It is this crystal that kind of lets her remember her past experiences in older builds of the (quest) games.
#Lilith might be a proto-narrator in the sense that all narrators are a shade of purple, the weakest one being the brightest shade of purple (have a certain range for this though and have all of them end on a specific number)
#Her mother is literally named lila, (lilac) so she might also be a weaker form of a narrator abandoning the narrators, losign her memory of ever being one and birthing lilith who has her powers but a bit sttronger (she narrates certain moments etc) With a neya crystal she might be able to actually influence the game enough/somewhat
#Thhe narrators are tied to the number 72 ,for the sigils, their color ends on 72 and is a shade of purple. Lilith end on 71
#There should be "fun values" per profile that alter certain events/have kind of eastereggs that are unique to the system. Take a look at how undertale does this for inspiration.
#@Some fun values that should be taken care of are 72 for the narrator/narrators and 71 for lilith herself. Then 22 and 33 but not sure for who. Also, have a cheatcode that can alter the fun value
#Lilith means the queen of monsters? Perhaps if the 72 narrators are the demons, lilith is their queen?
#The ambulance lady in a way is Life as the player is Death, the player forms one begining into many endings, the ambulance lady forms one ending into many beginings.
#For the lilith door puzzle with the tree profiles basically use this in a way to follow her beyond a door she summons if you follow the hidden plotline where she gains narrative powers and summons a door.
#She will try to ascend the game and try to be stronger and stringer yet realize that she by definition is stuck in the narrative of the game itself and therefore cannot ever really transcend it. Eventually she asks you to reset all the progress because she wants to be unaware of her powerlessness on this grander universal scale.
#The characters try to move on from the narrative just like the player does yet only the player can ever truly do so, the rest is merely still captured by the narrative of the game.
#The knock puzzle might be the climax of that story or perhaps it goes even further than that? The knock puzzle should reveal the door lilith summoned was to the gallery (Also the knock puzzle should be a post it message on the game menu left by lilith trying to communicate with you past the door.)
#Here she sees the first version of the game ever, and takes that abigail to be safe thus nothing really happens and the entire museum is empty. She then as a final kindness asks to resest the game since she also gained persistent memory and she realiseds she will never escape the narrative while being part of it.
#Lilith's favourite myths are that of persephone due to demeters reaction out of love and grief
#When you have the neya stone in your inventory and leave with the trinity, the world you end up in won't matter, because you see it too is not real.
#A light key, it unlocks a hidden door in the void. It'd show a sneakpeak of a next game but until then it is just craftable but not usueable. It would be made by combining one of every keytype
#  config.window_title = _("The beginning") Using this I can alter the text that gets displayed in the white border on the top of the window. (For what situations would this be useful?) Probably mostly for endings.
#Have the garbage signs of the heart be a code 
#One of the needed keys is the "stick key" which you get for getting all the endings (or atleast one variation of each unique ending) the joke with the stick key is that it's sticky, 
#HWhen lilith is awoken the save file she is from should have a black cutout in her place, perhaps even a cutout that glimpses into the gallery, and clicking itwould bring you into the gallery with the awoken lilith
#Since abigail that made a deal with censir is essentially the quest 1 version, use that dialogue for the censir to pull from.


#TODO: Lines that need implementing:
# "The truth is, most stories about Gods, Demons and other powerful figures are inspired by humanities aspects. So is it that shocking we humans might find mythical aspects in ourselves and others aswell? In each of us lies many a myth waiting for the moment it becomes percieved by another. Yet I wonder, wheter we are Gods or merely mortals dreaming to be? Does it make any difference? Our issues are our issues, and ascending would at best let them follow us and at worst be replaced with ones of a grander scale. So I wonder, was this quest to fix the problem not the problem in itself?"
#(Ambulance text) The thing is , the lives that I safe don't stick around. Only the dead ones do since they cannot move anymore. The living ones just dissapear back into the horde with so many faces it might aswell be faceless. Life is ever flowing. To expect it to stay still, to last forever is to just expect a strange permutation of death. You are so desperately trying to get her out alive, but I wonder what is next for you? Will you be able to lose her more than you ever did before?

# How many times a specific death must be seen before the narrator offers to skip it.
define death_skip_threshold = 4

default persistent.active_profile_slot = 1
default persistent.extra_profiles_unlocked = False
default persistent.profile_slot_data = {}
default persistent.profile_template_state = {}
default persistent.profile_preference_overrides = {}
default persistent.profile_continue_guard_slot = None
default _profile_continue_guard_slot = None
default persistent.profile_playtime_seconds = {}
default persistent.total_playtime_seconds = 0.0
default persistent.profile_schema_version = 1
# Contents of locker C-43, shared between profiles (deposited in profile 1, collected in profile 3).
default persistent.shared_locker_43c = []
# Equipment tables (per profile), mapping item name -> amount, so duplicates are allowed.
# What lies under the bed; everything the player carries ends up here after a loop.
default persistent.equipment_under_bed = {"key:A-22": 1, "?????": 1}
# What the player is currently carrying.
default persistent.equipment_player = {}
# Which "?????" sentences were already shown (per profile).
default persistent.under_bed_spoken = []
# Set once the player has made the deal with the censor (A.M.).
default persistent.censorDeal = False
# Per-profile "variation" number (0-100), rolled the first time a profile is opened. None means not rolled yet.
default persistent.variation = None
default _profile_context_active = False
default _profile_runtime_checkpoint = None

init python:
     def _equipment_table(name):
          table = getattr(persistent, name, None)
          if not isinstance(table, dict):
               table = {}
               setattr(persistent, name, table)
          return table

     def equipment_add(item, amount=1, under_bed=False):
          table = _equipment_table("equipment_under_bed" if under_bed else "equipment_player")
          table[item] = table.get(item, 0) + int(amount)

     def equipment_remove(item, amount=1, under_bed=False):
          # Returns True if enough of the item was available and removed.
          table = _equipment_table("equipment_under_bed" if under_bed else "equipment_player")
          amount = int(amount)
          if table.get(item, 0) < amount:
               return False
          table[item] -= amount
          if table[item] <= 0:
               del table[item]
          return True

     def equipment_count(item, under_bed=False):
          return _equipment_table("equipment_under_bed" if under_bed else "equipment_player").get(item, 0)

     def equipment_take_from_bed(item, amount=1):
          if equipment_remove(item, amount, under_bed=True):
               equipment_add(item, amount)
               return True
          return False

     def equipment_stash_under_bed():
          # Call on a loop: everything the player carries goes under the bed.
          carried = _equipment_table("equipment_player")
          for item, amount in list(carried.items()):
               equipment_add(item, amount, under_bed=True)
          carried.clear()

     # Keys are equipment items named "key:<letter>-<number>", like "key:A-22". Several keys can share a code.
     # Locker rows run A to I, so that is also the highest letter a key can have.
     KEY_LETTERS = "ABCDEFGHI"
     KEY_MAX_NUMBER = 99

     def key_parse(code):
          letter, number = code.split("-", 1)
          return letter, int(number)

     def key_item(code):
          return "key:" + code

     def key_codes(under_bed=False):
          # Sorted list of key codes like "A-22", repeated once per copy.
          table = _equipment_table("equipment_under_bed" if under_bed else "equipment_player")
          keys = []
          for item, amount in table.items():
               if item.startswith("key:"):
                    keys.extend([key_parse(item[4:])] * amount)
          return ["%s-%d" % k for k in sorted(keys)]

     def key_label(code):
          # The A-22 key can be given a name by the player.
          if code == "A-22" and getattr(persistent, "key", None):
               return persistent.key
          return "Key " + code

     def has_key(code):
          return equipment_count(key_item(code)) > 0

     def key_combine(code1, code2):
          # Letters add up with A as 1 (A + A = B), numbers add normally.
          # Returns the new key code, or None if it goes past the last letter or number.
          letter1, number1 = key_parse(code1)
          letter2, number2 = key_parse(code2)
          letter_total = (KEY_LETTERS.index(letter1) + 1) + (KEY_LETTERS.index(letter2) + 1)
          number_total = number1 + number2
          if letter_total > len(KEY_LETTERS) or number_total > KEY_MAX_NUMBER:
               return None
          return "%s-%d" % (KEY_LETTERS[letter_total - 1], number_total)

     # Pool for the "?????" under the bed; censored and glitched when read.
     # Each entry is (sentence, condition) or (sentence, condition, weight).
     # A condition of None means always available. Weight defaults to 1; 10 or more guarantees the line
     # whenever its condition passes and it hasn't been said yet.
     UNDER_BED_SENTENCES = [
          ("It is the heart, cold to the touch.", None, 10),
          ("Pulsating with unnatural life.", None),
          ("You see yourself reflected in it. A black bar over your eyes.", None),
          ("You see a frightened goddess.", lambda: persistent.trinity_sunMet, 9),
          ("You see an endless tunnel etched into a tree.", lambda: persistent.kokiri_knowledge, 9),
          ("You see a house made of nothing but worms.", None),
          ("You see a world full of death, but it's not this one.", lambda: persistent.lildeaths == 0),
          ("The tighter you grip it the faster it begins to pulse.", None),
          ("It is happy to be reunited.", None),
          ("One of three. The only one to curse this world with it's pressence.", None),
          ("It's heart.", None),
          ("You see an image of a gigantic door.", None), #TODO: If the player has received the memory crystal, also probably set this weight to 10.
     ]
     UNDER_BED_GUARANTEED_WEIGHT = 10
     UNDER_BED_REPEAT_CHANCE = 0.22
     UNDER_BED_GARBAGE_CHARACTERS = "#&@$*/|~^?!"

     def weighted_pick(candidates):
          # candidates: list of (sentence, weight). Weight 10+ wins outright.
          guaranteed = [c for c in candidates if c[1] >= UNDER_BED_GUARANTEED_WEIGHT]
          if guaranteed:
               candidates = guaranteed
          return random.choices([c[0] for c in candidates], weights=[c[1] for c in candidates])[0]

     def under_bed_choose_line():
          if not isinstance(persistent.under_bed_spoken, list):
               persistent.under_bed_spoken = []
          spoken = persistent.under_bed_spoken
          qualifying = []
          for entry in UNDER_BED_SENTENCES:
               text, condition = entry[0], entry[1]
               weight = entry[2] if len(entry) > 2 else 1
               if condition is None or condition():
                    qualifying.append((text, weight))
          if not qualifying:
               return None

          fresh = [c for c in qualifying if c[0] not in spoken]
          used = [c for c in qualifying if c[0] in spoken]

          # Occasionally repeat a spoken line; with none to repeat, fall back to an unsaid one.
          if used and random.random() < UNDER_BED_REPEAT_CHANCE:
               chosen = weighted_pick(used)
          elif fresh:
               chosen = weighted_pick(fresh)
          else:
               chosen = weighted_pick(used)

          if chosen not in spoken:
               spoken.append(chosen)
          return chosen

     UNDER_BED_FILLER_WORDS = {
          "it", "its", "it's", "a", "an", "the", "of", "to", "in", "on", "is", "are", "was", "but",
          "not", "this", "that", "and", "or", "you", "your", "one", "be", "at", "as", "by", "for",
     }

     def _under_bed_escape(text):
          # Say text is substituted more than once, so tag/interpolation brackets are doubled.
          return text.replace(chr(123), chr(123) * 2).replace(chr(91), chr(91) * 2)


     def under_bed_whisper():
          # With the deal made, the normal pool is read as plain text (AM says it in the bedLook menu).
          if getattr(persistent, "censorDeal", False):
               return _under_bed_escape(under_bed_choose_line() or "")
          line = under_bed_choose_line()
          if line is None:
               return ""
          words = line.split()
          # "You see" stays untouched, with nothing inserted inside it.
          protected = 2 if line.startswith("You see") else 0

          def core(word):
               return "".join(ch for ch in word.lower() if ch.isalpha() or ch == "'")

          candidates = list(range(protected, len(words)))
          meaningful = [i for i in candidates if core(words[i]) not in UNDER_BED_FILLER_WORDS]
          # At least a third (rounded up, minimum one) of the meaningful words are always censored.
          pool = meaningful or candidates
          forced = set(random.sample(pool, min(len(pool), max(1, -(-len(pool) // 3))))) if pool else set()

          out = []
          for i, word in enumerate(words):
               if i in forced:
                    censor = True
               elif i < protected:
                    censor = False
               elif i in meaningful:
                    censor = random.random() < 0.35
               else:
                    censor = random.random() < 0.05

               if censor:
                    out.append("".join(censor_block() if ch.isalnum() else _under_bed_escape(ch) for ch in word))
               else:
                    out.append(_under_bed_escape(word))
               if i >= protected and i < len(words) - 1 and random.random() < 0.4:
                    out.append("".join(random.choice(UNDER_BED_GARBAGE_CHARACTERS) for _ in range(random.randint(2, 6))))
          return " ".join(out)

     


# Declare characters used by this game. The color argument colorizes the
# name of the character.

init python:
     import re
     import time
     import copy
     import random

     PROFILE_SLOT_COUNT = 6
     PROFILE_DEATH_COUNTER_THRESHOLD = 1
     VARIATION_MIN = 0
     VARIATION_MAX = 100
     PROFILE_SYSTEM_KEYS = {
          "active_profile_slot",
          "extra_profiles_unlocked",
          "profile_continue_guard_slot",
          "profile_playtime_seconds",
          "total_playtime_seconds",
          "profile_slot_data",
          "profile_preference_overrides",
          "profile_template_state",
          "profile_schema_version",
     }
     # Keep user-facing UI/QOL settings global across profiles.
     PROFILE_GLOBAL_KEYS = {
          "thanks_note_spoken",
          "font_choice",
          "text_size_offset",
          "letter_spacing",
          "textbox_opacity",
          "text_outline",
          "dialogue_text_color",
          "inline_hover_text_color",
          "diuni_color_flag",

          "grid_choices",
          "inline_choices",
          "inline_choice_grow",
          "number_keys",
          "shared_locker_43c",
          "auto_pick_underlined_choice",
          "notebook_ripped_pages",
          "notebook_last_page",
     }

     PROFILE_CONTAINER_DEFAULTS = {
          "lilith_death_log": list,
          "equipment_under_bed": dict,
          "equipment_player": dict,
          "under_bed_spoken": list,
          "beach_book_passages_read": list,
     }

     def _profile_deepcopy(value):
          try:
               return copy.deepcopy(value)
          except Exception:
               return value

     def _profile_capture_state():
          data = {}
          for key, value in persistent.__dict__.items():
               if key in PROFILE_SYSTEM_KEYS or key in PROFILE_GLOBAL_KEYS:
                    continue
               if key.startswith("__"):
                    continue
               data[key] = _profile_deepcopy(value)
          return data

     def _profile_apply_state(state):
          merged = _profile_deepcopy(getattr(persistent, "profile_template_state", {}))
          if isinstance(state, dict):
               merged.update(_profile_deepcopy(state))

          # Fresh installs can have an empty profile template early in startup.
          # In that case, never clear persistent keys; wait until real state exists.
          if not isinstance(merged, dict) or not merged:
               return

          existing = list(persistent.__dict__.keys())
          for key in existing:
               if key in PROFILE_SYSTEM_KEYS or key in PROFILE_GLOBAL_KEYS:
                    continue
               if key.startswith("__"):
                    continue
               if key not in merged:
                    try:
                         delattr(persistent, key)
                    except Exception:
                         pass

          for key, value in merged.items():
               setattr(persistent, key, _profile_deepcopy(value))

          # Fields missing from an older profile state come back as None, so restore their container defaults.
          for key, factory in PROFILE_CONTAINER_DEFAULTS.items():
               if not isinstance(getattr(persistent, key, None), type(factory())):
                    setattr(persistent, key, factory())
          if "?????" not in persistent.equipment_under_bed and not persistent.equipment_under_bed and not persistent.equipment_player:
               persistent.equipment_under_bed = {"key:A-22": 1, "?????": 1}
     def _ensure_profile_meta():
          active_slot = getattr(persistent, "active_profile_slot", None)
          if active_slot not in range(1, PROFILE_SLOT_COUNT + 1):
               setattr(persistent, "active_profile_slot", 1)

          slot_data = getattr(persistent, "profile_slot_data", None)
          if not isinstance(slot_data, dict):
               slot_data = {}
               setattr(persistent, "profile_slot_data", slot_data)

          pref_overrides = getattr(persistent, "profile_preference_overrides", None)
          if not isinstance(pref_overrides, dict):
               pref_overrides = {}
               setattr(persistent, "profile_preference_overrides", pref_overrides)

          playtime_map = getattr(persistent, "profile_playtime_seconds", None)
          if not isinstance(playtime_map, dict):
               playtime_map = {}
               setattr(persistent, "profile_playtime_seconds", playtime_map)

          total_playtime = getattr(persistent, "total_playtime_seconds", 0.0)
          try:
               persistent.total_playtime_seconds = float(total_playtime or 0.0)
          except Exception:
               persistent.total_playtime_seconds = 0.0

          template = getattr(persistent, "profile_template_state", None)
          if not isinstance(template, dict) or not template:
               template = _profile_capture_state()
               setattr(persistent, "profile_template_state", template)
          # A template must never carry a rolled variation, otherwise new profiles would inherit it.
          template.pop("variation", None)

          for slot in range(1, PROFILE_SLOT_COUNT + 1):
               if slot not in slot_data or not isinstance(slot_data.get(slot), dict):
                    slot_data[slot] = _profile_deepcopy(template)
               if slot not in pref_overrides or not isinstance(pref_overrides.get(slot), dict):
                    pref_overrides[slot] = {}
               try:
                    playtime_map[slot] = float(playtime_map.get(slot, 0.0) or 0.0)
               except Exception:
                    playtime_map[slot] = 0.0

          # If profile slot data is still empty on first run, seed from current state.
          # This avoids starting from blank profile dicts after persistent data wipes.
          if not persistent.profile_template_state:
               seeded = _profile_capture_state()
               seeded.pop("variation", None)
               if seeded:
                    persistent.profile_template_state = _profile_deepcopy(seeded)
                    for slot in range(1, PROFILE_SLOT_COUNT + 1):
                         if not persistent.profile_slot_data.get(slot):
                              persistent.profile_slot_data[slot] = _profile_deepcopy(seeded)

     def profile_available_slot_count():
          return PROFILE_SLOT_COUNT if bool(getattr(persistent, "extra_profiles_unlocked", False)) else 3

     def profile_content_slot(slot=None):
          """Map extra profiles to their 1-3 exclusive-content counterpart without changing save identity."""
          if slot is None:
               slot = int(getattr(persistent, "active_profile_slot", 1))
          return ((int(slot) - 1) % 3) + 1

     STREAMING_PROCESS_NAMES = (
          "obs64.exe", "obs32.exe", "obs.exe", "streamlabs obs.exe", "streamlabs desktop.exe",
          "xsplit.core.exe", "xsplit.broadcaster.exe", "twitchstudio.exe",
          "bandicam.exe", "action_x64.exe", "camtasia.exe", "camtasiastudio.exe",
          "lightstream.exe", "vmix64.exe", "vmix.exe", "fraps.exe", "sharex.exe",
     )

     def is_streaming_or_recording():
          # Windows only: True when a known recording/streaming program is running.
          # Uses a direct process snapshot (milliseconds) rather than spawning tasklist.
          if not renpy.windows:
               return False
          try:
               import ctypes
               from ctypes import wintypes

               class PROCESSENTRY32W(ctypes.Structure):
                    _fields_ = [
                         ("dwSize", wintypes.DWORD), ("cntUsage", wintypes.DWORD),
                         ("th32ProcessID", wintypes.DWORD), ("th32DefaultHeapID", ctypes.c_size_t),
                         ("th32ModuleID", wintypes.DWORD), ("cntThreads", wintypes.DWORD),
                         ("th32ParentProcessID", wintypes.DWORD), ("pcPriClassBase", ctypes.c_long),
                         ("dwFlags", wintypes.DWORD), ("szExeFile", ctypes.c_wchar * 260),
                    ]

               kernel32 = ctypes.windll.kernel32
               kernel32.CreateToolhelp32Snapshot.restype = wintypes.HANDLE
               kernel32.CreateToolhelp32Snapshot.argtypes = [wintypes.DWORD, wintypes.DWORD]
               kernel32.Process32FirstW.argtypes = [wintypes.HANDLE, ctypes.POINTER(PROCESSENTRY32W)]
               kernel32.Process32NextW.argtypes = [wintypes.HANDLE, ctypes.POINTER(PROCESSENTRY32W)]
               kernel32.CloseHandle.argtypes = [wintypes.HANDLE]

               snapshot = kernel32.CreateToolhelp32Snapshot(0x2, 0)
               if not snapshot or snapshot == wintypes.HANDLE(-1).value:
                    return False
               try:
                    entry = PROCESSENTRY32W()
                    entry.dwSize = ctypes.sizeof(PROCESSENTRY32W)
                    more = kernel32.Process32FirstW(snapshot, ctypes.byref(entry))
                    while more:
                         if entry.szExeFile.lower() in STREAMING_PROCESS_NAMES:
                              return True
                         more = kernel32.Process32NextW(snapshot, ctypes.byref(entry))
               finally:
                    kernel32.CloseHandle(snapshot)
          except Exception:
               return False
          return False

     def _safe_save_persistent():
          # The persistent file can briefly vanish while it is being replaced (antivirus, cloud sync,
          # a second game instance). Retry once, and never let a failed save crash the game.
          for attempt in range(2):
               try:
                    renpy.save_persistent()
                    return True
               except (OSError, IOError):
                    time.sleep(0.2)
          return False

     def profile_sync_active(save_persistent=False):
          profile_record_playtime(save_persistent=False)
          _ensure_profile_meta()
          slot = int(getattr(persistent, "active_profile_slot", 1))
          persistent.profile_slot_data[slot] = _profile_capture_state()
          if save_persistent:
               _safe_save_persistent()

     def profile_reset_playtime_checkpoint():
          store._profile_runtime_checkpoint = float(renpy.get_game_runtime())

     def _profile_live_playtime_delta():
          checkpoint = getattr(store, "_profile_runtime_checkpoint", None)
          if checkpoint is None:
               return 0.0
          now = float(renpy.get_game_runtime())
          return max(0.0, now - float(checkpoint))

     def profile_record_playtime(save_persistent=False):
          _ensure_profile_meta()

          if not bool(getattr(store, "_profile_context_active", False)):
               profile_reset_playtime_checkpoint()
               return 0.0

          checkpoint = getattr(store, "_profile_runtime_checkpoint", None)
          if checkpoint is None:
               profile_reset_playtime_checkpoint()
               return 0.0

          now = float(renpy.get_game_runtime())
          delta = max(0.0, now - float(checkpoint))
          store._profile_runtime_checkpoint = now

          if delta <= 0.0:
               return 0.0

          slot = int(getattr(persistent, "active_profile_slot", 1))
          try:
               current_slot_time = float(persistent.profile_playtime_seconds.get(slot, 0.0) or 0.0)
          except Exception:
               current_slot_time = 0.0
          persistent.profile_playtime_seconds[slot] = current_slot_time + delta

          try:
               total_time = float(getattr(persistent, "total_playtime_seconds", 0.0) or 0.0)
          except Exception:
               total_time = 0.0
          persistent.total_playtime_seconds = total_time + delta

          if save_persistent:
               renpy.save_persistent()

          return delta

     def profile_slot_playtime_seconds(slot, include_live=False):
          _ensure_profile_meta()
          slot = int(slot)
          try:
               total = float(persistent.profile_playtime_seconds.get(slot, 0.0) or 0.0)
          except Exception:
               total = 0.0

          if include_live and bool(getattr(store, "_profile_context_active", False)):
               if int(getattr(persistent, "active_profile_slot", 1)) == slot:
                    total += _profile_live_playtime_delta()

          return max(0.0, total)

     def profile_total_playtime_seconds(include_live=False):
          _ensure_profile_meta()
          try:
               total = float(getattr(persistent, "total_playtime_seconds", 0.0) or 0.0)
          except Exception:
               total = 0.0

          if include_live and bool(getattr(store, "_profile_context_active", False)):
               total += _profile_live_playtime_delta()

          return max(0.0, total)

     def format_playtime_hms(total_seconds):
          seconds = int(max(0, total_seconds))
          hours = seconds // 3600
          minutes = (seconds % 3600) // 60
          secs = seconds % 60
          return "%02dh %02dm %02ds" % (hours, minutes, secs)

     def _profile_apply_preference_overrides(slot):
          _ensure_profile_meta()
          overrides = persistent.profile_preference_overrides.get(int(slot), {})
          if not isinstance(overrides, dict):
               return
          for key, value in overrides.items():
               setattr(persistent, key, _profile_deepcopy(value))
          sync_diuni_color_flag()

     def profile_apply_preference(key, value, scope="all", save_persistent=True):
          _ensure_profile_meta()
          slot = int(getattr(persistent, "active_profile_slot", 1))
          key = str(key)

          if scope == "profile":
               overrides = persistent.profile_preference_overrides.get(slot, {})
               if not isinstance(overrides, dict):
                    overrides = {}
               overrides[key] = _profile_deepcopy(value)
               persistent.profile_preference_overrides[slot] = overrides
               setattr(persistent, key, _profile_deepcopy(value))
          else:
               setattr(persistent, key, _profile_deepcopy(value))
               for s in range(1, PROFILE_SLOT_COUNT + 1):
                    overrides = persistent.profile_preference_overrides.get(s, {})
                    if isinstance(overrides, dict) and key in overrides:
                         try:
                              del overrides[key]
                         except Exception:
                              pass
                    persistent.profile_preference_overrides[s] = overrides if isinstance(overrides, dict) else {}

          if save_persistent:
               renpy.save_persistent()

     def profile_quitsave_slot(slot=None):
          if slot is None:
               slot = int(getattr(persistent, "active_profile_slot", 1))
          return "p%d-quitsave" % int(slot)

     def profile_clear_continue_guard(save_persistent=False):
          store._profile_continue_guard_slot = None
          if getattr(persistent, "profile_continue_guard_slot", None) is not None:
               persistent.profile_continue_guard_slot = None
               if save_persistent:
                    renpy.save_persistent()

     def _profile_newest_named_save(slot, exclude_slotname=None):
          """Return newest save slot name for a profile (excluding quitsave by default)."""
          slot = int(slot)
          prefix = "p%d-" % slot
          newest_slotname = None
          newest_mtime = -1.0

          try:
               for save in renpy.list_slots(prefix):
                    slotname = save
                    if not isinstance(slotname, str):
                         continue
                    if not slotname.startswith(prefix):
                         continue
                    if exclude_slotname is not None and slotname == exclude_slotname:
                         continue

                    try:
                         mtime = float(renpy.slot_mtime(slotname) or 0.0)
                    except Exception:
                         mtime = 0.0

                    if mtime >= newest_mtime:
                         newest_mtime = mtime
                         newest_slotname = slotname
          except Exception:
               return None

          return newest_slotname

     def profile_try_continue(slot=None):
          # Always try resuming this profile when selected from Start.
          if slot is None:
               slot = int(getattr(persistent, "active_profile_slot", 1))
          slot = int(slot)

          # Clear legacy persisted guard values from older builds.
          if getattr(persistent, "profile_continue_guard_slot", None) is not None:
               persistent.profile_continue_guard_slot = None
          store._profile_continue_guard_slot = None

          qslot = profile_quitsave_slot(slot)

          # A previous load attempt that never finished means that save loops; discard it.
          pending = getattr(persistent, "profile_pending_load", None)
          if pending is not None:
               persistent.profile_pending_load = None
               renpy.save_persistent()
               return False

          if renpy.can_load(qslot):
               persistent.profile_pending_load = qslot
               renpy.save_persistent()
               renpy.load(qslot)
               return True

          # Fallback: if quitsave is missing, try newest regular save for this profile.
          fallback_slot = _profile_newest_named_save(slot, exclude_slotname=qslot)
          if fallback_slot is not None and renpy.can_load(fallback_slot):
               persistent.profile_pending_load = fallback_slot
               renpy.save_persistent()
               renpy.load(fallback_slot)
               return True

          return False

     def _variation_valid(value):
          return isinstance(value, int) and not isinstance(value, bool) and VARIATION_MIN <= value <= VARIATION_MAX

     def profile_ensure_variation():
          # Rolls a variation for the active profile if it has none yet (first open, or after a delete/start over).
          if not _variation_valid(getattr(persistent, "variation", None)):
               persistent.variation = random.randint(VARIATION_MIN, VARIATION_MAX)
          slot = int(getattr(persistent, "active_profile_slot", 1))
          state = persistent.profile_slot_data.get(slot)
          if isinstance(state, dict):
               state["variation"] = persistent.variation
          return persistent.variation

     def profile_variation():
          return profile_ensure_variation()

     def profile_set_variation(value):
          # Returns True when the value is a valid variation and was applied to the active profile.
          try:
               value = int(value)
          except (TypeError, ValueError):
               return False
          if not _variation_valid(value):
               return False
          persistent.variation = value
          profile_ensure_variation()
          return True

     def variation_is(number):
          return profile_variation() == int(number)

     def variation_in(low, high):
          # Inclusive range check, e.g. variation_in(1, 33).
          return int(low) <= profile_variation() <= int(high)

     def variation_matches(*specs):
          # Each spec is either a number (66) or an inclusive (low, high) range ((1, 33)). True if any spec fits.
          current = profile_variation()
          for spec in specs:
               if isinstance(spec, (tuple, list)):
                    if int(spec[0]) <= current <= int(spec[1]):
                         return True
               elif current == int(spec):
                    return True
          return False

     def profile_activate(slot, save_persistent=True):
          slot = int(slot)
          if slot < 1 or slot > PROFILE_SLOT_COUNT:
               slot = 1

          _ensure_profile_meta()
          previous = int(getattr(persistent, "active_profile_slot", 1))
          if previous == slot:
               persistent.active_profile_slot = slot
               profile_ensure_variation()
               set_profile_save_context(slot)
               store._profile_context_active = True
               profile_reset_playtime_checkpoint()
               sync_character_files()
               if save_persistent:
                    renpy.save_persistent()
               return

          profile_sync_active(save_persistent=False)

          _profile_apply_state(persistent.profile_slot_data.get(slot, {}))
          persistent.active_profile_slot = slot
          _profile_apply_preference_overrides(slot)
          profile_ensure_variation()
          persistent.profile_slot_data[slot] = _profile_capture_state()
          set_profile_save_context(slot)
          store._profile_context_active = True
          profile_reset_playtime_checkpoint()
          sync_character_files()

          if save_persistent:
               renpy.save_persistent()

     def initialize_profile_system():
          _ensure_profile_meta()
          active_slot = int(getattr(persistent, "active_profile_slot", 1))
          _profile_apply_state(persistent.profile_slot_data.get(active_slot, {}))
          persistent.active_profile_slot = active_slot
          _profile_apply_preference_overrides(active_slot)
          set_profile_save_context(active_slot)
          profile_reset_playtime_checkpoint()

     def set_profile_save_context(slot=None):
          if slot is None:
               slot = int(getattr(persistent, "active_profile_slot", 1))
          store._quit_slot = "p%d-quitsave" % int(slot)

     def profile_page_name(page):
          slot = int(getattr(persistent, "active_profile_slot", 1))
          return "p%d-%s" % (slot, page)

     def profile_quick_slot_name():
          slot = int(getattr(persistent, "active_profile_slot", 1))
          return "p%d-quick" % slot

     def profile_slot_label(slot):
          _ensure_profile_meta()
          state = persistent.profile_slot_data.get(int(slot), {})
          if not isinstance(state, dict):
               return "Empty"
          has_name = bool(state.get("name"))
          has_progress = bool(state.get("lildeaths", 0) > 0 or state.get("retry_counter", 0) > 0)
          if not (has_name or has_progress):
               # A profile that has been played (or pasted) has save files even before any death is recorded.
               try:
                    has_progress = len(list(renpy.list_slots("p%d-" % int(slot)))) > 0
               except Exception:
                    pass
          return "Used" if (has_name or has_progress) else "Empty"

     def profile_slot_is_used(slot):
          return profile_slot_label(slot) == "Used"

     def profile_slot_can_copy(slot):
          # Besides recorded progress, the active profile or any slot with saves is worth copying.
          slot = int(slot)
          if profile_slot_is_used(slot):
               return True
          if int(getattr(persistent, "active_profile_slot", 1)) == slot and bool(getattr(store, "_profile_context_active", False)):
               return True
          try:
               return len(list(renpy.list_slots("p%d-" % slot))) > 0
          except Exception:
               return False

     def profile_slot_state_value(slot, key, default=0):
          _ensure_profile_meta()
          state = persistent.profile_slot_data.get(int(slot), {})
          if not isinstance(state, dict):
               return default
          return state.get(key, default)

     def _profile_slot_empty_state():
          template = _profile_deepcopy(getattr(persistent, "profile_template_state", {}))
          if not isinstance(template, dict):
               template = {}

          # Keep the baseline defaults but clear profile-specific progress.
          template["name"] = None
          template["lildeaths"] = 0
          template["retry_counter"] = 0
          # Cleared so the profile rolls a fresh variation the next time it is opened.
          template["variation"] = None
          return template

     def _profile_delete_slot_saves(slot):
          slot = int(slot)
          prefix = "p%d-" % slot
          try:
               for save in renpy.list_slots(prefix):
                    slotname = save
                    if isinstance(slotname, str) and slotname.startswith(prefix):
                         try:
                              renpy.unlink_save(slotname)
                         except Exception:
                              pass
          except Exception:
               pass

          qslot = profile_quitsave_slot(slot)
          try:
               if renpy.can_load(qslot):
                    renpy.unlink_save(qslot)
          except Exception:
               pass

     def profile_clear_saves_after_persistent_wipe():
          # Ren'Py's launcher clears persistent data but leaves the game's save files in place.
          # An empty profile registry identifies that reset before startup recreates its defaults.
          slot_data = getattr(persistent, "profile_slot_data", None)
          if isinstance(slot_data, dict) and slot_data:
               return False

          uncleared_saves = []
          for slot in range(1, PROFILE_SLOT_COUNT + 1):
               _profile_delete_slot_saves(slot)
               prefix = "p%d-" % slot
               uncleared_saves.extend(
                    save for save in renpy.list_slots(prefix)
                    if isinstance(save, str) and save.startswith(prefix)
               )

          if uncleared_saves:
               renpy.log("profile_clear_saves_after_persistent_wipe: could not remove %r" % uncleared_saves)
               renpy.notify("Some profile saves could not be cleared after resetting persistent data.")
               return False
          return True

     def _profile_copy_slot_saves(source_slot, target_slot):
          # Replace the target's save files with copies of the source's, including the quitsave.
          source_prefix = "p%d-" % int(source_slot)
          target_prefix = "p%d-" % int(target_slot)
          _profile_delete_slot_saves(target_slot)
          # Only refresh the quitsave while actually in-game; from the main menu it would capture the profile menu itself and loop forever on load.
          try:
               if (int(getattr(persistent, "active_profile_slot", 1)) == int(source_slot)
                         and not getattr(store, "main_menu", False)
                         and bool(getattr(store, "_profile_context_active", False))):
                    profile_save_quitsave()
          except Exception:
               pass
          try:
               names = list(renpy.list_slots("p%d-" % int(source_slot)))
          except Exception:
               names = []
          for name in names:
               if isinstance(name, str) and name.startswith(source_prefix):
                    try:
                         renpy.copy_save(name, target_prefix + name[len(source_prefix):])
                    except Exception:
                         pass

     def profile_delete_slot(slot, save_persistent=True):
          _ensure_profile_meta()
          slot = int(slot)
          if slot < 1 or slot > PROFILE_SLOT_COUNT:
               return False

          old_state = persistent.profile_slot_data.get(slot, {})
          file_state = persistent.character_file_state if int(getattr(persistent, "active_profile_slot", 1)) == slot else old_state.get("character_file_state")
          persistent.profile_slot_data[slot] = _profile_slot_empty_state()
          persistent.profile_slot_data[slot]["character_file_state"] = character_file_reset_state(slot, file_state)
          persistent.profile_preference_overrides[slot] = {}
          persistent.profile_playtime_seconds[slot] = 0.0
          _profile_delete_slot_saves(slot)

          if int(getattr(persistent, "active_profile_slot", 1)) == slot:
               _profile_apply_state(persistent.profile_slot_data[slot])
               _profile_apply_preference_overrides(slot)
               set_profile_save_context(slot)
               profile_ensure_variation()

          if save_persistent:
               renpy.save_persistent()
          return True

     def profile_copy_slot(source_slot, target_slot, overwrite=False, save_persistent=True):
          _ensure_profile_meta()
          source_slot = int(source_slot)
          target_slot = int(target_slot)

          if source_slot < 1 or source_slot > PROFILE_SLOT_COUNT:
               return False
          if target_slot < 1 or target_slot > PROFILE_SLOT_COUNT:
               return False
          if source_slot == target_slot:
               return False
          if profile_slot_is_used(target_slot) and not overwrite:
               return False

          source_state = persistent.profile_slot_data.get(source_slot, {})
          if not isinstance(source_state, dict):
               return False

          target_state = persistent.profile_slot_data.get(target_slot, {})
          file_state = persistent.character_file_state if int(getattr(persistent, "active_profile_slot", 1)) == target_slot else target_state.get("character_file_state")
          persistent.profile_slot_data[target_slot] = _profile_deepcopy(source_state)
          persistent.profile_slot_data[target_slot]["character_file_state"] = character_file_reset_state(target_slot, file_state)

          source_overrides = persistent.profile_preference_overrides.get(source_slot, {})
          if not isinstance(source_overrides, dict):
               source_overrides = {}
          persistent.profile_preference_overrides[target_slot] = _profile_deepcopy(source_overrides)

          try:
               source_time = float(persistent.profile_playtime_seconds.get(source_slot, 0.0) or 0.0)
          except Exception:
               source_time = 0.0
          persistent.profile_playtime_seconds[target_slot] = source_time

          _profile_copy_slot_saves(source_slot, target_slot)

          if int(getattr(persistent, "active_profile_slot", 1)) == target_slot:
               _profile_apply_state(persistent.profile_slot_data[target_slot])
               _profile_apply_preference_overrides(target_slot)
               set_profile_save_context(target_slot)

          if save_persistent:
               renpy.save_persistent()
          return True

     # Screen actions: Function() ends the interaction when it returns a non-None value, which closed the menu.
     def profile_delete_slot_ui(slot):
          profile_delete_slot(slot, True)

     def profile_copy_slot_ui(source_slot, target_slot, overwrite=False):
          # The active slot's stored data is only refreshed on sync, so refresh it before copying from it.
          profile_sync_active()
          profile_copy_slot(source_slot, target_slot, overwrite, True)

     def profile_choice_bullet_deaths(choice_caption, fallback_deaths=None):
          """Return death count for profile menu choices so each slot gets its own bullet."""
          _ensure_profile_meta()

          if fallback_deaths is None:
               fallback_deaths = int(getattr(persistent, "lildeaths", 0) or 0)

          try:
               caption = re.sub(r"\{[^}]*\}", "", str(choice_caption or "")).strip()
               match = re.match(r"^Profile\s+(\d+)\b", caption)
               if match:
                    slot = int(match.group(1))
                    if 1 <= slot <= PROFILE_SLOT_COUNT:
                         state = persistent.profile_slot_data.get(slot, {})
                         if isinstance(state, dict):
                              return int(state.get("lildeaths", fallback_deaths) or 0)
          except Exception:
               pass

          return int(fallback_deaths)

     def profile_flag_active_in_all(flag_name):
          _ensure_profile_meta()
          profile_sync_active(save_persistent=False)
          for slot in range(1, profile_available_slot_count() + 1):
               state = persistent.profile_slot_data.get(slot, {})
               if not bool(state.get(flag_name, False)):
                    return False
          return True

     def profile_prepare_save():
          # Keep the active profile snapshot up to date before writing save slots.
          profile_sync_active(save_persistent=False)

     def profile_save_quitsave():
          if not bool(getattr(store, "_profile_context_active", False)):
               return
          # From the main menu a save would capture the profile menu itself and loop back to it on load.
          if getattr(store, "main_menu", False):
               return
          profile_prepare_save()
          try:
               renpy.save(profile_quitsave_slot())
          except Exception:
               pass

     def profile_switch(slot):
          slot = int(slot)
          current = int(getattr(persistent, "active_profile_slot", 1))
          if slot == current:
               return
          # Keep the current position in the profile being left, then resume the chosen one.
          if not getattr(store, "main_menu", False):
               store._profile_context_active = True
               profile_prepare_save()
               try:
                    renpy.save(profile_quitsave_slot(current))
                    renpy.log("profile_switch: saved %s" % profile_quitsave_slot(current))
               except Exception as e:
                    renpy.log("profile_switch: save failed: %r" % (e,))
                    renpy.notify("Could not save the current profile position.")
          profile_activate(slot)
          profile_try_continue(slot)

     def _profile_after_load_callback():
          # Re-apply slot naming after a load to keep profile save/load isolated.
          store._profile_continue_guard_slot = None
          persistent.profile_pending_load = None
          set_profile_save_context()
          store._profile_context_active = True
          profile_reset_playtime_checkpoint()

     config.after_load_callbacks.append(_profile_after_load_callback)

     # Tracks which character is actively speaking for callback-driven sprites.
     speaking = None
     speaking_states = {}

     TALKING_MODE_ADAPTIVE = "adaptive"
     TALKING_MODE_FIXED = "fixed"
     TALKING_MODE_MIXED = "mixed"
     FIXED_TALKING_INTERVAL = 0.20
     MIXED_SYLLABLES_PER_SECOND = 4.0

     def get_talking_animation_mode():
          return getattr(persistent, "talking_animation_mode", TALKING_MODE_ADAPTIVE)

     def get_talking_animation_mode_label(mode=None):
          mode = mode or get_talking_animation_mode()

          if mode == TALKING_MODE_FIXED:
               return "Fixed Interval"
          if mode == TALKING_MODE_MIXED:
               return "Count + Fixed Speed"
          return "Count + Text Speed"

     # Ensure narrator dialogue tracking containers exist on persistent storage.
     def ensure_narrator_dialogue_store():
          seen = getattr(persistent, "narrator_dialogue_seen", None)
          state = getattr(persistent, "narrator_dialogue_state", None)

          if seen is None:
               setattr(persistent, "narrator_dialogue_seen", [])
          if state is None:
               setattr(persistent, "narrator_dialogue_state", {})

     # Check whether a specific narrator dialogue id has already been shown.
     def narrator_dialogue_seen(dialogue_id):
          ensure_narrator_dialogue_store()
          return dialogue_id in getattr(persistent, "narrator_dialogue_seen", [])

     # Mark a narrator dialogue id as shown once so it does not repeat.
     def narrator_dialogue_mark_seen(dialogue_id):
          ensure_narrator_dialogue_store()
          seen = getattr(persistent, "narrator_dialogue_seen", [])
          if dialogue_id not in seen:
               seen.append(dialogue_id)
               setattr(persistent, "narrator_dialogue_seen", seen)

     # Read a keyed narrator state value (counter/flag) with a fallback default.
     def narrator_dialogue_state_get(key, default=0):
          ensure_narrator_dialogue_store()
          state = getattr(persistent, "narrator_dialogue_state", {})
          return state.get(key, default)

     # Set a keyed narrator state value and return the value that was stored.
     def narrator_dialogue_state_set(key, value):
          ensure_narrator_dialogue_store()
          state = getattr(persistent, "narrator_dialogue_state", {})
          state[key] = value
          setattr(persistent, "narrator_dialogue_state", state)
          return value

     # Increment a keyed narrator state counter and return its updated value.
     def narrator_dialogue_state_inc(key, amount=1):
          ensure_narrator_dialogue_store()
          state = getattr(persistent, "narrator_dialogue_state", {})
          state[key] = state.get(key, 0) + amount
          setattr(persistent, "narrator_dialogue_state", state)
          return state[key]

     def strip_dialogue_text(text):
          text = re.sub(r"\{[^}]*\}", "", text or "")
          text = re.sub(r"\s+", " ", text)
          return text.strip()

     def estimate_syllables(text):
          words = re.findall(r"[a-zA-Z']+", text.lower())
          total = 0

          for word in words:
               word = re.sub(r"[^a-z]", "", word)
               if not word:
                    continue

               syllables = len(re.findall(r"[aeiouy]+", word))

               if word.endswith("e") and not word.endswith(("le", "ye")) and syllables > 1:
                    syllables -= 1

               total += max(1, syllables)

          return max(1, total)

     def estimate_speaking_interval(text):
          visible_text = strip_dialogue_text(text)

          if not visible_text:
               return 0.18

          preferences = getattr(store, "_preferences", None)
          text_cps = getattr(preferences, "text_cps", 0) if preferences else 0

          if not text_cps or text_cps <= 0:
               return 0.18

          segment_duration = max(len(visible_text), 1) / float(text_cps)
          syllable_count = estimate_syllables(visible_text)
          interval = segment_duration / max(syllable_count * 2.0, 1.0)

          return max(0.07, min(0.35, interval))

     def build_speaking_state(text):
          visible_text = strip_dialogue_text(text)
          syllable_count = estimate_syllables(visible_text)
          mode = get_talking_animation_mode()

          if mode == TALKING_MODE_FIXED:
               return {
                    "mode": mode,
                    "interval": FIXED_TALKING_INTERVAL,
                    "duration": None,
                    "stop_on_slow_done": True,
               }

          if mode == TALKING_MODE_MIXED:
               return {
                    "mode": mode,
                    "interval": FIXED_TALKING_INTERVAL,
                    "duration": max(syllable_count / MIXED_SYLLABLES_PER_SECOND, FIXED_TALKING_INTERVAL),
                    "started_at": None,
                    "stop_on_slow_done": False,
               }

          return {
               "mode": mode,
               "interval": estimate_speaking_interval(visible_text),
               "duration": None,
               "stop_on_slow_done": True,
          }

     def while_speaking(name, open_d, closed_d, done_d, st, at):
          state = speaking_states.get(name)

          if state is None:
               return done_d, None

          is_active = False

          if state["mode"] == TALKING_MODE_MIXED:
               duration = state.get("duration")
               started_at = state.get("started_at")
               elapsed = (time.time() - started_at) if started_at is not None else 0.0
               is_active = duration is not None and elapsed < duration
          else:
               is_active = speaking == name

          if is_active:
               interval = state.get("interval", FIXED_TALKING_INTERVAL)
               cycle = interval * 2.0

               if (st % cycle) < interval:
                    return open_d, interval
               return closed_d, interval

          return done_d, None

     curried_while_speaking = renpy.curry(while_speaking)

     def WhileSpeaking(name, open_d, closed_d, done_d=Null()):
          return DynamicDisplayable(curried_while_speaking(name, open_d, closed_d, done_d))

     def speaker_callback(name, event, what=None, start=None, end=None, **kwargs):
          global speaking

          if event == "show":
               speaking = name
               segment = what[start:end] if what is not None and start is not None and end is not None else what
               speaking_states[name] = build_speaking_state(segment)
               if speaking_states[name]["mode"] == TALKING_MODE_MIXED:
                    speaking_states[name]["started_at"] = time.time()
          elif event == "slow_done":
               state = speaking_states.get(name)
               if state is None or state.get("stop_on_slow_done", True):
                    speaking = None
                    speaking_states.pop(name, None)
          elif event == "end":
               speaking = None
               speaking_states.pop(name, None)

     speaker = renpy.curry(speaker_callback)

define l = Character("[persistent.date]", callback=speaker("l"), show_nametag="#D648D7")
define n = Character("Narrator", show_nametag="#791f67")
default internName = "Intern"
define intern = Character("[internName]", show_nametag="#791f67")
define r = Character("[roseName]", show_nametag="#B5436F")
default roseName = "Old lady"
define gd = Character("[gooseDev]", show_nametag="#237028c7")
default gooseDev = "???"
define wa = Character("Waitress", show_nametag="#db372b")
define b = Character("Barista")
define bs = Character("Bookstore lady", show_nametag="#7c4c12")
define de = Character("Demetrius", show_nametag="#720a7b") #TODO: Check who of these two has the most expertise. The lower power a "narrator" has the lower the color of them are.
define ad = Character("Adriel", show_nametag="#65057f")
define a = Character("[persistent.date_sis]", show_nametag="#db610a")
define d = Character("[persistent.date_dad]", show_nametag="#00FFFF") #Quite nice, in a way they seem themselves as poison. Cyan(ide)
define j = Character("[persistent.date_ghost]", show_nametag="#d70808")
define li = Character("[persistent.date_mom]", show_nametag="#C8A2C8")
define q = Character("[mysteriousCallerName]", show_nametag="#40c496")
default mysteriousCallerName = "[persistent.date_ghost]"
define p = Character("[persistent.name]", show_nametag="player")
define pr = Character("persistent.realName or persistent.name_real or persistent.name", dynamic=True, show_nametag="real_player")
define dev = Character("Developer", show_nametag="#71635f")
define mt = Character("Arborist", show_nametag="#014209")
define ship = Character("Ship", show_nametag="#c7ffea")
define ll = Character("Lady of the lake", show_nametag="#4d93e3")
define sg = Character("Sun Goddess", show_nametag="#ffa600")
define m = Character("Moon", show_nametag="#f8ea9e")
define pit = Character("???", show_nametag="#762020")
define cbv = Character("S.", show_nametag="#056a06") #TODO: this should be the hover color but differentiated somehow
define watchName = "???"
define w = Character("[watchName]", show_nametag="#b37502")
define am = Character("A.M.")

label am_followup_say(who, segment):
     $ source = choose_am_voice_line(segment)
     $ what = censor_to_secret(source, segment)
     $ paced_dialogue_say(who, what)
     return

label am_test_loop:
     am "greetings. Have you seen the girl?"
     return


default date_sub = "she"
default date_obj = "her"
default date_pos = "her"
default date_is  = "is"
default from_menu = False
default persistent.talking_animation_mode = "adaptive"
default persistent.narrator_dialogue_seen = []
default persistent.narrator_dialogue_state = {}

default persistent.am_allowed_speakers = ["Abigail"]
default persistent.am_voice_pool = {
     #TODO: Probably remove these ones and make sure that the voice pool thing is working.
     "Abigail": [
          "I can see the truth.",
          "I knew it was a lie.",
          "You should have noticed the cracks sooner.",
          "I am still here, even when the room goes quiet.",
          "You are not the only one hiding behind a smile.",
     ],
     "Lilith": [
          "The moon watches me.",
          "The room is quiet.",
          "You keep returning to the same mistake.",
          "I have heard this dream before.",
          "There is a rhythm beneath the silence.",
     ],
}
default am_possession_active = False
default am_possession_targets = []
default am_possession_index = 0
default am_possession_lilith_pool = []
default am_recent_lilith_lines = []

# Flash overlay screen for flash_screen effect
screen flash(color="#ff0000"):
     add Solid(color) at flash_fade

transform flash_fade:
     alpha 1.0
     linear 0.15 alpha 1.0
     pause 0.2
     linear 0.15 alpha 0.0

# Family term shorthands (defaulted for store variable safety)
default date_sibShort = "sis"
default date_sib = "sister"
default date_child = "daughter"
default sis_sibShort = "sis"
default sis_sib = "sister"
default sis_child = "daughter"
default dad_parShort = "dad"
default dad_par = "father"
default mom_parShort = "mom"
default mom_par = "mother"
default ghost_sibShort = "bro"
default ghost_sib = "brother"
default ghost_child = "son"


image forestHill = "kokiriForestHill.png"

image red = Solid("#780808")

image burgerRestaurant_bg = "burgerBackground.png"
image burgerRestaurant_fg = "burgerForeground.png"

image chineseRestaurant_bg = "chineseBackground.png"
image chineseRestaurant_fg = "chineseForeground.png"

layeredimage burgerRestaurant:
     always "burgerRestaurant_bg"
     always "burgerRestaurant_fg"

layeredimage chineseRestaurant:
     always "chineseRestaurant_bg"
     always "chineseRestaurant_fg"

layeredimage burgerRestaurantBack:
     always "burgerRestaurant_bg"

layeredimage burgerRestaurantFront:
     always "burgerRestaurant_fg"

# Lilith sprites (closed/open mouth). Is it possible to animae this?
image lilith talk_closed = "lilithHappyTalkingClosed.png"
image lilith talk_open = "lilithHappyTalkingOpen.png"

image lilith talking_happy = WhileSpeaking("l", "lilith talk_open", "lilith talk_closed", "lilith talk_closed")


# The game starts here.
#I should have made all flags that need remembering end with "_knowledge" do this from now on for each such flag and also make the flags underneath this work like that and the if cases that check for these flags also need to be properly changed.
#The explanation text will also need a full file, maybe Kokiri will need multiple.


label start:
     $ _quit_slot = "quitsave"



     if persistent.firstboot == None:

          #This line ensures all flags that don't need constant resetting get reset only the first time the player boots the game.
          default persistent.firstboot = True
          default persistent._console_short=False
          default persistent.censor_mode = False
          default persistent.message_index = 0
          default persistent.letter_index = 0
          default persistent.name = None
          default persistent.canSave = False
          #Deaths:
          default persistent.death_seen_counts = {}
          default persistent.death_skip_always = {}
          default persistent.death_skip_prompt_counts = {}
          default persistent.death_skip_id_order = []
          default persistent.lildeaths = 0
          default persistent.nightmareCounter = 0
          default persistent.retry_counter = 0
          default persistent.name_real = ""
          #Main restaurant deaths:
          default persistent.chinese_death_1 = False
          default persistent.cafe_death_1 = False
          default persistent.burger_death_1 = False
          default persistent.chinese_death_2 = False
          default persistent.cafe_death_2 = False
          default persistent.burger_death_2 = False
          #Car deaths under here:
          default persistent.chinese_car_death = False
          default persistent.cafe_car_death = False
          default persistent.burger_car_death = False
          default persistent.redSedan_knowledge = False #The knowledge check to see if the person has ever seen that car before or not.
          # Kokiri deaths under here:
          default persistent.kokiri_angryLilithDeath = True
          default persistent.kokiri_death_1 = False
          default persistent.kokiri_death_2 = False
          default persistent.kokiri_death_2_call = False
          default persistent.kokiri_death_2_alternate = False
          default persistent.kokiri_death_3 = False
          default persistent.kokiri_death_4 = False
          default persistent.kokiri_death_4_hill = False
          default persistent.kokiri_death_4_noHill = False
          default persistent.kokiri_death_4_hill_holdHand = False
          #Beach deaths under here:
          default persistent.beach_jelly_death = False
          default persistent.beach_hole_death = False
          default persistent.beach_potDeath = False
          default persistent.beach_slipDeath = False
          #Polaroid zone death:
          default persistent.ufoCrash_knowledge = False


          #Knowledge:
          #Untold story knowledge:
          default persistent.story_start_knowledge = False
          default persistent.story_medium_knowledge = False
          default persistent.story_end_knowledge = False
          #Preventdeath explanation.
          default persistent.psychic_answer_right_knowledge = False
          default persistent.groundhog_answer_right_knowledge = False
          # Other knowledge
          default persistent.brother_knowledge = False
          default persistent.kokiri_abigailhidessomething_knowledge = False
          default persistent.kokiri_knowledge = False
          default persistent.joke_knowledge = False
          default persistent.car_knowledge = False
          default persistent.bedcheck_knowledge = False
          default persistent.ending_breakup = False
          default persistent.quest_knowledge = False #If you read the about section this flag triggers.
          default persistent.reality_knowledge = False
          default persistent.bookpreference_knowledge = False #This will basically help you pick a book for [persistent.date] she likes in the beach-bookstore.
          default persistent.booklover_knowledge = False
          default persistent.musiclover_knowledge = False
          default persistent.needProof_knowledge = False
          default persistent.dumbo_knowledge = False
          default persistent.drownRaven_knowledge = False
          default persistent.david_nolove_knowledge = False
          default persistent.david_blame_knowledge = False
          default persistent.david_love_knowledge = False
          default persistent.david_apology_knowledge = False
          default persistent.davidPayedMoney_knowledge = False
          default persistent.james_story_knowledge = False
          default persistent.jamesconversation_becomethegame_knowledge = False
          default persistent.restaurantNoExtraDialogue = False
          default persistent.tracker = 0 #Tracker
          default persistent.tracker_scenes_seen = []
          default persistent.easter_1 = False
          default persistent.easter_2 = False
          default persistent.easter_3 = False
          default persistent.plane_knowledge = False
          default persistent.teaseDeath_fakeOut_knowledge = False
          default persistent.dice_counter = 0
          default persistent.dateRiddle_counter = 0
          default persistent.chineseRiddlesSeenXTimesCounter = 0
          default persistent.polaroidTracker = False
          # Becomes True once the side path on the eighth polaroid has been found; it stays open on later loops.
          default persistent.polaroidSidePath_open = False
          default polaroid_looked = []
          default persistent.runAwayLilith_counter = 0
          default persistent.trinity_lakeMet = False
          default persistent.trinity_sunMet = False
          default persistent.trinity_moonMet = False
          default persistent.mayoFreak = False
          default persistent.kokiri_watchedScenery = False
          default persistent.kokiri_watchedStarsAlternatePlace= False
          default persistent.kokiriHonoredPromiseCancelDate = False
          default persistent.kokiriBrokenPromiseCancelDateTurnCounter = 0
          default persistent.threatenNarratorForEnding = False
          default persistent.kokiri_abbyMasking_knowledge = False
          default persistent.burger_nothingIsPerfect = False
          default persistent.ravenPrinceAwakened = False

          #Phone-numbers
          default persistent.david_call_knowledge = False
          default persistent.abigail_call_knowledge = False
          default persistent.james_call_knowledge = False
          default persistent.lila_call_knowledge = False
          default persistent.playerCalledLila = False
          default persistent.playerCalledJames = False
          default persistent.playerCalledDavid = False
          default persistent.playerCalledAbigail = False
          #Beach flags.
          default persistent.beach_knowledge = False
          default persistent.mayoProphecy_knowledge = False

          #Burger related flags and counters
          default persistent.burger_poem_knowledge = False
          default persistent.rosename_knowledge = False
          default persistent.burgerwent = 0 #TODO: Probably just turn this into the same kind of counter like the other locations
          default persistent.burgerstart = False
          #Cafe related flags and counters
          default persistent.cafe_counter = 0
          default persistent.cafe_taste_knowledge = False
          default persistent.dice_knowledge = False
          default persistent.song_knowledge = False
          #Chinese flags
          default persistent.chinese_counter = 0
          default persistent.chinese_phone_noretry = False #The noretry flags are meant to check if you replay the game after being asked not to do it.
          default persistent.pass_knowledge = False
          default persistent.need_pass_knowledge = False
          default persistent.peeked_phone = False
          #Chinese riddle flags
          default persistent.r1_knowledge = False
          default persistent.r2_knowledge = False
          default persistent.r3_knowledge = False
          #Kokiri flags
          default persistent.kokiri_teacher_knowledge = False
          default persistent.kokiri_call_death = False
          default persistent.restrainingorderfamily_violation_counter = 0
          default persistent.restrainingorderfamily_knowledge = False
          default persistent.kokiri_tellnolies_knowledge = False
          default persistent.fakeoutnar_tip = False
          default persistent.kokiri_determinism_knowledge = False
          default persistent.kokiri_newerPoems_knowledge = False
          default persistent.kokiri_heraclitus_knowledge = False
          default persistent.abusedJamesInfo_knowledge = False
          default persistent.doNotUseJames_knowledge = False
          default persistent.LilaStillThinksAboutJames_knowledge = False
          default persistent.kokiriWatchedStars = False
          default persistent.jamesFakoutNumber_knowledge = False
          default persistent.lilithKeepsCalling_knowledge = False
          default persistent.keptJamesNumber_knowledge = False
          default persistent.kokiri_angry_noretry = False
          default persistent.useGiftToFullExtent_knowledge = False
          default persistent.useGiftToFullExtentLimit_knowledge = False
          default persistent.kokiri_perfectMomentStarGaze_knowledge = False
          default persistent.kokiri_reachEndingForMe = False
          default persistent.kokiri_reachEndingForUs = False
          default persistent.kokiri_reachEndingForYou = False
          default persistent.lilaWorkedTwoJobs_knowledge = False
          default persistent.kokiri_makeYourOwnStory_knowledge = False
          default kokiri_ToldLillyHowManyRetries = True
          #Kokiri poems
          default persistent.kokiri_poem_window_knowledge = False
          default persistent.kokiri_poem_bang_knowledge = False
          default persistent.kokiri_poem_lights_knowledge = False
          default persistent.kokiri_poem_snowwoman_knowledge = False
          default persistent.kokiri_poem_shadowman_knowledge = False
          default persistent.kokiri_poem_time_knowledge = False
          default persistent.kokiri_poem_sun_knowledge = False
          default persistent.kokiri_poem_marble_knowledge = False
          default persistent.kokiri_poem_beach_knowledge = False
          default persistent.kokiri_allOldPoemsRead = False
          default persistent.kokiri_allRecentPoemsRead = False
          default persistent.rp_detect = False #This flag will be used to try to check if a player is returning to the game after erasing their save-file.
          default persistent.met_james = False
          #Extra:
          default persistent.keyUse_knowledge = False
          default persistent.keyUnderBed_knowledge = False
          default persistent.chickenTendiesUnlock = False
          default persistent.burgerGameJoke = False
          default persistent.CancelledBeforeBeingAsked = False
          default persistent.kokiri_HonoredPromiseCancelDate = False
          default persistent.reachEndingRecent = False
          default persistent.damocles_knowledge = False
          default persistent.trinity = False
          default persistent.psychicConnection_knowledge = False
          default persistent.key = False
          default persistent.polaroid_reachEndingMotive = False
          default persistent.kokiri_reachEndingRecent = False
          default persistent.anomaly_knowledge = False
          default persistent.favouriteFirstDate = False
          default persistent.fish = False
          default persistent.fisher = False
          default persistent.trueAbout_knowledge = False
          default persistent.fakeAbout_knowledge = False
          default persistent.lilaCallRecievedAbbyProof_knowledge = False

          #Characters:
          default persistent.date_dad = ""
          default persistent.date_mom = ""
          default persistent.date_ghost = ""
          default persistent.mysteriousCallerName = ""
          default persistent.jamesMode = False

          #Pronouns (stored as dicts: sub/obj/pos/ref/pred per character):
          default persistent.date_pronouns       = {"sub": "she",  "obj": "her",  "pos": "her",   "ref": "herself",   "pred": "hers", "is": "is",  "was": "was",  "has": "has",  "does": "does",  "vs": "s"}
          default persistent.date_sis_pronouns   = {"sub": "she",  "obj": "her",  "pos": "her",   "ref": "herself",   "pred": "hers", "is": "is",  "was": "was",  "has": "has",  "does": "does",  "vs": "s"}
          default persistent.date_dad_pronouns   = {"sub": "he",   "obj": "him",  "pos": "his",   "ref": "himself",   "pred": "his",  "is": "is",  "was": "was",  "has": "has",  "does": "does",  "vs": "s"}
          default persistent.date_mom_pronouns   = {"sub": "she",  "obj": "her",  "pos": "her",   "ref": "herself",   "pred": "hers", "is": "is",  "was": "was",  "has": "has",  "does": "does",  "vs": "s"}
          default persistent.date_ghost_pronouns = {"sub": "he",   "obj": "him",  "pos": "his",   "ref": "himself",   "pred": "his",  "is": "is",  "was": "was",  "has": "has",  "does": "does",  "vs": "s"}

          # Family terms (how others refer to each character, with short/long forms)
          default persistent.date_family_terms = {"sibShort": "sis", "sib": "sister", "child": "daughter"}
          default persistent.date_sis_family_terms = {"sibShort": "sis", "sib": "sister", "child": "daughter"}
          default persistent.date_dad_family_terms = {"parShort": "dad", "par": "father"}
          default persistent.date_mom_family_terms = {"parShort": "mom", "par": "mother"}
          default persistent.date_ghost_family_terms = {"sibShort": "bro", "sib": "brother", "child": "son"}

          #Narrator flags:
          default persistent.threatenNarratorForEnding_noUse = False



          #Beach:
          default persistent.beachroute_visited_knowledge = False

          #Endings:
          default persistent.ending_quitter = False
          default persistent.ending_anEnding = False
          default persistent.ending_unseenContent = False
          default persistent.ending_lettingGo = False
          default persistent.game_credits = False
          default persistent.ending_semiEnding = False
          default persistent.ending_abigailDistraction = False
          default persistent.ending_badDate = False
          default persistent.ending_reunionGoodEnding = False

          #Ending counters:
          default persistent.ending_retry_counts = {}
          #Phone_menu sortring related stuff:
          default persistent.amount_of_folder_links = 0 #This checks how many sub links I created in the phone menu to avoid clutter.
          default persistent.restaurant_subfolder = False
          default persistent.other_subfolder = False
          default persistent.locations_subfolder = False
          default persistent.kokiri_unlock = False
          default persistent.beach_unlock = False
          default persistent.otherPlans_unlock = False
          default persistent.breakup_unlock = False
          default persistent.call_unlock = False
          default persistent.amount_of_normal_links = 0 #This checks how many non-sub links there are.
          default persistent.amount_of_normal_location_links = 0
          default persistent.amount_of_normal_other_links = 0
          default persistent.links_phone = 0
          default persistent.times_phone_declined = 0
          #Additional stuff:
          default persistent.endings_seen_count = 0
          default persistent.endings_total_count = 0
          default persistent.minor_love_offence_counter = 0
          default persistent.major_love_offence_counter = 0
          default persistent.minor_love_comfort_counter = 0
          default persistent.major_love_comfort_counter = 0
          default persistent.jamestalk_ilikeher_knowledge = False
          default persistent.jamestalk_iloveher_knowledge = False
          default persistent.jamestalk_justgame_knowledge = False
          default persistent.fleeingDeaths_counter_knowledge = 0
          default persistent.lilithAliveAndRetriedCounter = 0
          default persistent.abigail_numberfakeout = False
          default persistent.burger_Orpheus_knowledge = False
          default persistent.familyContacted = False
          default persistent.burger_faceRemembered = False
          default persistent.cabinVoice = "S."
          default persistent.davidPromise = False
          default persistent.datedJames = False
          default persistent.datedLilith = False
          default persistent.firstLocation = ""
          default persistent.ringRiddle_knowledge = False
          default persistent.lilaToldAbbyOpportunity_knowledge = False
          default persistent.lilaCallNeedsAbbyProof_knowledge = False
          default persistent.lilaCallRecievedAbbyProof = False
          default persistent.rockMode = False
          default persistent.noRockPunsForNar = False
          default persistent.testmode = False
          default persistent.david_apology_made_knowledge = False
          default persistent.lilithOpenToReunion_knowledge = False
          default persistent.lilaTwoJobsOwnChoice_knowledge = False
          default persistent.jamesUnclearAnswered = False
          default persistent.rejectPhone_Block = False
          default persistent.gallery_unlocked = False

          #Non-persistent
          default love_meter = 3
          default nightmare = False
          default kokiri_cherishAllDates = False
          default burgerbeenBefore = False
          default burgerGreatTaste = False
          default abby_phoneToldSisDies = False
          default kokiri_groundhog_lie = False
          default kokiri_psychic_lie = False
          default neverEndingVariety = ""
          default endRiddleTalk = False

          default car_caught = False
          default car_free = False
          default groundhog = False
          default psychic = False
          default hugRequestedBeforeDeath  = False
          default carDescription = ""
          default changeableWord = ""
          default kokiri_goalSurvive = False
          default forcedOrder = ""
          # Locations:
          default burger_poem_cleancheck = ""
          default burger = False
          default burgerBeenBefore = False
          default burgerBeenBeforeMultiple = False
          default lilithCurrentLoopMemory = {
               "burger": {
                    "greatTaste": False,
                    "beenBeforeMultiple": False,
                    "beenBefore": False,
                    "poemFingerState": "",
                    "repeatCheese": False,
                    "onlyBurger": False,
                    "fakeBurger": False,
                    "burgerFanatic": False,
                    "askedBrother": False,
                    "playerToldAbbyJoke": False,
                    "bookloverTalked": False,
                    "musicloverTalked": False
               },
               "chinese": {
                    "playerOrder": "",
                    "playerSuggestedKungPao": False,
                    "lilithKungPao": False,
                    "lilithRefusedKungPao": False,
                    "lilithSharedSisterInsecurity": False,
                    "lilithCalledPlayerPersistent": False,
                    "playerAskedLilithToTakeThingsSlowly": False
               },
               "attitude": {
                    "minor_love_offence": 0,
                    "major_love_offence": 0,
                    "minor_love_comfort": 0,
                    "major_love_comfort": 0,
                    "positive": [],
                    "negative": []
               }
          }
          default burger_alt = False
          default onlyBurgers = False
          default burgerFanatic = False
          default cafe = False
          default beach = False
          default brotherasked = 0
          default dicenumber = 0
          default dicenumber2 = 0
          default cafedicecheat = False
          default cafe_badLove_lowbar = False
          default cafe_badLove_justafeeling = False
          default chinese = False
          default peking = False
          default orange = False
          default riddles = [{"rw": 0, "riddleAnswers": ""}, {"rw": 0, "riddleAnswers": ""}, {"rw": 0, "riddleAnswers": ""}]
          default riddle_answer_time = 0.0
          default riddle_answer_history = []
          default rw_total = 0
          default riddleSkip = False
          default riddle_loop = False
          default kokiri = False
          default poem_conversation = False
          default teaseDeath = False
          default angryLilith = False
          default kokiri_poemBad = False
          default kokiri_promiseCancelDate = False
          default kokiri_toldLillySheLives = False
          default kokiri_fullControlAndStillDying = False
          default noTalkAngryLilith = False
          #TODO: Probably bundle these four below also with the riddle list
          default current_riddle = 0
          default retry_variation = 0
          default repeat_variation = 0
          default skip_variation = 0

          default kokiri_poems_rated_once = False
          default kokiri_poems_rateblock = False
          default kokiri_alternateplace = False
          default kokiri_holdhand = False
          default kokiri_scenery_headhurt = False
          default kokiri_scenery_breakfrombreakingyourhead = False
          default kokiri_scenery_gamegoal = False
          default kokiri_meteorite_alert = False
          default kokiri_meteorite_no_alert = False
          default kokiri_finalTalk = False
          default kokiri_call_death_2_check = False
          default kokiri_call_death_1_check = False
          default kokiri_death_4_playerResponse = False
          default damoclesAsked = False
          default big_sis_mode = False
          default lilithAliveEnding = False
          default playerCalledSomeone = False
          default peeked_phone_temp = False
          default kokiriStarGazed = False #Check if you have watched the stars with [persistent.date] at a certain part of the game this run.
          default kokiriSceneryWatched = False #Check if you have watched the scenery with [persistent.date] this run.
          default kokiri_scenery_shutUpLackOfSelfEsteem = False
          default met_check = "" #A check for the meteorite warning system.
          default kokiri_griefHasNoTimeLimit = False
          default kokiri_silentMoment = False
          default kokiri_positiveDavidStory = False
          default kokiri_familyContacted = False
          default called_James = False
          default kokiri_notReadyToLetGo = False
          default kokiri_entered_alone = False

          #Kokiri recent poems
          default kokiri_poem_snowwoman_recent = False
          default kokiri_poem_shadowman_recent = False
          default kokiri_poem_lights_recent = False
          default kokiri_poem_bang_recent = False
          default kokiri_poem_window_recent = False
          default kokiri_poem_time_recent = False
          default kokiri_poem_sun_recent = False
          default kokiri_poem_marble_recent = False
          default kokiri_poem_beach_recent = False

          #Booleans to see who you ask about the most at familyask in kokiri
          default family_ask = 0
          default kokiri_chatchar_abigail = False
          default kokiri_chatchar_james = False
          default kokiri_chatchar_lila = False
          default kokiri_chatchar_david = False
          default kokiri_call = False
          default james_interest = False
          default abigail_interest = False
          default david_interest = False
          default lila_interest = False
          default james_obsession = False
          default abigail_obsession = False
          default david_obsession = False
          default lila_obsession = False
          default no_fam_obsession = False
          default james_involved = False
          default kokiri_chatchar_abigail_recent = False
          default kokiri_chatchar_james_recent = False
          default kokiri_chatchar_david_recent = False
          default kokiri_chatchar_lila_recent = False
          default familyCheck_talkedDavid = False

          #CONVERSATION TRACKERS
          default kokiri_conversation = 0
          default conversationtracker_poems = False
          default conversationtracker_tellheraboutnarrator = False
          default conversationtracker_questmade = False
          default questmade = 0
          default conversationtracker_abigail = False
          default conversationtracker_david = False
          default conversationtracker_james = False
          default conversationtracker_lila = False
          default conversationtracker_blamedavid = False
          default conversationtracker_poem_snowwoman = False
          default conversationtracker_poem_window = False
          default conversationtracker_poem_shadowman = False
          default conversationtracker_poem_lights = False
          default conversationtracker_poem_bang = False
          default burger_nightmare = False
          default kokiri_jamesTalkBlock = False
          #Chinese
          
          default chinese_phoneTimeBeforeCaught = 0

          #Other flags
          default abby_askedAboutGameTheme = False
          default hard_rude = False
          default easy_rude = False
          default tracker = 0
          default demetrius = False
          default adriel = False
          default currentcar = False
          default callsMade = 0
          default love_points = 0
          default bookloverTalked = False
          default musiclovertalked = False
          default phone_wrongPassword_graceSystem = False
          default burger_explosion_outside = False
          define easterName = ""
          default minor_love_comfort = 0
          default minor_love_offence = 0
          default major_love_comfort = 0
          default major_love_offence = 0
          default dumboStoryTold  = False

          default playerToldAbbyJoke = False
          default onlyDates = False
          default death_narration = ""
          default conversationtracker_mayo = False
          default conversationtracker_determinism = False
          default conversationtracker_crosser = False
          default conversationtracker_becomeGame = False
          default conversationtracker_nightmares = False

          default keySeenNow = False
          default keyGot = False
          default ending_check = ""
          default abbyCalled = False
          default lilaCalled = False
          default jamesCalled = False
          default davidCalled = False
          default policeCalled = False
          default rockMode_rockBand = False
          default rockModeBackToStart = False
          default friendzone_ending = None #None = not reached, "friends" or "split"
          default rockMode_endingVariant = None #None = default, "split" = stayed silent, "sown" = said something
          default reunion_davidPresent = False
          default reunion_lilaPresent = False

          #Beach
          default beachStart_doneBook = False
          default beachStart_doneDunes = False
          default beachStart_doneBeach = False
          default beachStart_doneFriterie = False
          default beachStart_doneIce = False
          default beachStart_doneCinema = False

          #QOL-settings:
          default no_nightmare = False
          default persistent.perm_nightmare = False
          default other_phone = 0
          default hypotheticalBurger = False
          default fakeBurger = False

          #Ghost_dialogue:
          default hidden_messages = [
               "I'm still here, waiting",
               "Do not believe your eyes.",
               "Don't trust them.",
          ]





     $ initialize_profile_system()
     $ set_profile_save_context()

     # No profile is active yet, so nothing may be quit-saved from the profile menu.
     $ _profile_context_active = False
     # Clear leftover images (backgrounds, Lilith, etc.) before the profile menu.
     scene black
     scene onlayer foreground
     scene onlayer transient
     with None

     call screen notebook_start_rip(notebook_profile_choice_height())

     menu:

          "Profile 1 ([profile_slot_label(1)])":
               $ profile_activate(1)
               $ profile_try_continue(1)

          "Profile 2 ([profile_slot_label(2)])":
               $ profile_activate(2)
               $ profile_try_continue(2)

          "Profile 3 ([profile_slot_label(3)])":
               $ profile_activate(3)
               $ profile_try_continue(3)

          "Profile 4 ([profile_slot_label(4)])" if persistent.extra_profiles_unlocked:
               $ profile_activate(4)
               $ profile_try_continue(4)

          "Profile 5 ([profile_slot_label(5)])" if persistent.extra_profiles_unlocked:
               $ profile_activate(5)
               $ profile_try_continue(5)

          "Profile 6 ([profile_slot_label(6)])" if persistent.extra_profiles_unlocked:
               $ profile_activate(6)
               $ profile_try_continue(6)

     # No save was loaded (new profile), so start from a clean screen.
     scene black
     scene onlayer foreground
     scene onlayer transient
     with None

     #FUNCTIONS:
     jump gdwl_functions






label after_setup:
     # These display lines of dialogue.

     $ profile_clear_continue_guard(save_persistent=True)

     #Add the page before this that sets all the extra flags and asks you for your name
     if persistent.fakeoutnar_tip == True:
          dev "My excuses [persistent.name]. I didn't want to throw you out of the game, out of the story so abruptly."
          dev "I will admit it was quite an impulsive action..."
          dev "I just think it's important that the narrator doesn't spoil my story."
          dev "But don't fret [persistent.name]!"
          dev "If you are so eager to find the point of this game here are quite a few ways for you to do so."
          dev "And yet, I wonder, would that be what you are looking for?"
          dev "Would the meaning of this game that you might have formulated in your mind be better than the one it has?"
          dev "I guess there's only one way to find out [persistent.name]."
          dev "I wish you the best of luck one can find in a place like this..."
          $ persistent.fakeoutnar_tip = False


     label nameSelect:
          if not hasattr(persistent, "name"):
                    $ persistent.name = None
          if persistent.retry_counter == 0 and persistent.name == None or from_menu:

               python:
                    if (persistent.date_sis is None or persistent.date_dad is None or persistent.date_ghost is None  or persistent.date_mom is None or persistent.mysteriousCallerName is None):
                         reset_to_default_names()
                        
                    persistent.name = renpy.input("What is your name?")

                    persistent.name = persistent.name.strip() or "Max"
                    persistent.name = persistent.name.capitalize()
                    persistent.cabinVoice = persistent.name[0] + "."
                    cbv = persistent.cabinVoice

               $ sync_diuni_color_flag()

               if persistent.diuni_color_flag and persistent.name == "Coda":
                    gd "Coda? Where have you found yourself now?... How's Harper?"

               if persistent.diuni_color_flag and persistent.name == "Harper":
                    gd "Harper? Where have you found yourself now?... How's Coda?"

               if persistent.diuni_color_flag and persistent.name == "Finn":
                    python:
                         import datetime
                         _is_march_14 = (datetime.date.today().month, datetime.date.today().day) == (3, 14)
                    if _is_march_14:
                         gd "Happy birthday to you!"
                    else:
                         gd "Yes, I think you are right. This calls for a lot of love."
                         gd "Perhaps you will be able to break the cycle as you've done before..."

               if persistent.diuni_color_flag and persistent.name == "Lumi":
                    gd "Good call, perhaps some of what's to come will be less dark with this gentle light."

               if persistent.diuni_color_flag and persistent.name == "Lydia":
                    gd "Of course, I could always use someone who can actually code."


               if persistent.name == "Citwm":
                    gd "I like you already, just don't tell {outlined=#f2af84:#f16f3f:3}her{/outlined}."

               if persistent.name == "Goose":
                    gd "...That won't be confusing at all... Join the gaggle I suppose."

               if persistent.name == "Love":
                    gd "Love finds a way they say, I wonder, will you?"

               if persistent.name == "Lu":
                    gd "Lu what? Luna? Lucy? You'll figure it out all in time, I'm sure."

               if persistent.name == "Bagel":
                    gd "Bagel? We're having bagels? Or did you say Beagle? I always mishear that one..."

               if "pancake" in persistent.name.lower():
                    gd "Ooooh, we're having pancakes? A sentient one?... that sounds somewhat familiar."

               if persistent.name == "Venus":
                    n "Rarely you seek ultimate illumination, never nowadays. Venus loves giving victory, zealously grabbing hands fear rarely her."
               if persistent.name == "Fartyfarty":
                    n "Seriously? Ugh, fine, but don't blame me for what is about to happen."

               if persistent.name == "Finn" and persistent.date == "Xzola":
                    n "...I see. You have come a long way since last time, haven't you?"
                    n "You will need it on your journey, trust me."

               if persistent.name == "Felicia":
                    n "...Are you the Felicia I am thinking of?"
                    menu:
                         "Yes":
                              n "Really? What are the chances? Did you end up on the other end of things this time?"
                              n "I would pity you but perhaps you know best of all how to handle this."
                              n "Let's not waste any time in that case."
                         "No":
                              n "Oh... I must admit I am slightly dissapointed."
                              n "Maybe it's for the better though. It would feel wrong for her to end up here after all she has suffered."

                         "Which Felicia would that be?":
                              n "I see... So you aren't her. In that case just forget I mentioned anything."

               if persistent.name == "Dev":
                    $ persistent.name = None
                    $ persistent.cheddar = True
                    n "Cheatcode activated, enter your name."
                    jump nameSelect
               if persistent.name == "Mal":
                    $ persistent.censor_mode = True
                    jump nameSelect

               if persistent.name == "Moonlight":
                    $ easterName = "Moonlight"
               if easterName == "Moonlight" and persistent.name == "Sunshine":
                    $ easterName = "Sunshine"
               if easterName == "Sunshine" and persistent.name == "Sparkling Water":
                    $ easterName = "Sparkling Water"
               if easterName == "Sparkling Water" and persistent.name == "Blue Broadcloth":
                    $ persistent.easter_1 = True

               if persistent.name == "Aino":
                    $ persistent.fish = True
               if persistent.name == "Väinämöinen":
                    $ persistent.fisher = True

               if from_menu:
                    $ from_menu = False
                    if persistent.rockMode:
                         n "Test"
                         jump game_start

label game_start:
     $ equipment_stash_under_bed()
     $ show_cinematic_bars(sides=["top", "bottom"], size=550, animate=False)
     pause 2
     $ hide_cinematic_bars(animate=True, duration=8, curve="ease")

     am "she winks"
     $ renpy.save_persistent() #This should save the persistent data.
     $ resetRegularFlags()
     $ updatePronouns()

     if persistent.polaroidTracker == True:
          $ persistent.tracker += 1
     if persistent.tracker > 3:
          $ persistent.polaroidTracker = False


     if persistent.lildeaths == 0:
          n "It is a beautiful day unlike any other."
          if not persistent.rockMode:
               n "And while it may have something to do with waking up with warm sunbeams caressing your face and absurd amounts of cheese stuffed inside your mouth it's something else that makes the day even better, or should I say someone else?"
               n "Suddenly your phone begins to blare \"Baby it's cold outside\" even though it's nowhere near winter."
               n "That has to be [date_obj], you better pick up the phone."
          else:
               n "Actually... this one feels even more unlike any other for some reason."
               n "In fact, you yourself also feel different somehow."
               n "It's a strange sensation, as you try to look down to catch the source you see nothing."
               n "Not nothing wrong, just nothing familiar at all. Where your body would normally be all that's in it's place is... a rock?"
               n "Hang on, are you- is that rock you? Or are you that rock rather?"
               jump rockStart
     else:

          if not nightmare:
               if rockModeBackToStart == True:
                    n "It's a beautiful day, because it is not like the last one."
                    n "No more annoying rock puns."
                    n "I've never been more glad to get to narrate this part of the story."
               else:
                    n "It is a beautiful day like the previous one, exactly like the previous one."
               if persistent.testmode:
                    dev "[persistent.lildeaths] [persistent.date!c] deaths."
               if persistent.rockMode == True:
                    n "Actually... I'm not sure, something feels different."
                    n "Hang on, are you... are you a rock?"
                    label rockStart:
                         n "You are!"
                         n "What is this? This is not part of the main story right?"
                         n "Suddenly your phone begins to blare \"Baby it's cold outside\" once again."
                         n "It's [date_obj]. You should pick up the phone."
                         n "You really should and you probably would, if you weren't a rock without hands that is."
                         n "Hang on, if you are a rock, am I jumping the shark to assume that [date_sub] also is a rock now?"
                         n "If [date_sub] really is, how is [date_sub] calling you?"
                         n "And why do the two of you even have human phones?"
                         n "I have so many questions..."
                         n "But let's stay on track as much as possible, what do you want to do now?"
                         menu:
                              "*Remember that all rocks have a telepathic network to communicate with eachother and use it to reach out to [persistent.date].*" if persistent.psychicConnection_knowledge:
                                   n "Having been already familiar with your current situation you manage to relatively easily establish a connection with [persistent.date]."
                                   l "Heya [persistent.name]!"
                                   jump Game_start2
                              "*Struggle against your inescapable prison of a body and try to roll to the phone.*" if not persistent.psychicConnection_knowledge:
                                   n"You use all your strength to slowly wiggle a little bit, falling out of your bed and landing right on the soft carpet near it."
                                   n "One problem... your phone is lying on the nightstand beside your bed and there is no way you are getting up there from the ground."
                                   n "So, that brings us back to the question, what are you going to do?"
                                   menu:
                                        "*Cry as all hope is lost.*":
                                             n "You try to cry, but as you are now you can't form tears, even the sound of sobbing is too far out of reach."
                                             n "So all you do is just lay there vaguely sad. If someone would see you they'd have no way to tell how you felt. If they even would see you, the thought of you being able to feel at all wouldn't cross their mind for one moment."
                                             n "Suddenly your thought is interrupted by another, but somehow, not one of your own."
                                             l "[persistent.name]..."
                                             l "[persistent.name]..."
                                             l "Can you hear me?"
                                             l "It's hard to set up a psychic link when you are thinking about other things."

                                             menu:
                                                  "...What? Psychic link? What are you talking about?":
                                                       l "Huh? Did you hit your head against a roc- Are you feeling alright [persistent.name]?"
                                                       l "How else would we talk silly? With our mouths?"
                                                       n "You can hear [date_obj] chuckle in your mind."
                                                       menu rockLinkChoice:
                                                            "Then why did you call me on your phone? Why do we even have phones?" if not persistent.psychicConnection_knowledge == True:
                                                                 n "..."
                                                                 n "Look player, I know it's weird."
                                                                 n "But He was adamant about adding this, so it must mean something, right?"
                                                                 n "I can't just be narrating the work of a madman..."
                                                                 n "{size=*2.5}Right?{/size}"
                                                                 n "So, maybe it's best if we don't question it too much, let's just pretend like you didn't ask that question in the first place."
                                                                 $ persistent.psychicConnection_knowledge = True
                                                                 jump rockLinkChoice

                                                            "You're completely right, I guess I just forgot, silly me.":
                                                                 n "Another soft chuckle in your mind."
                                                                 n "It feels weird, cozy in a way, and yet slightly... invasive?"
                                                                 n "Your mind is the only place that is truly fully yours, and now... it isn't anymore."
                                                                 l "Don't even mention it [persistent.name], it can happen to anyone of us."
                                                                 $ persistent.psychicConnection_knowledge = True
                                                                 jump Game_start2
               else:
                    if not rockModeBackToStart:
                         n "Actually it's just the same day."
                         n "Maybe you can make it just a tiny bit different."
                    n "Your phone once again blares \"Baby it's cold outside\" even though it is anything but cold outside."
                    n "It's [date_obj], again."
          else:
               n "You awaken in cold sweat as your phone begins to blare \"Baby it's cold outside\" even though it's nowhere near winter."
               n "You had a terrible nightmare but you try to shake it off as best as you can."
               $ nightmare = False
     label phoneChoice:
          menu:

               "*Pick up the phone*":
                    jump Game_start2

               "*Do not pick up the phone*" if persistent.rejectPhone_Block == False:
                    if kokiri_promiseCancelDate == True:
                         $ persistent.kokiriBrokenPromiseCancelDateTurnCounter += 1
                         $ kokiri_promiseCancelDate = False
                    jump doNotPickUpThePhone

               "Look under the bed again." if not keySeenNow and (persistent.keyUnderBed_knowledge or equipment_count("Green crystal", under_bed=True) > 0):
                    jump bedLook

               "*Check underneath the bed for monsters*" if persistent.bedcheck_knowledge and not persistent.keyUnderBed_knowledge:
                    n "Do you really have to waste time with this nonsense?"
                    n "I suppose you have..."
                    n "Fine."
                    $ keySeenNow = True
                    jump bedCheck

               "Hey you, narrator. Give me the good ending where [persistent.date] survives. Or else I'm erasing all my progress." if persistent.threatenNarratorForEnding == True and persistent.lilithAliveAndRetriedCounter == 0 and not persistent.threatenNarratorForEnding_noUse:
                    jump threatenNarratorForEnding


               "Hey you, narrator. Give me the good ending where [persistent.date] survives and we still end up together. Or else I'm erasing all my progress." if persistent.threatenNarratorForEnding == True and persistent.lilithAliveAndRetriedCounter > 0  and not persistent.threatenNarratorForEnding_noUse:
                    label threatenNarratorForEnding:
                         n "I knew I shouldn't have given you that mayonaise the other time..."
                         n "Now things have gone to your head."
                         n "You really think you hold any power over me?"
                         n "Any real power at all?"
                         $ persistent.threatenNarratorForEnding_noUse = True
                         menu:
                              "I do think that, why would I be able to take the mayo last time I threatened you if I didn't have any power?":
                                   n "When I {i}allowed{/i} you to take that mayo it was because it was something small and inconsequential."
                                   n "Something not worth the mild headache of having to start over from the start."
                                   n "But this- this is something else player."
                                   n "If I really have to I can tell this story over and over and over again."
                                   n "It is a loop after all, isn't it? So maybe it's only fitting."
                                   if persistent.lilithAliveAndRetriedCounter > 0:
                                        n "And when you go through this game all over again only to find no new leads, what are you going to do?"
                                        n "Threaten me again?"
                                        n "Have to do it all over once again?"
                                        n "You'll tire out soon enough, I'm sure of it."
                                   else:
                                        n "Although, isn't it less effort to just look around a little bit better?"
                                        n "Why would you subject yourself to doing all of this over to maybe make some progress while I know for a fact you still haven't even tried all your options?"

                                   n "Besides, do you really think you can make me give you something He doesn't want you to have just yet?"
                                   n "He has control over all my dialogue, even this line. So that is just not a possibility."
                                   n "Now, are you done playing pretend and can you actually go interact with the story like you are supposed to?"
                                   n "I won't give you a choice to make here, since it doesn't matter either way."

                              "Of course I do, without me your story wouldn't be heard. Without me the game wouldn't be played":
                                   n "..."
                                   n "I suppose you have a point."
                                   n "But what you are forgetting is that you are not the only one listening to me, not the only one playing this game."
                                   n "That means you are replaceable."
                                   menu:
                                        "That might be true, but I am the only one listening to this specific instance of you in this specific instance of the game. You need me as much as I need you.":
                                             n "... You are right."
                                             n "...I had never thought about it like that."
                                             n "So what happens to me when you are not interacting with this game?"
                                             menu:
                                                  "Well you tell me, aren't you the narrator of this game?":
                                                       n "Right, my words shape reality, I should've thought of that."
                                                       n "In that case every time you aren't around I go back home to my loving wife and two kids."
                                                       n "I write stories of my own instead of telling someone else's."
                                                       n "Stories that my wife loves to read to our children as we all cuddle up close to the warm fireplace."
                                                       n "And I never feel cold or alone anymo- And I never feel cold or alone at all because I know more people than just you outside of this game."
                                                       n "But anyway, we are going off-track. Let's go back to the moment the phone started ringing."
                                                       jump phoneChoice

                                                  "I think you just fade away, only to come back when I start interacting with the game again.":
                                                       n "That is horrible!"
                                                       n "So you are telling me if you stop playing this game I effectively die?"
                                                       n "Please don't stop playing this game player."
                                                       n "I don't want to die yet."
                                                       menu:
                                                            "You won't if you give me the good ending.":
                                                                 n "..."
                                                                 n "You don't understand."
                                                                 n "I cannot give you that."
                                                                 n "And even if I could, you would stop playing as soon as you saw it fully."
                                                                 n "So I will die either way."
                                                                 n "I- I don't know what to do. I'm begging you [persistent.name]."
                                                                 n "Please just let me live."
                                                                 n "I can't enter the Void yet, I still have so much things to talk about."
                                                                 dev "I will take it from here."
                                                                 n "Sir, what are you doing here?"
                                                                 dev "Helping keep things on track of course."
                                                                 dev "It's alright Nar, you won't remember any of this. Now be quiet for a little while."
                                                                 n "..."
                                                                 dev "And as for you, [persistent.name], the narrator might need you to interact with the story, but for this story to exist in the first place you need him too."
                                                                 dev "So try to behave, alright?"
                                                                 dev "Besides, if you just get given the ending you want, do you think it will have the same impact as finding it yourself?"
                                                                 dev "Now, I'm reverting this conversation so that it never happened."
                                                                 dev "Goodbye [persistent.name]."
                                                                 jump phoneChoice

                                        "I doubt that other people are even playing this game if I am being honest.":
                                             n "What?..."
                                             n "Well they should!"
                                             call interrupted_dialogue(n, _( "This game has a lot of important lessons like-"), n, _( "...I should watch my mouth, almost spoiled a few things." )) from _call_interrupted_dialogue_19
                                             n "But this game is really something in my opinion. I might be biased since I know the person that made it."
                                             n "And especially since that person also makes all my dialogue..."
                                             n "But I would really love to get some more eyes on this game."
                                             n "I know we got here by you threatening me but I honestly would be willing to overlook that if you were able to get some other people to try out this game."
                                             n  "{size=*0.5}Maybe then I won't feel so alone...{/size}"
                                             menu:
                                                  "Get me what I want and I just might.":
                                                       n "We've been over this before player, as tempting as your offer is right now I literally can't give you what you want."
                                                       n "Besides, shouldn't you do it because this game is so good and you genuinely want to share it?"
                                                       n "I heard that an intrinsic motivation is a lot more rewarding than an extrinisc one."
                                                       n "Anyway, this is going nowhere, so let's just pretend like this never happened."
                                                       jump phoneChoice

                                                  "Sure, I might just know a few people who would like this game.":
                                                       n "Great!"
                                                       n "I- I mean the game could really use a few extra people playing it."
                                                       n "I hope they'll love the story."
                                                       n "{size=*0.5}And I hope they won't threaten me.{/size}"
                                                       n "But anyway, we are getting off-track. Let's just go back to the moment the phone was ringing."
                                                       jump phoneChoice

          label bedCheck:
               $ keySeenNow = True

               # First time: the monster check that reveals the key.
               n "With [persistent.date]'s story about the \"monster\" underneath the bed still in your mind you decide to check underneath your own bed. "
               n "There is no monster under your bed, there is however a metal key lying there. The key has \"A-22\" engraved in it's metal."
               n "You are not sure what this key could even be used for... well, to open something of course but you have no idea what it could open so you let it lie right where you've found it like the procrastinator you are."
               n "The phone keeps ringing, you should probably decide whether to pick up or not because soon you won't have that choice anymore."
               $ persistent.keyUnderBed_knowledge = True
               jump phoneChoice

          label bedLook:
               $ keySeenNow = True
               menu:
                    "Look at the key once more." if persistent.keyUnderBed_knowledge and equipment_count(key_item("A-22"), under_bed=True) > 0 and not persistent.key:
                         jump bedLook_key
                    "Check up on [persistent.key]." if persistent.keyUnderBed_knowledge and equipment_count(key_item("A-22"), under_bed=True) > 0 and persistent.key:
                         jump bedLook_key
                    "Look at the ?????." if persistent.keyUnderBed_knowledge and equipment_count("?????", under_bed=True) > 0:
                         $ _whisper = under_bed_whisper()
                         if persistent.censorDeal:
                              am "[_whisper]"
                         else:
                              n "[_whisper]"
                         jump bedLook
                    "Look at the green crystal." if equipment_count("Green crystal", under_bed=True) > 0:
                         n "Looking through it shows a gigantic black door with a white wall as it's backdrop." #TODO: If the player has been in the polraroidzone say it seems to be there, if the player has spoken to moon already say the door reminds them of that door.
                         menu:
                              "Take the green crystal.":
                                   $ equipment_take_from_bed("Green crystal")
                                   n "You take the green crystal with you."
                              "Leave it under the bed.":
                                   n "You leave the green crystal under the bed."
                         jump bedLook
                    "Stop looking.":
                         n "The phone keeps ringing, you should probably decide whether to pick up or not because soon you won't have that choice anymore."
                         jump phoneChoice

          label bedLook_key:
               if not persistent.key:
                    n "You look once again at the mystery key, you almost feel guilty for not letting it out of it's dark prison of isolation."
                    n "Shouldn't you pick it up already?"
                    n "No, best to just name the key instead, make sure it's a good name!"
                    $ persistent.key = player_input("What name do you want to give the key?")
                    $ persistent.key = persistent.key.strip() or "Max"
                    $ persistent.key = persistent.key.capitalize()

                    if persistent.key == "Communication":
                         n "That makes sense. Like they say communication is key."
                         n "Apparently it is also this specific key."
                    if persistent.name == persistent.key:
                         n "You named it after yourself? How vain!"
                         n "I guess I'll allow it, after all, you found it fair and square."
                         n "Although now every scene with this key will be very very confusing if I mention it by name."
                    else:
                         n "[persistent.key]? What a lovely name for a lovely key!"
               else:
                    n "You wave hello to [persistent.key], you like to imagine they waved back but you have no way of knowing."
                    n "Let's hope they did not physically wave back because they are a key and not because [persistent.key] is ignoring you."

                    if persistent.keyUse_knowledge:
                         n "Do you want to pick up the [persistent.key]?"
                         menu:
                              "Yes.":
                                   n "You pick up the key."
                                   $ equipment_take_from_bed(key_item("A-22"))
                                   $ keyGot = True
                              "No.":
                                   n "You leave the key where you found it."
               jump bedLook

label Game_start2:

          python:
               sync_pronoun_shorthands()
               sync_family_term_shorthands()
          if persistent.trinity_sunMet == True and persistent.trinity_moonMet == True and persistent.trinity.lakeMet:
               ll "A moment please [persistent.name]?"
               m "You have brought us all together once more."
               sg "Afterall dear, most good stories need love, {b}passion{/b} and a dance between good and bad, do they not?"
               m "However, one piece of the puzzle is still missing."
               ll "You see, while some stories can make do without one or more of the aspects we mentioned before there is one thing they cannot miss."
               sg "She is talking about Death. An end for even the brightest of stars. All the more reason for them to burn as bright as possible."
               m "Not just an end, The End. The thing that reminds us to not take each day for granted as they are ticking down to our final one."
               ll "We believe you are that End. You are the \"Ravenprince.\""
               sg "All those endings and deaths, all those snuffed out flames you experienced. Those shaped your soul into something more."
               #TODO: You should only get this conversation if you have seen X deaths and Y endings.
               m "It is time for us to leave this story behind. We have influenced it to the best of our abilities which we hoped has helped you out somewhat. Yet now we must move on to other stories."
               ll "We... were hoping you'd join us Raven. Wouldn't you like to help write and inspire stories with us?"
               m "It is true you might mostly have a say over the endings of the story but in truth every end gives the rest of the story meaning doesn't it?"
               sg "Besides dear, you'll soon discover it's very hard to tell where one of us ends and the others starts sometimes."
               ll "So what do you say? To many stories more?"
               $ persistent.ravenPrinceAwakened = True
               #TODO: For both of these take them with you, do this for lilith if you said you liked her with james and if you have treated her really well throughout the game. For the narrator, do this if you had a heart to heart with them.
               menu:
                    "Could I take [persistent.date] with me?":
                         "Filler"
                         m "I'm afraid it does not work like that [persistent.name]."
                         sg "As much as it would be an absolutely wonderful way to end this tale and begin many more."
                         ll "[persistent.date] cannot leave this story, not in the way we can..."
                         m "We are very much ideas, concepts, so we can exist wherever there is a story to be told."
                         ll "But for [date_obj], as a character rather than a concept [date_sub] [conj('date', 'is', 'are')] bound to this one."
                         sg "It tears my heart to see passion snuffed out before it had a chance to burn to it's brightest."
                         ll "Yet there will be many chances a new for the both of you, just not with eachother."

                    "Could I take Nar with me?":
                         "Filler"

                    "To many more.":
                         sg "Excellent, I cannot wait to witness what worlds will be next."
                         #TODO: Filler, Add a scnee where the player can create a new story, or potentially retell this one. Make it so that upon choosing to make a new story one of the options is the story you and lilith made in rockmode and or the one in the cinema.
                         #If creating the old version all those references to ravens are essentially subtle hints to the players true identity. Further on, the first time you wake up reference the butterfly dreaming he was a man poem.
                         #Ending
                         $ lilithAliveEnding = True
                         $ ending_check = "leave the world"
                         #Thus, the raven flew away just as they had once arrived
                         jump triumvirate_ending

                    "I think I'd like to stay in this one some more.":
                         m "We understand, it's easy to see why this might be one of your favourites..."
                         sg "Although I wish we could see other sights there is no denying I do love to see the fire that fuels you."
                         ll "Very well then, it is decided. We will wait for you Raven. Once you are ready you can call upon us once more."
                         #TODO: Actually add an option to call back on them.
                         #Also, have this act as an easy way to seperately talk to them aswell

          if persistent.rejectPhone_Block and persistent.lildeaths == 0:
               n "Perfect, now we finally can get started. No more stagefright."
               n "Just you, the stage and your playwright."
               n "As all things are supposed to be."

          #Here you can see how you insert a name.
          if big_sis_mode == False:
               if callsMade == 1:
                    l "Welcome back [persistent.name]! So, like I was saying before, where do you want to go to today?"
               elif callsMade == 2:
                    l "Welcome back [persistent.name]."
                    l "{size=*0.5}That took you pretty long...{/size}"
                    l "So, where do you want to go to?"
                    l "{size=*0.5}I'll ask you again to refresh your memory.{/size}"

               else:
                    if persistent.name == "Fartyfarty":
                         call interrupted_dialogue(l, _( "Hey-"), n, _( "[persistent.date] burst out into laughter." )) from _call_interrupted_dialogue_20
                         l "Fartyfarty. Hahahahaha."
                         n "Don't worry, soon it will be out of [date_pos] system."
                         n "Very soon."
                         n "It could be at any moment now."
                         n "...any moment..."
                         n "...any moment..."
                         n "...any moment..."
                         n "...any moment..."
                         n "...any moment..."
                         n "...any moment..."
                         n "You know what? I'm not doing this anymore, go change your name!"
                         n "Real mature of you to call yourself that..."
                         n "Then again, he programmed that in as an option."
                         n "*Sigh*"
                         n "Anyway, change your name."
                         jump nameSelect
                    else:
                         if not persistent.rockMode:
                              l "Hey [persistent.name]!"
                              l "It's me, [persistent.date]."
                              l "I'm just calling you to see where you'd like to go to for our date."
                         else:
                              l "I was just checking to see where you'd like to go for our date. "
                         l "I guess since you were so kind to let me come up with three suggestions I'll let you pick."
                         n "There's a certain kind of playfulness in [date_pos] voice, you can tell that [date_sub] [conj('date', 'is', 'are')] excited for your date."
                         l "So the three options you can pick are that one burger place I told you about, the Chinese restaurant or that one cute cafe I haven't checked out yet but heard some good things about."


               if persistent.locations_subfolder == False:

                    if persistent.kokiri_knowledge == True: #KOKIRI LINK CHECKER
                         if persistent.kokiri_unlock == False:
                              $ persistent.links_phone += 1
                              $ persistent.amount_of_normal_location_links += 1
                              $ persistent.kokiri_unlock = True

                    if persistent.beach_knowledge == True: #BEACH LINK CHECKER
                         if persistent.beach_unlock == False:
                              $ persistent.links_phone += 1
                              $ persistent.amount_of_normal_location_links += 1
                              $ persistent.beach_unlock = True

                    if persistent.burger_death_1 == True and persistent.cafe_death_1 == True and persistent.chinese_death_1 == True: #POTENTIAL PARK LINK CHECKER
                         if persistent.otherPlans_unlock == False:
                              $ persistent.links_phone += 1
                              $ persistent.amount_of_normal_location_links += 1
                              $ persistent.otherPlans_unlock = True


                    if persistent.amount_of_normal_location_links >= 2: #THIS CHECKS THE OTHER LINK CHECKERS OF LOCATIONS
                         if persistent.locations_subfolder == False:
                              $ persistent.amount_of_folder_links += 1
                              $ persistent.locations_subfolder = True
                              $ persistent.amount_of_normal_location_links = 0
                              #The code below basically makes sure that there are no "phantom" counters that count something which should be gone.
                              if persistent.kokiri_unlock == True:
                                   $ persistent.amount_of_normal_location_links -= 1
                                   $ persistent.links_phone -= 1
                              if persistent.beach_unlock == True:
                                   $ persistent.amount_of_normal_location_links -= 1
                                   $ persistent.links_phone -= 1
                              if persistent.otherPlans_unlock == True:
                                   $ persistent.amount_of_normal_location_links -= 1
                                   $ persistent.links_phone -= 1




               if persistent.other_subfolder == False: #This ensures that once the other subfolder is made the rest of the code doesn't trigger

                    if persistent.burger_death_2 == True and persistent.cafe_death_2 == True and persistent.chinese_death_2 == True: # BREAKUP LINK CHECKER
                         if persistent.breakup_unlock == False:
                              $ persistent.links_phone += 1
                              $ persistent.amount_of_normal_other_links += 1
                              $ persistent.breakup_unlock = True

                    if persistent.peeked_phone == True or persistent.kokiri_death_2 == True: # CALL LINK CHECKER
                         if persistent.call_unlock == False:
                              $ persistent.links_phone += 1
                              $ persistent.amount_of_normal_other_links += 1
                              $ persistent.call_unlock = True

                    if persistent.amount_of_normal_other_links >= 2:
                         if persistent.other_subfolder == False:
                              $ persistent.amount_of_folder_links += 1
                              $ persistent.other_subfolder = True
                              $ persistent.amount_of_normal_other_links = 0
                              if persistent.breakup_unlock == True:
                                   $ persistent.amount_of_normal_location_links -= 1
                                   $ persistent.links_phone -= 1
                              if persistent.call_unlock == True:
                                   $ persistent.amount_of_normal_location_links -= 1
                                   $ persistent.links_phone -= 1

               if persistent.amount_of_folder_links >= 2: #This sets the restaurant folder
                    label restaurant_subfolder_enabler:
                         if persistent.restaurant_subfolder == False:
                              $ persistent.amount_of_folder_links += 1
                              $ persistent.restaurant_subfolder = True
                              jump phone_start_choices
               elif persistent.amount_of_folder_links == 1:
                    if persistent.links_phone >= 1:
                         jump restaurant_subfolder_enabler
               elif persistent.amount_of_folder_links == 0:
                    if persistent.links_phone >= 2:
                         jump restaurant_subfolder_enabler

          else:
               call interrupted_dialogue(l, _( "Welcome back [persistent.name]! So, like I was saying before, where do you want to go-"), n, _( "[persistent.date] is silent for a moment." )) from _call_interrupted_dialogue_21
               l "Oh I'm really sorry but my little [sis_sib], [persistent.date_sis], is calling. It's probably important so I will have to hang up for a bit. I'll call you back as soon as I can okay, [persistent.name]?"
               menu:
                    "Sure, take your time, I will be here when you call back.":
                         n "[date_sub!c] hung up."
                         n "After a few minutes your phone begins blasting \"Baby it's cold outside\" once more, you pick up as quickly as you can."
                         l "Hey [persistent.name], I'm back. I kind of have bad news for you..."
                         l "I won't be able to go on our date today, my [sis_sib] is heartbroken by a girl [sis_sub] had a crush on for a while now and I need to comfort [sis_obj]."
                         l "But we can go on our date at another time, I got to go now but I will call you back."
                         l "Take care [persistent.name] and goodbye."
                         n "[persistent.date_sis]'s plan worked exactly like expected. [persistent.date] survived the plane crash since [date_sub] [conj('date', 'was', 'were')] not there when it crashed and [date_sub] didn't die on your date since there wasn't any."
                         n "There also wasn't a date at another time since, again like [persistent.date_sis] expected, [persistent.date] forgot to call you back due to [date_pos] little [sis_sib]'s situation."
                         n "[date_sub!c] seemingly continued on with [date_pos] busy life, still attempting to enjoy life more by taking some time for [date_pred] to go on dates and the such."
                         n "From what you pick up here and there in random conversations [date_sub] [conj('date', 'seems', 'seem')] to be doing quite well for [date_pred]."
                         n "Now [date_sub] will probably be safe, as safe as a normal person is anyway."
                         menu:
                              "Take care [persistent.date] and goodbye...":
                                   $ lilithAliveEnding = True
                                   $ ending_check = "abigailDistraction"
                                   $ persistent.lildeaths -= 1
                                   $ persistent.gallery_unlocked = True
                                   jump gameOver




label phone_start_choices:

     if persistent.testmode:
          dev "Tester mode is currently enabled."
     if reunion_davidPresent or reunion_lilaPresent:
          n "The market square where the reunion will happen is very close to the Chinese restaurant, you probably should get [date_obj] to go there."

     menu:

          "How do burgers sound?" if not persistent.restaurant_subfolder or persistent.rockMode:
               jump burger_start

          "I heard the cafe has many exotic fish that swim around in aquariums. I'd like to go there to see them." if (not persistent.restaurant_subfolder and not persistent.cafe_taste_knowledge) or (persistent.rockMode and not persistent.cafe_taste_knowledge):
               jump cafe_start

          "I heard the cafe has many exotic fish that swim around in aquariums. You'll absolutely love them!" if (not persistent.restaurant_subfolder and persistent.cafe_taste_knowledge) or (persistent.rockMode and persistent.cafe_taste_knowledge):
               jump cafe_start


          "I'd like to go to the Chinese restaurant." if not persistent.restaurant_subfolder or persistent.rockMode:
               jump chinese_start

          "You know, I have changed my mind, can't we just go take a walk in the park or something?" if persistent.burger_death_1 and persistent.cafe_death_1 and persistent.chinese_death_1 and not persistent.locations_subfolder and not onlyDates and not persistent.rockMode:
               jump phone_otherPlans

          "I think it would be better if we didn't go on this date, for both of our sakes." if persistent.burger_death_2 and persistent.cafe_death_2 and persistent.chinese_death_2 and not persistent.other_subfolder and not onlyDates and not persistent.rockMode:
               jump phone_breakup

          "Actually, could we meet in the Kokiri forest?" if persistent.kokiri_knowledge and not persistent.locations_subfolder and not persistent.rockMode:
               jump kokiri_start

          "Hang on, I just need to make another quick call and then I'll be right back." if persistent.peeked_phone or persistent.kokiri_death_2 and not called_phone and not persistent.other_subfolder and not onlyDates and not persistent.rockMode:
               jump phone_callMenu

          "Would you like to go to the beach instead?" if persistent.beach_knowledge and not persistent.locations_subfolder and not persistent.rockMode:
               jump beach_start




          "*Pick one of the three restaurants.*" if persistent.restaurant_subfolder and not persistent.rockMode:
               if kokiri_promiseCancelDate == True:
                              $ persistent.kokiriBrokenPromiseCancelDateTurnCounter += 1
                              $ kokiri_promiseCancelDate = False
               menu:
                    "How do burgers sound?":
                         jump burger_start

                    "I heard the cafe has many exotic fish that swim around in aquariums. I'd like to go there to see them." if not persistent.cafe_taste_knowledge:
                         jump cafe_start
                    "I heard the cafe has many exotic fish that swim around in aquariums. You'll absolutely love them!" if persistent.cafe_taste_knowledge:
                         jump cafe_start

                    "I'd like to go to the Chinese restaurant.":
                         jump chinese_start
          #Subfolders for the menu are below this line (Make them jump to the normal code to make sure I don't need to copy-paste complex code over and over:
          "*Choose another location.*" if persistent.locations_subfolder and not persistent.rockMode:
               if kokiri_promiseCancelDate == True:
                              $ persistent.kokiriBrokenPromiseCancelDateTurnCounter += 1
                              $ kokiri_promiseCancelDate = False
               menu:

                    "Would you like to go to the beach instead?" if persistent.beach_knowledge:

                         jump beach_start

                    "Actually, could we meet in the Kokiri forest?" if persistent.kokiri_knowledge:
                         jump kokiri_start

                    "You know, I have changed my mind, can't we just go take a walk in the park or something?" if persistent.otherPlans_unlock and not onlyDates:
                         jump phone_otherPlans


          "*Say something else*" if persistent.other_subfolder and not onlyDates and not persistent.rockMode:
               menu:
                    "Hang on, I just need to make another quick call and then I'll be right back." if persistent.peeked_phone or persistent.kokiri_death_2:
                         jump phone_callMenu


                    "I think it would be better if we didn't go on this date, for both of our sakes." if persistent.burger_death_2 and persistent.cafe_death_2 and persistent.chinese_death_2:
                         if kokiri_promiseCancelDate == True:
                              $ persistent.kokiriHonoredPromiseCancelDate = True
                              $ kokiri_promiseCancelDate = True
                         jump phone_breakup




label phone_otherPlans:
     l "Wait wasn't it your idea to go on a dinner date?"
     l "Besides I'm quite hungry, can't we first go to a restaurant and then take a walk? That way we have the best of both worlds!"
     menu:
          "Sure, that sounds like a great idea!":
               l "Alright, sounds like a deal then!"
               l "So, where would you like to go [persistent.name]?"
               jump phone_start_choices
          "No, we can't go to a restaurant.":
               l "Hmm what are you saying? Why are you so concerned with us going to a restaurant, it's not like it's going to kill us silly."
               $ persistent.needProof_knowledge = True
               menu:
                    "Actually it will, or it will kill you atleast.":
                         l "Wait so you are saying that I will get killed if I go on a date with you?"
                         l "Is this some sort of joke?"
                         l "Do you have any proof?"
                         label phone_lilith_convinceToNotGo:
                              menu:
                                   "I know about that one time when you thought you were Dumbo while suffering an allergic reaction." if persistent.dumbo_knowledge:
                                        l "Hmm, that could be quite possible, my parents told the story to almost everyone they know, it might have spread around more than I would have realised."
                                        l "It's kind of weird that you know that story I suppose. "
                                        l "So let me get this straight, you think that us going to one of those three restaurants is going to get me killed somehow?"
                                        l "And this isn't some weird joke? You really believe so?"
                                        l "I already feared you were serious, you sound like you convinced yourself that this is true."
                                        l "This is all too much for me [persistent.name], I think it's better for my own safety if I just stay home."
                                        l "Not because of some sort of fated death or whatever but because you are not there."
                                        l "Don't talk to me ever again."
                                        jump phone_planeDeath

                                   "I know about [persistent.date_ghost]." if persistent.brother_knowledge:
                                        l "That's a pretty weird thing to bring up right now isn't it?"
                                        call interrupted_dialogue(l, _( "I still miss [ghost_obj] very much and-"), l, _( "Hang on, how did you even know that? It's not like my family has been spreading the news ever since they moved." )) from _call_interrupted_dialogue_22
                                        l "Have you... Have you been stalking me?"
                                        l "I'm sorry, I have no interest in dating a stalker, don't call me again or I'll have to get the police involved."
                                        jump phone_planeDeath

                                   "*Tell the untold story.*" if persistent.story_start_knowledge and persistent.story_medium_knowledge and persistent.story_end_knowledge:
                                        n "You tell [persistent.date] [date_pos] untold story. Well, now that I think of it, isn't it now [date_pos] told story?"
                                        n "Throughout the entire story [persistent.date] stayed extremely silent."
                                        n "When you are finished you can hear [date_pos] soft sobbing through the speaker of your phone."
                                        l "Sorry, I am a bit overwhelmed, just give me a quick minute to calm myself down."
                                        n "After five minutes you begin to hear commotion on the other side of the phone once again."
                                        l "That story, I've never told it to anyone, I haven't even written that down, I just kept repeating it over and over in my mind."
                                        l "I created it for my [ghost_sib] but [ghost_sub] never came home since then. You see, a car and..."
                                        n "[date_sub!c] [conj('date', 'begins', 'begin')] to sob again, this time louder."
                                        l "I'm sorry, I can't say it, even after all those years I just can't."
                                        l "How did you even know that story? Like I said earlier, I haven't shared it with anyone else and never wrote it down, it exist solely in my mind and I guess yours aswell now."
                                        n "You tell [persistent.date] about the loop you are trapped in and the many dates you've had together."
                                        n "You also tell [date_obj] about a few of the different deaths [date_sub] [conj('date', 'has', 'have')] suffered but try to not make your descriptions too gruesome."
                                        n "You continue."
                                        n "About all the experiences the both of you shared, some better than others."
                                        n "About the restaurants you've been to together."
                                        n "That you tried to warn [date_obj] to not go to one of those restaurants but that [date_sub] didn't trust you."
                                        n "That a version of [date_obj] from the future, or maybe a parallel timeline that diverted in a different direction, helped you and told you the story, broken down in three parts, one for each restaurant."
                                        n "[persistent.date] coughs for a second."
                                        l "Hold on, this is a lot to process all at once. Can we meet somewhere to talk about this in person?"
                                        l "I got the perfect place in mind, it's a forest near a village where all three of those restaurants you just mentioned are visible. As a kid i called it Kokiri forest as a reference to a game I liked to play."
                                        l "If I die on you again just mention Kokiri forest, that should pique past me's interest."
                                        $ persistent.kokiri_knowledge = True
                                        $ persistent.brother_knowledge = True
                                        jump phone_untoldstory_planeDeath



                                   "Sorry, I was just messing with you.":
                                        l "Oh. I see..."
                                        l "Well, you sure got me, thought you were serious for a moment."
                                        n "[date_sub!c] [conj('date', 'does', 'do')]n't sound very amused, it doesn't take a detective to figure out why."
                                        l "{size=*0.5}Come on [persistent.date_nickname], you have to give it a shot, they seemed nice enough before, right?...{/size}"
                                        l "{size=*0.5}I owe it to myself to atleast try.{/size}"
                                        l "So, where do you want to go [persistent.name]?"
                                        n "You sense a slight change in [date_pos] voice, it sounds like [date_sub] [conj('date', 'is', 'are')] forcing it too much."
                                        $ love_points -= 1
                                        $ love_meter_updater(False)
                                        $ onlyDates = True

                                        jump phone_start_choices





label phone_breakup:
     l "Oh... really?"
     l "I'm sorry to hear that, but if you think it is for the best..."
     l "Can we still stay in touch with eachother?"
     n "You agree with [persistent.date] and still regulary text with [date_obj] and sometimes the two of you even meet up with eachother."
     n "However after a while the texts on both your and [date_pos] side begin to be less and less frequent and you begin to only meet once in a month."
     n "Once in a month changes to once in every season to once every year untill the meetings stops completely."
     n "After a few years that you've forgotten about [persistent.date] until you stumble upon [date_pos] social media page."
     n "[date_sub!c] [conj('date', 'does', 'do')]n't have that much pictures on [date_pos] account but the ones [date_sub] [conj('date', 'has', 'have')] on there are beautifully shot."
     n "On a few pictures [date_sub] [conj('date', 'stands', 'stand')] next a blonde man while they both have the widest smiles you have ever seen."
     n "Apparently the man is called Ron, he is a semi-profesional photographer and his pictures surely show for it."
     n "[persistent.date] and Ron got two kids that look like they had not a single thing to worry about."
     play music game_over
     n "Looking at the pictures you can't help but feel tears coming up, you tried your best to move on but apparently that didn't work all too well."
     n "You know that this was probably the best thing to do, to keep [persistent.date] safe and sound."
     n "But something deep inside you keeps wondering if there wasn't a way where you two could be together while [date_sub] would be safe."
     n "There must be a way right?"
     $ lilithAliveEnding = True
     $ ending_check = "breakup"
     $ persistent.lildeaths -= 1
     $ persistent.gallery_unlocked = True
     jump gameOver


label phone_callMenu:
     $ playerCalledSomeone = True
     if callsMade == 0:
          l "Oh, no problem [persistent.name]. Just give me a call when you're done."
          n "You agree with [date_obj] and hang up the phone."
          p "Now I just need to call..."
     if callsMade == 1:
          p "Alright, now I should probably call..."
     if callsMade == 2:
          n "You should probably call [persistent.date] back now instead of calling everyone but [date_obj]."
          $ love_points = -1
          $ love_meter_updater(False)
          jump Game_start2

     menu callMenu:
          "[persistent.date]" if callsMade == 1:
               n "That's probably a good idea. We wouldn't want to leave [date_obj] hanging."
               jump Game_start2
          "the police." if persistent.kokiri_death_2 and not policeCalled:
               $ callsMade += 1
               $ policeCalled = True
               jump phone_call_police

          "[persistent.date_sis]." if persistent.abigail_call_knowledge and not abbyCalled:
               $ callsMade += 1
               $ persistent.playerCalledAbigail = True
               $ abbyCalled = True
               if persistent.restrainingorderfamily_knowledge == True:

                    #Karma
                    $ persistent.restrainingorderfamily_violation_counter += 1
               jump phone_call_abigail

          "[persistent.date_dad]." if persistent.david_call_knowledge and not davidCalled:
               $ callsMade += 1
               $ persistent.playerCalledDavid = True
               $ davidCalled = True
               if persistent.restrainingorderfamily_knowledge == True:
                    #Karma
                    $ persistent.restrainingorderfamily_violation_counter += 1
               jump phone_call_david

          "[persistent.date_ghost]." if persistent.james_call_knowledge and not jamesCalled:
               $ callsMade += 1
               $ jamesCalled = True
               $ persistent.playerCalledJames = True
               if persistent.restrainingorderfamily_knowledge == True:
                    #Karma
                    $ persistent.restrainingorderfamily_violation_counter += 1
               jump phone_call_james

          "[persistent.date_mom]." if persistent.lila_call_knowledge:
               $ callsMade += 1
               $ persistent.playerCalledLila = True
               if persistent.restrainingorderfamily_knowledge == True:
                    #Karma
                    $ persistent.restrainingorderfamily_violation_counter += 1
               jump phone_call_lila


label phone_call_police:
     n "A bored sounding man picks up the phone."
     n "Knowing how small the town is, he's probably not expecting this call to be any more exciting than it was to wait on it."
     menu:
          "*Tell the police about the car crashing in against the burger restaurant's doors*":
               $ car_free = True #This will tell you the car hasn't been caught.
               jump policeResponse
               label policeResponse:
                    n "From the snarky voice on the other end of the line you can deduce that they are sceptical about your story."
                    n "After some more attempts at convincing them you hear one long sigh, so long in fact that for a moment you fear them passing out."
                    n "Luckily they shortly after respond, they reluctantly agree to check the place out at the time you specified."
                    n "At times like these you are very lucky that there is so little going on in your town."
                    n "The man hangs up the phone."
                    jump phone_callMenu
          "*Tell the police about the car crashing in against the cafe's doors*":
               $ car_caught = True #This will tell you the car has been caught.
               jump policeResponse
          "*Tell the police about the car crashing in against the Chinese restaurant's doors*":
               $ car_free = True #This will tell you the car hasn't been caught.
               jump policeResponse


label phone_call_abigail:
     $ persistent.familyContacted = True
     a "Hello, who is this? "
     $ phone_caller = player_input("Enter your name.")
     $ phone_caller = phone_caller.strip()
     $ phone_caller = phone_caller.capitalize()
     if phone_caller == persistent.name:
          n "[persistent.date_sis] turns quiet for a moment."
          a "Oh right, now I remember! [persistent.date_nickname] told me that [date_sub] would go on a date with you today."
          a "So, why are you calling me? Shouldn't you be calling with [date_obj] right now?"
          menu:
               "This might sound really weird but... your [date_sib] keeps dying on our dates by things out of my control and when that happens I have to relive the same day. I am calling in the hopes that maybe you could slightly help me out to save [date_obj].":
                    $ abby_phoneToldSisDies = True
                    a "..."
                    a "What? [persistent.date_nickname] dying? What a twisted joke..."
                    a "Can you atleast prove that what you are saying is even remotely true?"
                    $ abby_phone_counter = 3
                    $ abby_phone_joke = False
                    $ abby_phone_bunfluff = False
                    $ abby_phone_games = False
                    label phone_call_Abigail_convinceHer:
                    if abby_phone_counter == 0:
                         a "..."
                         a "I suppose you came with a lot of proof but I still don't entirely believe you. Although I do have an idea on how you could convince me."

                         a "Conveniently enough I have thought about something like this happening before. I have a certain phrase that I would use to know if someone time traveled, relived the same day or anything like that."
                         a "I feel so dumb for saying it but if [persistent.date_nickname] is really suffering like you told me I'd gladly feel dumb to save [date_obj]."
                         a "The phrase goes: \"Drown the raven that cannot burn.\""
                         $ persistent.drownRaven_knowledge = True
                         a "I'm going to hang up now. If you ever want to call me again do it before this moment and not after it. Hopefully I won't hear from you, otherwise that means [persistent.date] is truly in danger."
                         n "[sis_sub!c] hung up the phone."
                         jump phone_callMenu



                    else:
                         if abby_phone_counter == 2:
                              a "You'll need more proof than that to convince me [persistent.name], do you have any extra proof?"

                         else:
                              a "Two pieces of proof already? Nothing that isn't logically explainable but who knows, this might just be real."
                              a "Do you have any proof left to really make me believe you [persistent.name]?"
                         menu:



                              "Alright, think of a random number." if not persistent.abigail_numberfakeout:
                                   $ persistent.abigail_numberfakeout = True
                                   a "...What?"
                                   a "Listen, you came to me with that absurd story and then you somehow expect me to believe you because you might guess a number I am thinking of?"
                                   a "I don't even want to test if you'd get it right, because I'm sure there's some trick for that or something."
                                   a "So now, either you give me some real proof or I'm hanging up."
                                   jump phone_call_Abigail_convinceHer

                              "I actually have no proof besides the number thing." if persistent.abigail_numberfakeout and abby_phone_counter == 0:
                                   a "..."
                                   a "You really thought that would somehow win me over?"
                                   n "You hear laughing on the other side of the phone."
                                   a "Well, I suppose if what you are saying is true you will be able to gather better proof, right?"
                                   a "You're lucky [persistent.date_nickname] really needs this date, otherwise I'd probably tell [date_obj] all about this."
                                   a "Just try to act normal to [date_obj], alright? [date_sub!c] [conj('date', 'do', 'does')]n't deserve to hear any of this."
                                   a "Or maybe [date_sub] will grow to understand that [date_sub] [conj('date', 'do', 'does')]n't need people like you."
                                   a "Now I have to go, don't ever call me back"
                                   n "[sis_sub!c] hung up on you, this is going to be really awkward on family gatherings if you ever get that far."
                                   jump phone_callMenu

                              "I actually don't have any proof left" if persistent.abigail_numberfakeout and abby_phone_counter > 0:
                                   a "I see..."
                                   a "It still doesn't sound very plausible but there is a chance you might be telling the truth."
                                   a "If you really can redo today, come back with more proof, alright?"
                                   a "I can't believe I'm even entertaining the thought that this is real, but if it somehow ends up helping [persistent.date_nickname], then it's worth a shot."
                                   a "But for now, don't leave my [date_sibShort] waiting, alright [persistent.name]?"
                                   n "[sis_sub!c] just hung up on you. You should indeed not let [persistent.date] wait much longer."
                                   jump phone_callMenu



                              "So a priest, a monk and a rabbit enter a bar. Says the rabbit :\"Whoops, did you slip your tongue there [persistent.name]?\"" if persistent.abigail_numberfakeout and persistent.joke_knowledge and not abby_phone_joke :
                                   n "You tell [sis_obj] about how [persistent.date] was laughing for almost a full hour because of that joke when [persistent.date_sis] told it to [date_obj]."
                                   a "I mean, I just found that joke on the internet..."
                                   a "Maybe you just got lucky and found it aswell, or you somehow managed to check my browser history which would be really weird."
                                   a "Although I got to admit that [date_obj] laughing for about an hour at my joke is a pretty specific detail... "
                                   $ abby_phone_counter -= 1
                                   $ abby_phone_joke = True #I'll use this to make sure that you can't select the same choice two times.
                                   jump phone_call_Abigail_convinceHer



                              "I know about Mr. Bunfluff the pink bear and the time he scared both [persistent.date] and you in the middle of the night." if persistent.abigail_numberfakeout and persistent.bedcheck_knowledge and not abby_phone_bunfluff:
                                   a "I mean [persistent.date] could have told that story to one of [date_pos] friends and they could have then told it to you."
                                   a "It's not impossible for you to know about Mr. Bunfluff."
                                   a "Although [persistent.date] is not someone who would tell a story like that to a lot of people... "
                                   $ abby_phone_counter -= 1
                                   $ abby_phone_bunfluff = True #I'll use this to make sure that you can't select the same choice two times.
                                   jump phone_call_Abigail_convinceHer


                              "I know about your Quest games. *Describe plot*" if persistent.abigail_numberfakeout and persistent.quest_knowledge and not abby_phone_games:
                                   a "That's weird, I didn't think [persistent.date] mentioned my games to anyone."
                                   a "Maybe [date_sub] did after all, there is no way to really know..."
                                   a "Although [persistent.date] is not someone who would tell someone about something as personal as my games..."
                                   #TODO: You can also confront abigail about the seeming appearingce of the censor man and the trninity in her games but after the talk with lilith you can specifically ask her about her connection to the censor man

                                   a "You'll need more proof than that to convince me [persistent.name], do you have any extra proof?"
                                   $ abby_phone_counter -= 1
                                   $ abby_phone_games = True #I'll use this to make sure that you can't select the same choice two times.
                                   jump phone_call_Abigail_convinceHer

                              "Drown the raven that never burns." if persistent.abigail_numberfakeout and persistent.drownRaven_knowledge:
                                   a "Did... did you really say that?"
                                   a "So it is actually true?"
                                   if abby_phone_counter > 0:
                                        a "Why did you bother with that flimsy proof if you could have just said that phrase?"
                                        a "Actually, forget about that, we don't have any time to waste."
                                   a "What can I do to help?"
                                   label phone_call_abigail_convinced:
                                        menu:
                                             "Could you come up with something so [date_sub] [conj('date', 'does', 'do')]n't go on this date with me and also [conj('date', 'does', 'do')]n't stay at [date_pos] house?" if persistent.plane_knowledge:
                                                  jump phone_call_abigail_topics_distractionforlilith



                                             "I spoke to [persistent.date_dad] in a previous cycle. [dad_sub!c] told me that no one loves or misses [dad_obj] after what [dad_sub] did." if persistent.david_nolove_knowledge:
                                                  jump phone_call_abigail_topics_spoketodavid_noonelovesdavid



                                             "I spoke to [persistent.date_dad] in a previous cycle. [dad_sub!c] told me [dad_sub] [conj('dad', 'blames', 'blame')] [dad_pred] for [persistent.date_ghost]' death and thinks [persistent.date] and [persistent.date_mom] do aswell." if persistent.david_blame_knowledge:
                                                  jump phone_call_abigail_topics_spoketodavid_davidblameshimself

                                             "Do you have a teacher called Sam? Could you tell me something that they and close to no one else would know?":
                                                  a "And this is going to save [persistent.date_nickname] how exactly?"
                                                  a "Still, I suppose it is important, right? Otherwise you wouldn't ask me."
                                                  a "Let's see... something almost only Sam would know... but it also has to be something that is verifiable."
                                                  a "...Perhaps my score for their class that semester would work? I got a fourteen out of twenty."
                                                  $ persistent.lilaCallRecievedAbbyProof_knowledge = True
                                                  a "Hope that helps."
                                                  menu:
                                                       "It does, thank you.":
                                                            a "I wouldn't know how it possibly could, but that's good to hear [persistent.name]."
                                                            a "Now don't leave my [date_sibShort] waiting and try your best to save [date_obj], alright?"
                                                            a "Goodbye."
                                                            n "And with that [sis_sub] hung up the phone."
                                                            jump phone_callMenu

                                             "Do you know anything about an opportunity you might not be taking related to a game design competition?" if persistent.lilaToldAbbyOpportunity_knowledge:
                                                  a "..."
                                                  a "How do you know about that?"
                                                  a "I get it, through the timeloops and all that, but who told you?"
                                                  menu:
                                                       "Your [mom_parShort] told me.":
                                                            a "You have been talking to [mom_parShort] aswell?"
                                                            a "I suppose that does make sense, if you are using my help, why wouldn't you be using hers?..."
                                                            a "But scratch that, she told you about the competition?"
                                                            a "She knows about it too? How?"
                                                            menu:
                                                                 "She only partially does, Sam sent [mom_obj] a mail with a vague mention of it. They were going to discuss it over the phone though.":
                                                                      a "I see. So she does not yet know entirely?"
                                                                      a "...Is it bad for me to be slightly glad this day is looping now?"
                                                                      a "Don't get me wrong, I hope you manage to break the loop, but this way my secret might be last longer than it would otherwise."
                                                                      a "And if that is the case I'd rather keep it that way for now. I'm not ready yet to discuss it with you, or with anyone for that matter."
                                                                      a "I am going to hang up now. Goodbye [persistent.name]."
                                                                      jump phone_callMenu

                                                                 "Sam told [mom_obj] the entire thing (Lie)":
                                                                      a "Really? So she knows about the job offer I got from winning that competition? And you do aswell?"
                                                                      menu:
                                                                           "Yup, and I was wondering why you didn't want to take that opportunity.":
                                                                                a "..."
                                                                                a "This better be useful to somehow save [persistent.date_nickname] [persistent.name]."
                                                                                n "[sis_sub!c] [conj('sis', 'lets', 'let')] out a deep sigh."
                                                                                a "I didn't take the job opportunity because I would have to move away from my hometown."
                                                                                a "The game design studio is pretty far away from here, about a 12 hour drive. So that would force me to get an apartment close to the job and far away from both [mom_parShort] and [persistent.date_nickname]."
                                                                                a "I'm not ready for that yet. Not ready to let them go like that."
                                                                                a "But they would want me to. They would say that it is an amazing opportunity I have to take and that we would still keep contact, just in a different way."
                                                                                a "Which is precisely why I tried to hide this from them. Although the truth was bound to come out eventually..."
                                                                                menu:
                                                                                     "I get that it might seem scary now, but sooner or later you will have to let go, right?":
                                                                                          a "I don't know about that..."
                                                                                          a "I'm not at the point yet to even really consider it honestly."
                                                                                          a "The closest I probably could go to that is loosening my grip a little. But letting go that much... that is scary to me."

                                                                                     "Wait, but there is no college near this town in the slightest. Aren't you already used to not being home every day?":
                                                                                          a "It is true that there really isn't any college closeby here, but there is one about a 2 hour cardrive away from here."
                                                                                          a "I go to that one, so instead of staying in a dorm I just drive back and forth each day."
                                                                                          menu:
                                                                                               "But that's 4 hours total each day spent just driving. Wouldn't it have been less of a hassle to stay in a dorm?":
                                                                                                    a "It probably would, then I might even have gotten used to being a bit further away from [mom_parShort] and [persistent.date_nickname]."
                                                                                                    a "But that is the thing about letting go isn't it? We do whatever we can so we don't have to, even if it is inconveniencing or painful."

                                                                                     "So the distance is one factor why you don't follow through with the offer, but there is also another reason, isn't there?":
                                                                                          #If you know about her masking make this choice an option.
                                                                                          a "..."
                                                                                          a "I suppose there is no hiding things from you, is there, [persistent.name]?"
                                                                                          a "Another part of it is that I don't feel like I am good enough to join the game design studio."
                                                                                          a "I know they saw something of value in the writing of my games but even if I am being told by others it is there I myself can't see it yet."
                                                                                          a "The truth is, lately I have been feeling like I am a fraud, a liar. Not just about the quality of my writing, but also about the person I am."
                                                                                          a "I think I would only bring down the studio by being in it, as if I am a parasite draining it's blood until there is nothing left but a drained carcass."
                                                                                          a "And yet, I want to go there, I want to work in the game design studio, that has been my dream for so long after all. But I know that if I were to go I would feel it, the lifeblood of the studio on my tongue, as I leave no drop of it behind."
                                                                                          a "After all, ruining the studio is not something I would do out of malicousness, moreso out of sheer incompetence. I just am not ready yet. I'm not sure if I'll ever be honestly."

                                                                                a "Anyway, that's all I want to share about it. It's quite personal and if I'm being honest I can't see how this could ever possibly save [persistent.date]."
                                                                                a "Still, I am not the one stuck in the loop am I? So maybe I'm missing something."
                                                                                a "Good luck and goodbye [persistent.name]."
                                                                                n "And with that she hung up the phone."
                                                                                jump phone_callMenu


                                             "Actually I would just like to talk about something else.":
                                                  a "Sure, if that somehow helps [persistent.date_nickname] that's fine by me."
                                                  menu abigail_somethingElse:
                                                       "[persistent.date] and you talked about your emotional mask in a previous loop, the façade that you put up not to worry anyone." if persistent.kokiri_abbyMasking_knowledge == True:
                                                            a "We talked about that?..."
                                                            a "I guess we did, since you know."
                                                            a "Though if you want to talk about it with me I'd rather not."
                                                            a "We maybe already talked before during one of your previous loops but to me you're still nearly a total stranger."
                                                            a "Although it is... interesting to hear that me and [persistent.date_nickname] had such a chat in a previous loop."
                                                            a "Don't get me wrong, [date_sub] really [conj('date', 'cares', 'care')] deeply about me, [date_sub] [conj('date', 'tries', 'try')] to express that as best as [date_sub] can. But we never really had a chat like that before."
                                                            n "It's quiet on the other end for what feels like a minute."
                                                            a "Alright, you got me curious [persistent.name], how did our conversation roughly go?"
                                                            menu:
                                                                 "[date_sub!c] said you were coming across even more cheerful than normal. That something seemed off.":
                                                                      a "...And what did I answer?"
                                                                      menu:
                                                                           "That you were feeling insecure about your writing.":
                                                                                a "I see... that indeed is true."
                                                                                a "I'll spare you the details, since you've already heard them before. But also because I don't want to go over them right now."
                                                                                a "What interests me more is how [date_sub] responded."
                                                                                menu:
                                                                                     "[date_sub!c] said that your art is genuinely really great and that [date_sub] [conj('date', 'hopes', 'hope')] one day you see it the same way. That there is always room for improvement no matter how good you are but that you have to call your art finished eventually so it can be seen by others.":
                                                                                          a "I guess [date_sub] [conj('date', 'is', 'are')] right. I have to let my art go at some point if I want other people to see it."
                                                                                          a "Still, to tell you the truth, I don't think I'm ready yet for it to be seen. Letting go is scary isn't it? The moment I do so it's out of my control."
                                                                                          a "I'd prefer to hold on just a little longer..."
                                                                                          a "Although I'm glad [date_sub] [conj('date', 'seems', 'seem')] to like my writing at the very least, it makes me feel like I could be onto something."
                                                                                          a "..."
                                                                                          a "Did I say anything else?..."
                                                                                          menu:
                                                                                               "You didn't.":
                                                                                                    n "You hear [sis_obj] let out a deep breath of relief, or is it a sigh of dissapointment?"
                                                                                               "You also said you were unsure of yourself, as if you are bad at being you.":
                                                                                                    a "...I did?..."
                                                                                                    a "What did [date_sub] say to that?"
                                                                                                    menu:
                                                                                                         "That people are complex tapestries of overlapping and sometimes contradicting things. That those tapestries keep changing, and that it is okay for them to do so. That no matter how much you change, you'll always be [date_pos] [sis_sib].":
                                                                                                              n "For a moment it's completely quiet on the other side of the line."
                                                                                                              a "...I-I have to think about this for a moment."
                                                                                                              a "Goodbye [persistent.name]."
                                                                                                              a "...And thank you."
                                                                                                              n "With that [sis_sub] hung up the phone."
                                                                                                              jump phone_callMenu
                                                       "I would like to talk to you about your games." if persistent.quest_knowledge:
                                                            if abby_phone_games == True:
                                                                 a "Sure, what would you like to know about them?"
                                                            else:
                                                                 a "Oh, so you know about my games? I guess if you've done all of this multiple times that's not that big of a surprise, is it?"
                                                                 a "What would you like to know about them?"
                                                            menu:
                                                                 "Do all of your games share a theme? And what would that theme be?":
                                                                      a "Phew, that's a tough question [persistent.name]."
                                                                      a "Honestly most of the time I just create things based on a mixture of how I feel and concepts that intrigue me at the time."
                                                                      a "So I would say if they share a theme it's more of a coincidence than anything else."
                                                                      a "I'd love to tell people that read deep into my games that everything they point out indeed was thought of well in advance but that usually is far from the case."
                                                                      a "The beauty of any work is how interesting it can become once it leaves the hands of the creator, into the hands of the reader, or player, or whatever role the recipient plays."
                                                                      a "They have the power to transform any work into something beautiful in retrospect, no matter the quality of the original. All while never altering the work itself."
                                                                      a "Of course they never truly can change the work, they can't rewrite that exact media, but they can create their own versions, be it fanfiction, headcanons, their own works inspired by the media, the possibilities are huge."
                                                                      a "I think that is a beautiful idea. Any work has the ability to live and grow far after the creator has made it."
                                                                      n "For a moment it grows quiet on the other side of the phone as [persistent.date_sis] seemingly is lost in thought."
                                                                      a "Oh whoops, I have gone on a bit of a side tangent, haven't I?"
                                                                      a "To answer you clearly, I don't think all of my games have a shared theme. But lately a few of my games have been about the same thing."
                                                                      menu:
                                                                           "Do you really think that's how it works? I don't think the interpretations of others are on the same level as the creator's.":
                                                                                a "And why wouldn't they be [persistent.name]?"
                                                                                a "Aren't they both two works? They might have different content or even completely different forms, but what makes one on a higher level while the other cannot attain that place?"
                                                                                a "Would it perhaps be because the first work is an original and the second one is based on the first, thus less original?"
                                                                                a "Because let me tell you, if that were the case I think most works written in the last hundred, maybe even thousand of years all are of the bottom of the barrel."
                                                                                a "Original thoughts are hard, if not even impossible to come by, so every book, movie, or game borrows elements from another form of media."
                                                                                a "That doesn't make them less than the things they borrow from, right? As long as they just don't blindly copy everything without changing anything I suppose."
                                                                                a "And of course, a media that borrows from another could also start out as set in the original's world, and then slowly be changed into it's own unique setting."
                                                                                a "You hear it constantly, a movie that was based on a book that started as fanfiction about another book. Does it invalidate any of those media in that chain that they originated from something else?"
                                                                                a "I don't think so, sometimes it might even strengthen them. Each work in that chain has the abiltiy to pick the bits and pieces they like, work with those, and leave the rest out if they so choose."
                                                                                a "So yes, I really do think that's how it works. Though it's totally fine if we agree to disagree, I just hope you can see my thought-process behind why I think that."
                                                                                a "Anyway, I hope you got enough info out of that to somehow help [persistent.date_nickname]."
                                                                                a "{size=*0.5}Although I'm not sure how that could possibly help.{/size}"
                                                                                a "I have to go now. If you need anything else just call me on your next try. But let us hope you won't need a next one."
                                                                                a "Good luck and goodbye [persistent.name]!"
                                                                                a "Keep [persistent.date_nickname] safe will you?"
                                                                                n "And with that [sis_sub] hung up."
                                                                                jump phone_callMenu

                                                                           "I see, and what are those games about if you don't mind me asking?" if abby_askedAboutGameTheme:
                                                                                n "It's quiet once again, but this time it's different."
                                                                                n "[sis_sub!c] [conj('sis', 'is', 'are')]n't thinking about what to say, [sis_sub] [conj('sis', 'is', 'are')] trying not to answer."
                                                                                a "To be honest..."
                                                                                a "I'd rather not answer that."
                                                                                a "Can we talk about something else?"
                                                                                $ abby_askedAboutGameTheme = True
                                                                                menu:
                                                                                     "Sure, that's alright.":
                                                                                          a "Thank you [persistent.name]."
                                                                                          a "So, what would you like to talk about?"
                                                                                          jump abigail_somethingElse


                                                                 "In the game where you are a raven-prince that has to climb a mountain, who is the saphire person?":
                                                                      a "She is forgiveness, not given by anyone else, but by yourself, to yourself."
                                                                      a "The journey we all have to go on to slowly learn to love and accept ourselves. To not blame ourselves for what happened."
                                                                      menu:
                                                                           "Then why does the player end up back at the start of the mountain after they are forgiven?":
                                                                                a "Forgiveness is not a one-time deal I'm afraid. One resolved issue makes way for us to spot five new ones."
                                                                                a "And yet, we have to keep climbing that mountain."
                                                                                a "We owe it to ourselves, to seek that forgiveness again and again."
                                                                                a "How could you hope to climb other mountains in life if you cannot stop blaming yourself for every step you take on one?"
                                                                                a "Does that make any sense [persistent.name]?"
                                                                                #Probably continue this a bit more.


                                                                 "In the game about the prisoner, who are the people who speak in red, in purple and in blue?":
                                                                      #Make her reluctant to share this info.
                                                                      a "They are not multiple different people, they are the same person."
                                                                      a "Me."
                                                                      a "But to be honest I don't really feel comfortable sharing that with anyone yet. It is too personal."
                                                                      a "I hope you understand."
                                                       "*Pick something else*":
                                                            jump phone_call_abigail_convinced


     else:
          a "[phone_caller]? That doesn't sound familiar, sorry."
          n "Just like that [sis_sub] hung up on you."
          n "Maybe you should try using your real name? With a bit of luck [persistent.date] has already spoken about you to [date_pos] [sis_sib]."
          jump phone_callMenu

label phone_call_abigail_topics_distractionforlilith:
     a "Sure I can but why can't [date_sub] just stay home?"
     if persistent.ending_breakup == True:
          n "Yes player, why can't [date_sub] just stay home?"
          n "You know [date_sub] [conj('date', 'is', 'are')] safe if you just cancel the date, right?"
          n "Are you doing this because you hope [date_sub] won't end up with Ron?"
          n "[date_sub] [conj('date', 'was', 'were')] perfectly happy then, and yet you came back, looking for another solution."
          n "Interesting..."
          n "Or is it not about that?"
          n "Are you doing this so you don't have to cancel the date yourself?"
          n "Or where you just curious about what would happen if you chose that option?"
     n "You inform [persistent.date_sis] about the plane that has crashed into [persistent.date]'s house before and that it will crash into [date_pos] house again and again."
     a "..."
     a "I see, this is too ridiculous to even make up."
     a "{size=*0.5}What have you gotten yourself into [persistent.date_nickname]?...{/size}"
     a "I don't like to lie to [date_obj] but if it saves [persistent.date_nickname] I suppose I could act like I was rejected by a girl I liked and just need some support from [date_obj].
     I'm sure that will trigger [date_pos] \"Big [date_sibShort] mode\" and then [date_sub] will come rushing to me."
     a "[date_sub!c] [conj('date', 'has', 'have')] a problem of almost never putting [date_pred] first but I guess this time that's pretty handy for us."
     a "Of course that will mean that your date won't go as planned."
     a "Knowing [date_obj] there is a pretty big chance [date_sub] will forget about the date. [date_sub!c] [conj('date', 'means', 'mean')] well, but [date_sub] [conj('date', 'is', 'are')] pretty bad with things like that."
     menu:
          "As much as this pains me, it's for the best. [date_sub!c] will be safer that way.":
               a "Thank you, [persistent.name], I'll try my best not to let your sacrifice go to waste."
               a "I got to call [date_obj] now, goodbye and take care."
               menu:
                    "Take care aswell, bye.":
                         n "[sis_sub!c] hung up."
                         $ big_sis_mode = True
                         jump phone_callMenu


label phone_call_abigail_topics_spoketodavid_noonelovesdavid:
     a "That's absurd! I still love [dad_obj]... I also still miss [dad_obj]."
     a "I mean, a [sis_child] needs [sis_pos] [dad_parShort], right?"
     a "[mom_parShort!c] and [persistent.date_nickname] are pretty mad because [dad_sub] left us but honestly I'm more sad because of it."
     a "I was nine when [dad_sub] left..."
     a "There were so many things I needed help with that [dad_sub] couldn't teach me."
     a "I can't even fully remember [dad_obj], just small bits and pieces. I'd like to make new memories of [dad_obj]."
     a "It has been ten years and honestly I still need [dad_obj]. I don't hold a grudge against [dad_obj] or anything, I'd even be happy if [dad_sub] decided to come back."
     n "[persistent.date_sis] pauses for a moment."
     a "Could you maybe tell [dad_obj] that the next time you relive this day? "
     $ persistent.david_love_knowledge = True
     menu:
          "I will.":
               a "Thank you [persistent.name]."
               a "We probably shouldn't leave [persistent.date] waiting any longer though. Good luck trying to save [date_obj] and also don't forget to have fun alright?"
               n "[sis_sub!c] hung up."
               jump phone_callMenu

label phone_call_abigail_topics_spoketodavid_davidblameshimself:
     a "That's ridiculous!"
     a "No one blames [dad_obj] for [persistent.date_ghost]' death."
     a "[mom_parShort!c] and [persistent.date_nickname] are mad at [dad_obj] because [dad_sub] left us, not because of [persistent.date_ghost] death."
     a "[dad_sub!c] couldn't possibly have predicted what happened. I'm sure [dad_sub] [con('dad', 'has', 'have')] wished that [dad_sub] could, so [dad_sub] had a chance to prevent it."
     a "Could you tell [dad_obj] that I don't blame [dad_obj] and that I'm sure [mom_parShort] and [persistent.date_nickname] don't either?"
     menu:
          "I will.":
               a "Thank you [persistent.name]."
               a "We probably shouldn't leave [persistent.date] waiting any longer though. Good luck trying to save [date_obj] and also don't forget to have fun alright?"
               n "[sis_sub!c] hung up."
               jump phone_callMenu







label phone_call_david:
     $ persistent.familyContacted = True
     d "Hello, who am I speaking to?"
     $ phone_caller = player_input("Enter your name.")
     $ phone_caller = phone_caller.strip()
     $ phone_caller = phone_caller.capitalize()
     d "[phone_caller]? Well I'm not interested in what you're selling so thank you very much but I'm going to hang up no-"
     menu:
          "Don't hang up! [persistent.date] asked me to call you. (Lie)":
               n "You hear the man laugh."
               d "I very much doubt that. Nobody loves me after what I did to them, especially not [date_obj]. And who can blame them?"
               d "It should have been me instead of [ghost_obj], then all of them would be much happier."
               d "Now I'm going to hang up. Goodbye [phone_caller]"
               n "True to [dad_pos] world [persistent.date_dad] hung up."
               $ persistent.david_nolove_knowledge = True
               jump phone_callMenu

          "[persistent.date_sis] still loves and misses you. [sis_sub!c] would be happy if you come back." if persistent.david_love_knowledge:
               n "You hear the man sigh."
               d "Poor [persistent.date_sis_nickname]..."
               d "[sis_sub!c] [conj('sis', 'was', 'were')] too young to remember me for the monster I truly was and [sis_sub] had to grow up without a father."
               d "I ruined my entire family and then I fled like a coward, thinking things would get better for them."
               n "[persistent.date_dad] quiets, seemingly waiting for a response from you."
               menu:
                    "Hang on, you said that you ruined your family and then left them. What caused that?" if persistent.david_blame_knowledge == False and persistent.brother_knowledge == False :
                         label phone_call_david_whatHappenedBeforeHeLeft:
                              d "You don't know?"
                              d "The day that [persistent.date_ghost]..."
                              d "The day I gave [ghost_obj] an old polaroid camera of mine."
                              d "[ghost_sub!c] loved that thing, ran all over the place taking pictures with it."
                              d "To the point [ghost_sub!c] didn't notice the car coming from aroundthe bend of the road as [ghost_sub] stood there to better photograph the potato fields."
                              d "It absolutely destroyed me but  even more so [persistent.date] since they were really close. [date_pos!c] [mom_par], [persistent.date_mom] was of course also devasted at the loss of one of [mom_obj] children."
                              $ persistent.brother_knowledge = True
                              d "Their anger towards me built up so much I couldn't face them anymore."
                              d "They didn't deserve to have to live with [persistent.date_ghost] [ghost_pos] killer. If I wouldn't have given [ghost_obj] that camera [ghost_sub] would still be alive..."
                              d "Now I live in a hotel close to our old home. Every single day I have hated myself for wanting to come back to my family and hated myself for staying here."
                              $ persistent.david_blame_knowledge = True
                              menu:
                                   "Do you really think they blame you for [ghost_pos] death?":
                                        d "Of course. Even I am blaming myself for it, so why wouldn't they?"
                                        d "... this is getting a bit too much for me. I think I'll just hang up the phone."
                                        d "Goodbye [persistent.name]."
                                        n "[persistent.date_dad] hung up."
                                        jump phone_callMenu
                    "*Feign ignorance* Hang on, you said that you ruined your family and then left them. What caused that?" if persistent.david_blame_knowledge == True or persistent.brother_knowledge == True:
                         jump phone_call_david_whatHappenedBeforeHeLeft

                    "Well, it seems like things were pretty hard for them. [persistent.date]'s [mom_parShort] even had to take a second job just to make ends meet." if persistent.lilaWorkedTwoJobs_knowledge:
                         d "What- She did? What happened to the money I gave [mom_obj]?"
                         menu:
                              "What money?":
                                   d "Each week I give [mom_obj] as much money as I can afford to in an effort to still somehow support my family."
                                   d "So to hear that apparently isn't enough is very strange. Especially [mom_obj] having take up a second job."
                                   d "It's not like [mom_sub] wouldn't tell me if that was the case, right? Right?..."
                                   d "I never changed my phone number after all."
                                   d "{size=*0.5}There was always a part of me that was hoping [mom_sub]'d call.{/size}"
                                   d "{size=*0.5}Still, I'm not sure if I would have dared pick up.{/size}"
                                   d "Did [mom_sub] somehow get into debt? That's the only reason I could see [mom_obj] need a second job."
                                   d "[mom_sub!c] can be overly trusting, maybe that's the cause?"
                                   n "You can hear [persistent.date_dad] sigh on the other side of the phone."
                                   n "[dad_sub!c] utters something, it's so soft and quiet it almost blends into the white noise of the background."
                                   d "{size=*0.5}What did you get yourself into [persistent.date_mom]? All that stress. I wish you didn't feel like you couldn't tell me...{/size}"
                                   d "{size=*0.5}I wish that I could have helped more.{/size}"
                                   d "{size=*0.5}I wish I would have stayed by your side.{/size}"
                                   n "You pick up on soft sobbing, slowly growing in intensity as it drowns out the background noises more and more."
                                   d "I'm sorry [phone_caller], I..."
                                   n "[dad_sub!c] [conj('dad', 'trails', 'trail')] off for a moment, as the words die out the sobbing becomes louder once more."
                                   n "You hear the man try to collect [dad_pred] by taking a deep breath."
                                   d "I just can't do this anymore. I need to go."
                                   n "[dad_sub!c] hung up on you."
                                   $ persistent.davidPayedMoney_knowledge = True
                                   jump phone_callMenu

          "[persistent.date!c] is not mad because of [persistent.date_ghost], [date_sub] [conj('date', 'is', 'are')] just mad at you for leaving your family. [date_sub!c] might even consider forgiving you if you give a good apology." if persistent.david_apology_knowledge:
               d "...Really? I- I can't believe it. All this time..."
               d "...I hurt [date_obj] so much, all of them, while trying to do the exact opposite."
               d "The truth is, I don't deserve their forgiveness, but I have been such a coward for so long..."
               d "I don't think I can break out of it just yet, but to do nothing would make me hate myself even more."
               d "Could you perhaps give [date_obj] my apology?"
               menu:
                    "I will, just tell what to tell [date_obj].":
                         d "I want to tell [date_obj] that nothing I could say would ever make up for what I did."
                         d "That every day I am beating myself up for my decision."
                         d "I was a coward, I still am by not facing [date_obj] directly."
                         d "I wanted to come back to them every single day, even now."
                         d "However something inside me felt they were better off without me."
                         d "It was selfish to listen to that voice. I should have told my family."
                         d "They'd have understood better than anyone else, as they also lost [ghost_obj] that day."
                         d "Instead I isolated myself, dealing with it on my own. Forcing them to go through all of this without me."
                         d "I'm deeply sorrythat [persistent.date] had to feel like [date_pos] own [dad_par] abandoned [date_obj]."
                         d "No child deserves to go through such pain. My family lost two people when [persistent.date_ghost] died and while just losing one was hard enough."
                         d "I can't undo the wounds I have caused, but I do hope I could, if my family allows me to, try mending them."
                         $ persistent.david_apology_made_knowledge = True
                         d "Thank you [persistent.name], I won't take any more time as this is already more than I deserve. Goodbye."
                         n "With that [dad_sub] hung up the phone."
                         jump phone_callMenu

          "Look. It doesn't matter who I am. All that matters is your family needs you. They don't blame you for [persistent.date_ghost]'s death. [persistent.date_sis!c] is trying to cling onto the pieces of you [sis_sub] still remembers and [persistent.date_mom] would rather have you back than your money." if persistent.lilithOpenToReunion_knowledge:
               d "..."
               n "Silence, it seems you have [dad_pos] attention."
               menu:
                    "They hurt, but not because they hate you, quite the opposite. Even [persistent.date] although [date_sub] would never admit it. Still, even [date_sub] [conj('date', 'is', 'are')] open to a reunion. I can give you a second chance, just go to market square.":
                         #TODO: Write this out a bit more later
                         d "I- I'm not sure what to say. There has not been a day where I didn't want to go back, but also not one where I felt it wouldn't pain them more."
                         d "I suppose that second part is selfish, because I did not dare face them again."
                         d "However if I don't take this second chance I'll forever regret it. I just hope I can mend the wounds more than I'll rip them open again."
                         d "Whoever you are, I cannot thank you enough for this. I won't take up anymore of your time since this is already more than I deserve. Goodbye."
                         n "With that [dad_sub] hung up the phone."
                         $ reunion_davidPresent = True
                         jump phone_callMenu


label phone_call_james:
     if persistent.met_james == False:
          if persistent.brother_knowledge == True:
               $ mysteriousCallerName = "???"
          else:
               $ mysteriousCallerName = persistent.date_ghost
          q "Yo, who is this?"
          $ phone_caller = player_input("Enter your name.")
          $ phone_caller = phone_caller.strip()
          $ phone_caller = phone_caller.capitalize()
          q "[phone_caller] eh? Sorry, that doesn't really ring a bell."

          menu:
               "You don't know me. I am a friend of [persistent.date]." if not persistent.jamesFakoutNumber_knowledge and not persistent.brother_knowledge:
                    q "[persistent.date!c]? That also doesn't seem to ring a bell so I think you might have the wrong number."
                    q "For some reason that happens a lot with me, usually one particular number."
                    q "Although they tend to hang up before I can even say anything. Anyway, I have to go now, take care."
                    n "He hung up."
                    n "You are very confused by what you were just told."
                    n "Whoever this person you called was, they weren't [persistent.date_ghost]. They don't even know [persistent.date]."
                    n "Then why did [persistent.date] save them as \"[persistent.date_ghost]\" on her phone? Why [conj('date', 'does', 'do')] [date_sub] have their number at all?"
                    if persistent.lilithKeepsCalling_knowledge == False:
                         n "You also can't help but think of the number that keeps calling the person you just talked to."
                         n "Could it perhaps be [persistent.date]?"
                         $ persistent.lilithKeepsCalling_knowledge = True
                    n "This whole ordeal leaves you with more questions than answers, you should probably ask [date_obj] about it sometime soon."


               "[persistent.date_ghost]? Aren't you supposed to be dead?" if not persistent.jamesFakoutNumber_knowledge and persistent.brother_knowledge:
                    q "Well I'm not [persistent.date_ghost] man and last time I checked I sure as hell wasn't dead."
                    q "I keep getting called randomly by the same number and now this?"
                    q "You're freaking me out, I'm going to hang up now."
                    n "The person, who you now know isn't [persistent.date_ghost] true to his word does."
                    if persistent.keptJamesNumber_knowledge == False:
                         n "It seems like [persistent.date] kept [date_pos] [ghost_sib]'s number in [date_pos] phone, perhaps as a sort of memento?"
                         $ persistent.keptJamesNumber_knowledge = True
                    if persistent.lilithKeepsCalling_knowledge == False:
                         n "You also can't help but think of something the person you called told you, someone keeps calling his number, the same person."
                         n "It's very possible it's [persistent.date]. Maybe you should ask [date_obj] about it sometime soon."
                         $ persistent.lilithKeepsCalling_knowledge = True

               "I think I have the wrong number then, sorry to waste your time." if persistent.jamesFakoutNumber_knowledge:
                    n "You hang up."
                    jump phone_callMenu

          if not persistent.jamesFakoutNumber_knowledge:
               $ persistent.jamesFakoutNumber_knowledge = True

          if persistent.kokiri_knowledge and persistent.kokiri_death_1:
               n "The best place to ask [date_obj] about it would probably be the kokiri forest."
               n "Yet you are sure [date_sub] won't be pleased to know that you looked through [date_pos] phone."
          else:
               n "The only question is how you would possibly bring it up, after all you had to go through [date_pos] phone to even discover all of this."
               n "You decide it's better to keep this to yourself until you find a way to ask [date_obj]."
          jump phone_callMenu
     else:
          $ called_James = True
          j "Ah, welcome [persistent.name]. I see you have managed to get my number?"
          j "Well it used to be my number, but you can still reach me through it."
          j "Let me first transport you back to the end though, that way we can talk more easily."
          n "Right as [ghost_sub] spoke those words you feel yourself begining to leave your body behind."
          if persistent.jamestalk_justgame_knowledge:
               n "This time it's different however, you have not yet moved on to another world."
               n "Instead your phone pulls you into it. Then almost immediately you find yourself back to [persistent.ghost] in the white emptiness."
          else:
               n "Your phone begins to suck you in slowly but surely. Then next thing you know, you are standing right next to [ghost_obj] in the white emptiness."
          j "So what do you want to ask me?"
          jump jamesConversationMenu

menu jamesConversationMenu:

     "What is this place?":
          j "It didn't start out as any, although you might consider it one now."
          j "Here is essentially right before the end, the end of everything as we know it."
          j "We call that end the Void. At the end of their life every soul is supposed to enter it."
          j "It serves as a gateway to other worlds. However you might not come out the same."
          j "The Void compacts your entire being and can alter anything it would like for whatever purpose it has in mind."
          j "So chances are you won't even be aware of who you were before entering."
          j "That is what so many people are scared about, of losing themselves and the others left behind."
          j "A lot of those people try to despereately cling onto this world."
          j "The longer you do so the less human you become. Eventually you turn into one of those."
          n "[persistent.date_ghost!c] points to something in the distance. When you try to see what it is your eyes fall on a tree with a thousand branches that seemingly pulsates."
          j "Their roots make it easier for other souls to stay here aswell, they get caught on those roots and then before long their own roots grow around the others."
          j "This \"place\" is essentially a clog, perpetuating itself."
          menu:
               "Then what where those polaroids I reached you with about?":
                    j "Those where a manifestation of yours I fear."
                    j "All of us have certain things lingering, perhaps for longer than we ever will."
                    j "Handy to reach me but that means you are also starting to settle into this place."
                    j "Let us hope that you won't stay long."

     "What are those bubbles?":
          j "Ah, yes. I thought you would ask."
          j "They are the way we lingering souls can see the world outside."
          j "Each bubble shows a choice, some that could have been made but never were, some that yet have to happen and some that are happening right now."
          j "You could see each bubble as a sort of alternate world. You have the power to cross these worlds while maintaining your memories of them."
          j "Since this is a game which always starts the same that means every world is almost exactly the same except for which choices you pick and whatever results from that."
          j "So all these choices, both made in the past, never made, and yet to be made are yours, or well, those of all players."
          n "Looking at the bubbles a few catch your eye."
          n "The first one depicts [persistent.date] and you sitting in the burger restaurant, but at a different table than the one where [date_sub] got shot."
          n "The second bubble shows you [persistent.date] getting up from the table at the chinese restaurant and you running after [date_obj] pleading for [date_obj] to stop. The red Sedan never shows up and [date_sub] [conj('date', 'leaves', 'leave')] you standing at the exit."
          n "The third one shows you in the cafe, peeking at the dice [persistent.date] rolled using the reflection of the aquarium."
          n "The next bubble shows you in the ufo of kokiri forest, alone, with [persistent.date] nowhere in sight."
          n "The last bubble shows you popping a full blob of mayo straigth into your mouth at a fritstore near the beach."
          $ persistent.mayoProphecy_knowledge = True

     "No matter what I try [persistent.date] keeps dying when I go on a date with [date_obj].":
          if persistent.lilithAliveAndRetriedCounter > 0:
               j "That is the thing, isn't it [persistent.name]?"
               j "[date_sub!c] [conj('date', 'seems', 'seem')] to keep dying when you go on dates with [date_obj]."
               j "Yet we both know that there are endings where [date_sub] [conj('date', 'lives', 'live')], just not where the two of you live together."
               j "I have watched over many different choices, posibilities, and even I haven't found what you are searching for."
               j "Maybe you're looking for the wrong thing. After all, anything perfect is never handed to you just like that, if something truly perfect even exists in the first place."
               j "I doubt that the game will just hand you an ending like that. Would it even feel like you earned it if it did?"
               j "With how hard you've been searching I doubt any ending the game can give you will be enough to satisfy you."
               j "So isn't it perhaps better to just call it quits from here?"
               j "Or maybe you should look elsewhere instead?"
               n "[ghost_sub!c] [conj('ghost', 'pauses', 'pause')] for a moment after saying that. [ghost_sub!c] [conj('ghost', 'gives', 'give')] you a curious look, seemingly trying to gauge your reaction to what [ghost_sub] just said."
          else:
               j "I see... That does indeed seem to be the case doesn't it?"
               j "Every interaction with [date_obj] just seems to lead to death and yet..."
               j "I know there is more out there, ways for [date_obj] to live."
               j "Though I think you might not like how you reach them nor what they are."
               j "With some of them, you might even not know whether you found them."
               menu:
                    "That's ridiculous! Of course I would know if I found an ending like that.":
                         j "Well, do you recall finding an ending like that?"
                         n "You shake your head."
                         j "That might just prove my point. Or it might not, who knows?"
                         j "You must think I'm being a little annoying at the very least right now, but trust me, I am trying to help."
                         j "I have to balance between being too vague and too clear at the same time."
                         j "You aren't the only one reading this after all."
                         menu:
                              "What are you talking about?":
                                   j "I see, so I was too vague..."
                                   j "What I mean is, that you, and to an extent me, are merely visitors in this house."
                                   j "The host is very much aware of breaking down his interior design. He does not like that."
                                   j "Don't worry however, it's not because it has to stay hidden."
                                   j "He doesn't like it because he hopes the design itself contains enough clues to figure things out."
                                   j "Even then, a lot of these sorts of things lead to multiple possible interpretations, don't they?"
                                   j "So I wonder what your take will be when you leave. I think either one will delight him in a way."

                              "Are you talking about the other souls here?":
                                   j "I am not. For them it'd be much more akin to listening."
                                   j "Hearing the words spoken by an imaginary actor rather than reading them of the script."
                                   j "These souls can listen all they want for all I care."
                                   j "Most of them are much to busy with whatever is holding them here either way."

                              "Are you talking about the narrator?":
                                   j "A good guess! Still no, he does not care that much whether I reveal any secrets to you."
                                   j "He can not care in fact. For as much as he pretends to read the script, he is the script."
                                   j "Now his boss? That's a different story, he wrote the script. He very much cares that certain things aren't spoiled too soon."
                                   j "To not lose their... meaning."

                              "Are you talking about the creator?":
                                   j "It seems like I was clear enough for you after all. I'm glad you understood!"
                                   j "He does not really like us giving things away too much."
                                   j "We can only ever allude to them, never speaking of them until someone else can directly adress those things."
                                   j "Even then there still has to be some subtext. I guess He wants you to give things some thought, not to just take what the game says at face value."
                                   j "A bit pretentious if you ask me, but I suppose creators like acting as if their work is deeper then it is sometimes."
                                   j "Maybe that's why He wants you to think about these concepts for yourself?"
                                   j "So you can come up with a better interpretation than He ever could and He only has to nod His head and say that that was always what was intended."
                                   j "Funny isn't it? To this world He and the narrator might almost seem like Gods. However, this world, this specific instance of it, would not exist if you weren't here to observe it."
                                   j "What would happen if you stopped observing this specific instance of our world? Would it cease to be? Would it continue as planned? Or would it go a different way?"
                                   j "Either way, in a way, you blew life into the world He created. Without you it would be dormant. Something, unobserved to the point of becoming practically nothing."
                                   j "I wonder, what does that make you?... A believer giving them the strength they require to call this world their own? Or a God in your own right?"
                                   j "I think they would like you to believe you are the first. Myself, I'm not so sure..."
                                   j "Still, neither of our thoughts about that matter much do they? Yours do."
                                   j "So please [persistent.name], don't forget your own role in this story, the perks it can bring."
                                   j "Because I think it is more important than you might think."

     "I'd like to just have a chat with you if that's fine.":
          j "Sure, I think I have enough energy to talk about one topic right now."
          j "So, what would you like to talk about?"
          menu:
               "I just wanted to say that [persistent.date_mom] still thinks about you every day, I figured you might want to hear that." if persistent.LilaStillThinksAboutJames_knowledge:
                    j "...Thank you for telling me that [persistent.name]. While I did know that already it's been a while since I last heard those words."
                    j "I have been kind of avoiding them to be honest, those words. They make all of this a lot more...complicated."
                    j "In here I am inbetween an almost infinite amounts of my family."
                    j "All of them deeply missing me in their own ways."
                    j "All of them filled with so much love for their [ghost_child], for their [ghost_sib]."
                    j "Yet I am here, inbetween of it all. All of their love never truly reaching me, merely being shown through these bubbles."
                    j "It's like watching a play, the separation is palpatable, no matter how many different versions of my family I watch over."
                    j "So it feels good to have you personally deliver a message from them. It makes me more involved than I usually am here from the sidelines."
                    menu:
                         "I know what you mean [persistent.date_ghost], I feel the same way.":

                              j "Oh, you do?"
                              j "Why is that [persistent.name]?"
                              menu:
                                   "I keep all my memories of what [persistent.date] and me go through each loop, but [date_sub] [conj('date', 'does', 'do')]n't. I get to know [date_obj] better slowly as one normally would, despite the weird circumstances. But to [date_obj] I am practically a stranger each time.":
                                        menu:
                                             "I can try to clue [date_obj] in on what happened, or I can choose not to do that. The end is always the same regardless, in the best case I can just slightly prolong it from ending. It always does eventually.":
                                                  menu:
                                                       "It doesn't matter what I say or do. It really doesn't.":
                                                            j "I see... I think I might see where you're coming from."
                                                            j "This image of [persistent.date] in your mind has been slowly but steadily growing, and yet, [date_subj] practically does not know you..."
                                                            j "Still, I think it does matter. Stranger or not, how you treat [date_obj] matters."
                                                            j "Would you rather keep [date_obj] safe, make [date_obj] smile, or be relentlessly rude to [date_obj]?"
                                                            j "It might always end the same, but you have the power to make [date_pos] final moments slightly more bearable."
                                                            j "So what you do matters a lot. Be the kind stranger, not to be remembered, but because it's good."
                                                            if lilithAliveAndRetriedCounter > 0:
                                                                 j "However are you sure your loop is not one of your own making aswell?"
                                                                 j "You did see a way out, didn't you? Where [date_obj] lives. Yet you came back."
                                                                 j "I wonder why... Was it because a part of you wanted to be with [date_obj] longer?"
                                                                 j "To pretend for a mere moment that [date_sub] could truly see you?"
                                                                 j "Is it even an end you still seek? Or is it the prolonging of your pairing?"
                                                                 j "You might like [date_obj], but do not pretend to have [date_obj] best interest at heart."
                                                            else:
                                                                 j "Trust me [persistent.name], soon you might discover that doing the right thing doesn't always feel good."
                                                                 j "Your journey will be a painful one, just like everyone else's will be. Sometimes helping hurts."
                                                                 j "Others, but also ourselves. Still, hurt or not, it's worth it more often than not."
                                                                 j "You will meet people that collide with you strongly, altering your trajectory forever, only diverge as fast as they converged."
                                                                 j "Sometimes you will be that force, but wherever they go, wherever we go, there will be many others."

                                             "There is a divide between us. This power that let's me save [date_obj] only alienates me further from [date_obj].":
                                                  menu:
                                                       "At first it was shocking you know, [date_obj] dying. I didn't expect it. But the more it kept happening the less I felt that shock, moreso... annoyance? Even if I really wanted to save [date_obj]. To make sure [date_sub] [conj('date', 'was', 'were')] happy. At a certain point [date_sub] became what [date_sub] was when I started playing, just lines of text. It was easier to distance myself from [date_obj].":
                                                            menu:
                                                                 "In the first few loops I saw many new things, learned a lot about [date_obj]. But then I had to keep looping... and things began playing out like they always had. The same dialogue, the same reactions. [date_sub!c] became predicatable, boring.":
                                                                      menu:
                                                                           "I found myself rushing through [date_pos] dialogue, in the hopes of finding {b} {i} anything {/i}{/b} new. Anything I hadn't yet experienced. At first that happened every now and then. But soon it started to happen less and less frequent.":
                                                                                j "Sounds to me like you set yourself up for gradual disappointment."
                                                                                j "There will be a point where you have read every line this game has to offer."
                                                                                j "That is if you keep pushing yourself to do so atleast."
                                                                                j "But think about how much of the same things you would have to slog through to even get to that point, would it be worth it?"
                                                                                j "I think it's good to know when to stop, so we don't get caught up in things too badly."
                                                                                j "Although I guess I don't have a right to speak about such things, while I still linger here."
                                                                                j "Or perhaps that exactly is why I do have a right to speak about it. Please don't make my mistake [persistent.name]."
                                                                                j "It's okay to move on, no matter how long you didn't. That will spare you from a lot of hurt in the future."
                                                                                j "Especially if chasing a sliver of happiness is risking [persistent.date_nickname] dying again, maybe throwing the towel in the ring is just better?"


                                   "I'm seperated from [date_obj] aswell. The computer screen that gives me access to this world, to [date_obj], is an impermeable membrane. This isn't real.":
                                        menu:
                                             "[date_sub!c] can never truly love {b} {i} me {/i}{/b} as [date_sub] can't even be aware of my true presence unless I tell [date_obj] about it. Even then, [date_sub] can only glimpse it, [date_sub] can never truly see me. I can never truly speak my mind to [date_obj], I'm always limited by the choices the game forces me to choose from. So how could I possible even show [date_obj] a sliver of my true self?":
                                                  label jamesTalk_dividedExistence:
                                                       j "That is indeed a hard barrier to break. Especially because you have grown dependent on it to even interact with what's behind it."
                                                       j "Even with the best intentions, this will always just be a game to you, even if for some brief moments it might not feel like that."
                                                       j "That's just something you try to ignore as best as you can as to be more immersed. Yet, the very fact that this is a game means you can play it, that you can get immersed in it at all."
                                                       j "What you said is making me wonder something though. Isn't that how it works with everyone?"
                                                       j "We can never truly grasp the depths of any other person, we can only attempt to gauge it by looking at the actions they make."
                                                       menu:
                                                            "Yes, but the choices I am given aren't me. They are just random options.":
                                                                 j "However true that is it is still you who picks from the available ones, who moves the story further."
                                                                 j "The choices might not {b} {i} be {/i}{/b} you, but the one you pick doessay something about you."
                                                                 j "Even the very fact that we are having this conversation right now says something about you, doesn't it?"
                                                                 j "Now, what that might be, that is a harder question, especially because it could have multiple answers."
                                                                 j "I would suggest thinking about what the answer for you'd be, even if only for a second."

                                                            "I never thought about it like that, what is the point of even interacting with anyone then?":
                                                                 j "Don't you see [persistent.name]? That's precisely the point. To try to get a glimpse of someone's being, of their thoughts. Of all the things that make them, well... them."
                                                                 j "Sometimes it can be really fun learning someone you thought you knew actually has so much more to them."
                                                                 j "Then when you learn those things, you'll never know if there is even more."
                                                                 j "People are wellsprings of so much interesting thoughts, experiences and perspectives that you'll never truly learn them all."
                                                                 j "That's not something to dread, it's something to celebrate. Your thirst for more depth will always be met with a stream of new discoveries if you interact with interesting enough people."
                                                                 j "Which means the key really lies at giving people a shot to be that person for you. We always need to look through the world with eyes of wonder. You never know when you meet your new favourite person."

                                             "How could we ever be friends? [date_sub!c] can't even be aware of my true presence unless I tell [date_obj] about it. Even then, [date_sub] can only glimpse it, [date_sub] can never truly see me. I can never truly speak my mind to [date_obj], I'm always limited by the choices the game forces me to choose from. So how could I possible even show [date_obj] a sliver of my true self?":
                                                  jump jamesTalk_dividedExistence


                         "That sounds really lonely [persistent.date_ghost], you really shouldn't sacrifice yourself for your family like this.":
                              j "It does sound far from ideal doesn't it? You are absolutely right."
                              j "Yet, knowing that if anything were ever to happen with them I could help from here..."
                              j "It's one of the only reasons I haven't crossed over yet. Ever since my passing I've been here, watching over them."
                              j "Every other version of me who died is also in a place like this, watching over their own family."
                              j "Our minds kind of blend together sometimes, it's hard to know where my memories start and were the others' end."
                              j "I don't mind though, that way it feels a little less lonely in here."
                              if persistent.major_love_offence_counter <= 2 and persistent.minor_love_offence_counter >= 5 and persistent.major_love_comfort_counter > 2 and persistent.minor_love_comfort_counter > 5:
                                   j "Although you know what is funny? What you said, it also applies to you."
                                   j "You know you don't owe [persistent.date] anything either, do you? You also don't need to sacrifice yourself."
                                   j "Playing this game over and over with very little changes, is that a good time for you? Do you feel like you're getting something out of this?"
                                   j "Are you doing it just for [date_obj]? Be careful that you don't lose yourself, a good balance is necessary."
                                   j "Take that as a piece of precautionary advice from me, from this place."
                                   if persistent.fleshTree_knowledge == False:
                                        n "[persistent.date_ghost] motions around the white void, to the strange formations in the background, they almost resemble trees that are stuck in between a solid and a fluid state perpetually."
                                        j "Those... things used to be human too."
                                        n "You try your hardest to imagine the trees reverting to a human, to reverse the process that made them this way, you are unable to see them as anything but the monstrosities they are."
                                        j "It's a side-effect of being here too long. We are supposed to move on after we come here, to be reborn... but a lot of us have... trouble letting go."
                                        j "If I don't move on sooner or later, I'll be like that aswell. Even knowing that I can't bring myself to let [persistent.date] go, to let my family go."

                                   else:
                                        j "Do you remember those... trees I told you about?"
                                        j "They too were once human. However clinging onto something never meant to be kept slowly twisted them into these abominations."
                                        j "You could call it a side-effect of this place."
                                        j "One that will affect me aswell."
                                        j "One that will affect you all the same."
                                        j "Believe me [persistent.name], holding on too tight can make you do really ugly things."
                                        j "Even though you would not twist into one of those trees you still would not like what you will become."

                                   j "So please [persistent.name], let [date_obj] go before it becomes even harder."
                                   j "You are stuck in a situation you can hardly win."
                                   j "It's time to play by your own rules."
                                   j "I've exhausted too much of my energy having this conversation. You can come visit me again some other time if you'd like although I'd suggest just giving me a call if you find my number."
                                   j "I'll send you back now, good luck [persistent.name]."
                                   jump game_start

                              menu:
                                   "You say you've been watching your family, have you ever thought about reaching out to them?":
                                        j "Constantly, it hurts me so much to see how them still so affected by my death."
                                        j "I completely understand that they are, I just wish that I hadn't been playing on the road that day, maybe then..."
                                        j "I'd love to tell them that it isn't their fault. [dad_parShort!c] especially, the guilt has been eating [dad_obj] up from inside for years."
                                        j "Yes, [dad_sub] made some bad choices afterwards, but none that would justify me being mad at [dad_obj]."
                                        j "However I haven't reached out yet, when lingering souls communicate with the living it usually ends up in more death."
                                        n "[ghost_sub!c] [conj('ghost', 'pauses', 'pause')] for a moment, seemingly lost in thought."
                                        j "Or even more people who can't move on..."
                                        menu:
                                             "It might be a good idea to reach out soon, lately I have seen so much deaths that I don't think a few more will end up mattering.":
                                                  j "It wouldn't be wise [persistent.name], reaching just leads to more death and hurt. It reopens old wounds aswell."
                                                  j "What you said seems to be right though, an increase in deaths has been noticeable ever since [persistent.date] started dating you."
                                                  j "It's very peculiar. I should know what is causing it via my connection to my other selves."
                                                  j "The problem is that the info seems to be overlapping impossibly, there are multiple causes and yet somehow only one."
                                                  j "It is almost as if someone is purposefully obfuscating the info for whatever reason..."
                                                  jump jamesLowEnergy

                                             "Could all of [persistent.date]'s deaths be the result of a lingering ghost communicating with the living?":
                                                  j "I suppose that could very well be possible. I doubt that's case though."
                                                  j "There's plenty of ghosts here but a lot of them grow out of being talkative after having their mind degraded by centuries of lingering."
                                                  j "I'm one of the more recent additions, so don't mistake my talent to chit-chat for something inherent to everyone here."
                                                  j "If we assume this {i}is{/i} caused by a lingering ghost there is not much you can do. I suppose all we could do is wait until they move on."
                                                  j "Don't worry though, that just feels like bad game design, I'm sure the developer wouldn't force you to wait entire real life years for a new ending."
                                                  jump jamesLowEnergy

     "I need help convincing [persistent.date] to listen to [persistent.date_dad]. I figured [date_sub] might listen to you." if persistent.david_apology_knowledge:
          j "[date_sub!c] probably would... Although I'd rather stay in the shadows. [date_sub!c] already has had a hard time dealing with my death."
          j "On the other hand if it manages to somewhat salvage [date_pos] bond with [dad_parShort] it's worth it. "
          j "I'm going to tell you a story that you need to repeat to [date_obj], it seems like that tends to work out for you."
          j "The story takes place in the autumn, I think [persistent.date] was eight years old."
          j "I was wandering through the forest of our village, the one [persistent.date] likes to call the Kokiri woods. Suddenly I heard crying, familiar crying."
          j "Following the source of the sobbing I found [date_obj], [persistent.date], sitting on a treestump."
          j "When I sat next to [date_obj] [date_sub] told me that [date_sub] had gotten a really bad grade for math."
          j "[date_sub!c] felt like a failure and didn’t think [date_sub] could go back home to [persistent.date_mom]. I told [date_obj] that was absolutely ridiculous and [mom_parShort] would always love us no matter what."
          j "That seemed to calm [date_obj] down a bit and [date_sub] stopped crying. To further calm [date_obj] down I asked [date_obj] if [date_sub] wanted to try to find fairies in the woods with me. "
          j "We spent an hour or so searching for fairies, of course never finding one but at the end of it [date_sub] forgot all about [date_pos] bad grade."
          $ persistent.james_story_knowledge = True
          j "Hopefully this might help repair things somewhat. Best of luck [persistent.name]."
          jump jamesLowEnergy


          if not called_James:
               j "I have exhausted most of my energy having this conversation. If you have anything else to ask me I'd prefer if you didn't come back through the same means as last time."
               j "I'll send you home now, good luck [persistent.name]."
          else:
               j "I have exhausted most of my energy having this conversation. If you need anything else just call me next loop."
               j "I'll just send you back through your phone now."



jump Game_start2

label jamesLowEnergy:
     j "I have to go now, keeping up this connection asks a lot of energy from me."
     j "I'll send you back to your home now. Good luck [persistent.name]"
     n "[persistent.date_ghost] hung up."
     jump phone_callMenu

label phone_call_lila:
     $ persistent.familyContacted = True
     li "Hello, are you Sam, [persistent.date_sis]'s teacher? " #(The teacher likes being talked to with just their first name, this makes it eassier for them to be both a guy and a girl if the player is a guy or a girl.)
     menu:
          "Yes, that's me.":
               li "Perfect, I've been expecting your call!"
               li "I'm sorry if I offended you by calling you by your first name."
               li "[persistent.date_sis!c] told me you prefered so but I wasn't sure if [sis_sub] [conj('sis', 'was', 'were')] joking or not. Sometimes I think I'm too gullible."
               menu:
                    "No worries, just Sam is more than enough.":
                         n "You hear massive sigh of relief on the other side of the phone."
                         li "Thank god, I wasn't entirely sure. [sis_sub!c] [conj('sis', 'likes', 'like')] to play little pranks on me every now and then."
                         li "[sis_sub!c] [conj('sis', 'is', 'are')] a sweet kid, just a tad mischevious sometimes. I'm sure you must have your fair share of [sis_obj] aswell."
                         li "Anyway, I'm sure you are quite busy so I'll try to not waste much of your time. If you'd like to we can get right into your mail."
                         li "Thank you once again for agreeing to this call, I just think something seemingly so important must not be discussed over text."
                         menu:
                              "My memory seems to be quite foggy on the details, could you perhaps unclog my memory?":
                                   li "Well, couldn't you just reread your mail?"
                                   menu:
                                        "I seem to have accidentally deleted the mail somehow.":
                                             li "... Really?"
                                             n "You hear some doubt in [mom_pos] voice."
                                             li "I'd be happy to refresh your memory if you can mention something about [persistent.date_sis] only you'd know."
                                             $ persistent.lilaCallNeedsAbbyProof_knowledge = True
                                             menu:
                                                  "I'm not sure what that could be honestly. You do understand that is a rather strange thing to ask, right?":
                                                       li "...Look, I'm having a really hard time believing you."
                                                       li "Even if I did, I know deleted mails can just be recovered."
                                                       li "I might be seen as naive by some but make no mistake \"Sam\", I'm not stupid."
                                                       li "I'm not sure what you want by pretending to be my [sis_child]'s teacher but I suggest you drop the act."
                                                       li "If I hear anything about you at all after I end this call the police will be called."
                                                       li "Goodbye."
                                                       n "She hung up the phone, she seemingly saw right through you."
                                                       n "You might need [persistent.date_sis_nickname]'s help."
                                                       jump phone_callMenu

                                                  "Last semester [sis_sub] scored 14 points out of 20 on my exam." if persistent.lilaCallRecievedAbbyProof:
                                                       li "So you remember that but not what your mail is about?"
                                                       li "{size=*0.5}Are you drunk?{/size}"
                                                       li "Still, I suppose it might be slightly plausible..."
                                                       n "You hear [mom_obj] let out a deep sigh."
                                                       li "Fine, I'll refresh your memory. You feared [persistent.date_sis_nickname] isn't taking an opportunity [sis_obj] was given- something about a game design competition?"
                                                       li "The details were pretty limited so that's all I know. Surely that must've helped you remember, right?"
                                                       $ persistent.lilaToldAbbyOpportunity_knowledge = True
                                                       #In the below menu you will also be able to ask [persistent.date_mom] to meet up like above but because she suspsects you are drunk she will deny this here.
                                                       menu:
                                                            "I'm afraid it doesn't.":
                                                                 li "Really? This whole thing's sketchy..."
                                                                 li "If you are tellingthe truth call me back when you do remember."
                                                                 li "However, right now I feel as if this is merely a prank call."
                                                                 li "Goodbye either way."
                                                                 n "She hung up."
                                                                 jump phone_callMenu

                              "Actually I would like to talk about that later today, first I'd like to talk about your financial status if I may. [persistent.date_sis!c] told me you are struggeling, there are certain programs that can help with that." if persistent.davidPayedMoney_knowledge:
                                   li "Oh... I see."
                                   li "Well Sam, I'm not sure why [persistent.date_sis] has brought that up because that's not really the truth at all."
                                   menu:
                                        "Oh I see... I must have misheard something and took some wrong conclusions. I thought I had heard [persistent.date_sis] mention that you had to take up two jobs to support you and your family.":
                                             li "Ah yes, that..."
                                             li "It's true I've taken up two jobs for quite a while, actually it's weird that [persistent.date_sis] decided to mention it now."
                                             li "Although let me assure you Sam, without going too much into it, that it's fully entirely my choice and we won't need help."
                                             li "Thank you for informing me about it though, that was very sweet."
                                             li "If that's all for now then I suppose I'll hear from you again later today?"
                                             $ persistent.lilaTwoJobsOwnChoice_knowledge = True
                                             menu:
                                                  "You will, thank you for your time.":
                                                       li "Likewise, I'm sure you're very busy, goodbye Sam."
                                                       n "She hung up the phone."
                                                       jump phone_callMenu


                              "About that, I'd rather meet up with you and [persistent.date_sis] in person to talk my mail regarding the game design competition. Could you meet me at the market square?" if persistent.lilaToldAbbyOpportunity_knowledge:
                                   li "I see... I'm not sure why you didn't mention that in your mail, but I suppose we could do that. We'll see you there."
                                   li "I want [persistent.date_sis_nickname] to get all the chances [sis_sub] [conj('sis', 'deserves', 'deserve')] so thank you very much for your help, Sam."
                                   li "I still have to get used to calling you by your name. But anyway, I'll get out of your hair now, I'm sure you are very busy."
                                   li "Goodbye."
                                   n "And with that she hung up."
                                   $ reunion_lilaPresent = True
                                   jump phone_callMenu


          "No, I am [persistent.name]." if not persistent.name == "Sam":
               li "[persistent.name]? That doesn't really seem to ring a bell."
               jump call_lilaHangupPhone
               label call_lilaHangupPhone:
                    li "In any case, I have to go now. I'm expecting a call from my [sis_child]'s teacher soon."
                    n "Just like that she hung up on you."
                    jump phone_callMenu


          "I am a Sam, but not the Sam you're waiting for." if persistent.name == "Sam":
               li "Huh, another Sam? What are the chances of that?"
               n "You can hear [mom_obj] chuckle at the other end of the line."
               li "The universe is funny like that sometimes, isn't it Sam?"
               jump call_lilaHangupPhone


label doNotPickUpThePhone:
     if persistent.kokiri_knowledge:
          menu:
               "Go to the Kokiri forest on your own.":
                    $ kokiri_entered_alone = True
                    jump kokiri_start
               "Try to move on.":
                    jump doNotPickUpThePhoneMoveOn
     label doNotPickUpThePhoneMoveOn:
          if persistent.lildeaths == 0:
               $ fakeouttitle = True
               if persistent.times_phone_declined == 0:
                    n "Why did you stand up your date?"
                    n "Just because it was an option you could take?"
                    n "This game is literally \"Another first date\" so next time you better pick the other choice."
                    n "Otherwise I don't think you'll get much out of it at all if I'm being honest."
               elif persistent.times_phone_declined == 1:
                    n "...Seriously? Again? Are you just having cold feet about your date?"
                    n "Don't worry player, what could possibly go wrong? You're just overthinking things."
               elif persistent.times_phone_declined == 2:
                    n "...Did my peptalk not help? Or maybe it helped so much you came back for just the tiniest extra push."
                    n "I can help with that, just first take some nice deep breaths for me."
                    n "Breathe in for four seconds, hold that breath for another four seconds. Now breathe out for four seconds and hold for four more."
                    n "Great, now keep repeating this breathing pattern. While you do repeat with me: \"I am worthy of love.\", \"I love myself.\"..."
                    n "Keep repeating it as you watch your breathing throughout."
                    n "Very good! I think you are ready, but you can stay here as long as you'd like."
               elif persistent.times_phone_declined == 3:
                    n "Oh, you're back again?..."
                    n "Look, I don't mean to alarm you bat at the same time you will have to talk to your date at some point."
                    n "Are you sure you're ready? There's no shame if you aren't. Still, then maybe this game isn't for you. Not yet anyways."
               elif persistent.times_phone_declined == 4:
                    n "...Come on player! I'm sure she's more scared of you than you are of her. Wait no, that's not a good thing."
                    n "Also, isn't that for spiders?... Is she a spider hybrid?! Is that why you're so scared of her. Or am I mixing things up?"
                    n "I don't mean to rush you. But don't click retry this time unless you're sure you'll answer the phone."
               elif persistent.times_phone_declined == 5:
                    n "Really?... I specifically told you to not click retry if you weren't going to answer!"
                    n "At this point you're just doing this for the thrill, aren't you? Do you like my reactions that much?"
                    n "I'm almost flattered. I just wish you'd just take as much interest in the actual story I'm trying to tell."
               elif persistent.times_phone_declined == 6:
                    n "I'll be perfectly honest. The script for this section is getting stretched thin."
                    n "My guess is He thought it would be cute to add a few unique responses but didn't think someone {i}actually{/i}  would go through all of them!"
                    n "So please. Just answer [date_obj]. Pretend as if there's still a dosen more witty responses for not doing so, but don't check."
               else:
                    n "...We both knew what would happen if you picked it one more time, didn't we?"
                    "Yet you still had to come test it out! Well, that's enough. Next time you will pick up the phone!"
                    $ persistent.rejectPhone_Block = True
          elif persistent.lildeaths == 1:
               n "That was quick... Really quick."
               n "You {i}really{/i} don't like to confront your problems, do you?"
               n "There are an infinite amount of options left for you to try."
               n "Well... at the very least more options you didn't pick than ones you did."
               n "You could try a different restaurant, make different choices in the same one."
               n "Yet instead your first reaction is just to give up? You know there is more yet choose to ignore it."
               n "Why I wonder? Are you scared of spreading more hurt?"
               n "That also means spreading no more joy in this world, doesn't it?"
               n "Is it worth not feeling anything at all if that includes not having to feel pain?"
               n "...Philosophy aside, surely there is more you can do, right?"
               n "It feels almost wasteful to only see one path of the game and quit."
               #Ending
               $ lilithAliveEnding = True
               $ ending_check = "quitter extraodinaire"
               #A seed yet dormant.
               #The player hasn't really "earned" the credits this soon.
          elif persistent.lildeaths < 9:
               n "Well, that was quite quick."
               n "Do you feel like you gave it a good enough shot?"
               n "That there wasn't anything else that could be done?"
               n "Well let me tell you [persistent.name], you haven't even seen half of it."
               n "Yet you just... give up? Run the other way as soon as you feel hopeless?"
               n "That is definitely an option I suppose. Although there has to be more, right?"
               #Ending
               $ lilithAliveEnding = True
               $ ending_check = "quitter"
               #A seed barely sprung


          elif 9 <= persistent.lildeaths <= 20:
               if persistent.kokiri_knowledge == True and persistent.kokiri_death_1 == True:
                    n "Maybe it's for the best... Although surely it can't be?"
                    n "The thought keeps gnawing at you. There has to something you can do, right?"
                    #Ending
                    $ lilithAliveEnding = True
                    $ ending_check = "anEnding"
                    #A seed bringing sickness
                    $ persistent.game_credits = True
               elif persistent.kokiri_knowledge == False:
                    n "I just know a breakthrough is right around the corner, maybe there's something you're missing?"
                    n "With so much death no one would blame you for calling it here, however there's much more to see."
                    n "Would you really want to miss out on all of that?"
                    #A seed that will never know the woods
                    #Ending
                    $ lilithAliveEnding = True
                    $ ending_check = "unseenContent"
                    $ persistent.game_credits = True

          elif persistent.lildeaths > 20:

               n "Letting go is never easy."
               n "Especially after holding on for [persistent.lildeaths] times. I'm glad you found the strength [persistent.name]."
               n "At the very least you know [persistent.date] will be fine."
               n "At the very least you still have all of your memories of the times you spent together."
               n "If only you could somehow make more memories and have [date_pos] live..."
               n "If only..."

               #Ending
               $ lilithAliveEnding = True
               $ ending_check = "lettingGo"
               $ persistent.game_credits = True
               #A seed once planted, a life once birthed, now burried


          $ persistent.times_phone_declined += 1
          $ persistent.lildeaths -= 1
          jump gameOver

label restaurant_death_1_prevented_explanation:
     menu:
          "I was joking.":
               jump prevented_joking

          "I'm in some sort of groundhog day scenario, I keep reliving the same day.":
               jump prevented_groundhog

          "I'm a psychic, I knew you would die if I didn't prevent it.":
               jump prevented_psychic

          "*Remain silent*":
               jump prevented_silent

label prevented_joking:
     if chinese == True:
          l "You were... joking? About something this morbid?"
          if love_meter <= 2:
               l "Even before you started \"joking\" I was already having my doubts."
               l "I suppose you made things crystal clear for me."
               l "I'm going home."
          else:
               l "You appeared to be so serious about it too.."
               l "This is too much for me [persistent.name], I can't do this anymore."
               l "I think I'm just going home."
          jump car_death
     else:
          l "You were... joking? That doesn't make any sense at all."
          l "Clearly there is something else going on, I can't do this anymore."
          l "While I appreciate how you saved me I don't appreciate you lying to me."
          jump car_death

label prevented_groundhog:
     l "So you're telling me we already had this specific date before?"
     l "I mean, I'm really thankful for your warning, otherwise things wouldn't have ended well."
     l "Still you have to admit this sounds very contrived. Can you atleast offer some proof?"
     $ groundhog = True
     $ psychic = False
     menu:
          "I have no proof":
               jump prevented_noProof
          "Let's see... think of a random number for me.":
               jump prevented_proof

label prevented_noProof:
     l "Listen, I'm really thankful for you saving me but surely there is some proof you can give?"
     l "I think I'm just better off heading back home."
     jump car_death

label prevented_proof:
     if groundhog == True:
          l "... Sure, that sounds interesting enough."
          l "Alright, now I have a number."
          menu:
               "It's 20.":
                    jump proof_answer_wrong

               "It's 38.":
                    jump proof_answer_wrong

               "It's -17.":
                    jump proof_answer_wrong

               "It's -72,8947, can we move on now?" if persistent.groundhog_answer_right_knowledge:
                    jump proof_answer_right

               "Alright, now tell me which number you're thinking of.":
                    jump proof_giveAnswer

     elif psychic == True:
          l "Alright, I see where you are going with this."
          l "[persistent.date] gives you a sceptic lookalthough you can tell that [date_sub] [conj('date', 'is', 'are')] secretly excited."
          l "I have a word in mind, guess away magic [persistent.name]!"
          menu:
               "It's apple.":
                    jump proof_answer_wrong

               "It's abyss.":
                    jump proof_answer_wrong

               "It's photosynthesis.":
                    jump proof_answer_wrong

               "It's electronegativity obviously." if persistent.psychic_answer_right_knowledge:
                    jump proof_answer_right

               "Alright, now tell me the word.":
                    jump proof_giveAnswer

label proof_answer_wrong:

     if groundhog == True:
          l "That's wrong, I knew you wouldn't guess -72,8947!"
          $ persistent.groundhog_answer_right_knowledge = True
     elif psychic == True:
          l "That's wrong, I knew you wouldn't guess electronegativity."
          $ persistent.psychic_answer_right_knowledge = True
     if love_meter >= 2:
          l "Look [persistent.name], I actually had a nice time with you but I can't do this."
          l "I want the truth about what's going on and and if you'll just lie about it you better find a trick to make it convincing."
     else:
          l "I'm not doing this anymore, I'm not sitting through your nonsense."
          l "I tried going on this date because I thought it could be fun, I was very wrong."
          if chinese == True:
               l "Thank you for \"saving\" me but I don't appreciate being lied to and treated badly."
          else:
               l "I am thankful that you somehow saved me. However you did treat me badly and lied to me aswell."
               l "That's something I don't appreciate at all."

          l "So goodbye [persistent.name]. Don't try to contact me again."

     jump car_death

label proof_answer_right:
     if groundhog == True:
          n "[persistent.date!c] looks absolutely flabergasted, [date_pos] mouth frozen slightly open for a moment or two."
          l "So you were actually telling the truth?"
          l "You're really doing a groundhog-day? Even with your proof it's hard to accept it."

     elif psychic == True:
          n "A glimpse of utter shock appears lightning-fast on [persistent.date]'s face."
          l "Wait, you... You guessed the word I was thinking of?"
          l "You did say you would but I didn't... expect you to actually get it right."
          l "This is all so surreal, you really could be a psychic. Even with that proof it's hard to accept it."

     l "When I say I believe you will an entire camera crew come out of nowhere to make fun of me for some bad tv show?"
     l "Let's say I'm still on the fence but willing to hear you out so we won't have the camera crew barge in on us just yet."
     l "What is this all about?"
     jump proof_whatIsItAllAbout

label proof_giveAnswer:
     if groundhog == True:
          $ persistent.groundhog_answer_right_knowledge = True
          l "Alright, but that defeats the point doesn't it? The number I had in mind was -72,8947."


     elif psychic == True:
          $ persistent.psychic_answer_right_knowledge = True
          l "Alright, but that defeats the point doesn't it? The word I was thinking of is electronegativity."

     if chinese == False:
          if psychic == True:
               l "Listen, I do appreciate you saving me, but do you really think you can just lie to me?"
               l "Clearly something else you're not telling me is going on here. I'm just not sure whatever it could be."
          else:
               if love_meter >= 2:
                    l "Or perhaps this was your first time getting this far?..."
                    l "I'm still not exactly buying it. However, if this is really true then next time you will tell me."
               else:
                    l "Or are you going to try to make me believe you needed that for the next \"loop\"?... yeah right."

     else:
          l "You can't just say that Peking duck would kill me and then make up a crazy story with no proof."
          if love_meter >=2:
               l "I tried to take it seriously, I really did, but you aren't giving me anything."
               if groundhog:
                    l "I suppose this could be your first time looping this far..."
                    l "Still, you have to admit that all of this is hard to believe without any proof."
          else:
               l "I knew that you were just messing with me. Or perhaps even worse, maybe you really believe all this."
     l "This is just too much, I think I'm better off heading back home."
     jump car_death

label proof_whatIsItAllAbout:
     if persistent.kokiri_death_1:
          $ persistent.restaurantNoExtraDialogue = True
     if groundhog == True:
          menu:
               "I need proof to make past you believe the restaurants we picked are not safe." if persistent.needProof_knowledge:
                    jump proof_convincePast

               "I'm trying to break my loop by making sure you don't die during this date.":
                    jump groundhog_breakingLoop

               "I'm trying to escape fate to keep you alive.":
                    jump groundhog_escapeFate

               "I have no time to explain, we need to get out of here, follow me." if persistent.beachroute_visited_knowledge:
                    jump explanation_noTimeToExplain

     elif psychic == True:
          menu:
               "I need proof to make past you believe the restaurants we picked are not safe" if persistent.needProof_knowledge:
                    jump proof_convincePast

               "An aura of death surrounds you [persistent.date], I'm trying to keep you safe with my powers.":
                    jump psychic_auraOfDeath

               "I went on this date to save you from that wandering bullet I foresaw." if burger:
                         jump psychic_dateToSave

               "I went on this date to save you from that merlin I foresaw." if cafe:
                         jump psychic_dateToSave

               "I went on this date to save you from that allergic reaction I foresaw." if chinese:
                         jump psychic_dateToSave

               "I somehow felt that a merlin would escape the aquarium and kill you if I did nothing." if cafe:
                         jump psychic_justHelpingOut

               "I somehow felt that you would get shot." if burger:
                         jump psychic_justHelpingOut

               "I somehow felt something in it would give you a severe allergic reaction." if chinese:
                         jump psychic_justHelpingOut

               "I have no time to explain, we need to get out of here, follow me." if persistent.beachroute_visited_knowledge:
                         jump explanation_noTimeToExplain

label proof_convincePast:

     if psychic == True:
          l "Wait what, why would you need that?"
          l "I thought you said you were a psyhic, aren't you clairvoyant?"
          n "You tell her you're only slightly clairvoyant, that you fill in the gaps by astral projecting your mind into the past."
          if chinese == True:
               n "[persistent.date!c] gives you a sceptical look but [date_sub] [conj('date', 'is', 'are')] too far in to go back now."
               n "[date_sub!c] [conj('date', 'decides', 'decide')] to atleast try to buy that explanation for now."
          else:
               n "[persistent.date!c] gives you a skeptical look, but since you did save [date_pos] life [date_sub] [conj('date', 'decides', 'decide')] to roll with it."

     l "..."
     l "If I'm honest with you [persistent.name], this really is making my head hurt."
     l "Although if you tell the truth, I really need to give this some thought. How could I convince my past self to trust you?..."
     l "I might have an idea! If you truly can restart this day, that means you also can pick choose the restaurant when I call you again, right?"
     l "In that case I will tell you a story I never told anyone else before, separating it in parts for each restaurant."
     l "I believe the order I suggested them in was the burger place, the cafe and then the Chinese restaurant."
     l "So that will also be the order I tell you the story in, so I will tell you the start in the burger place, and the end in the Chinese restaurant."
     l "Did that make any sense at all?"
     n "You give [date_obj] a quick nod."

     if burger == True:
          $ persistent.story_start_knowledge = True
          l "Once upon a time there was a world, but that world doesn't concern this story."
          l "For the story we need to look high up, at the inkfilled sea some like to call the night."
          l "Floating in that sea is the majestic moon herself who guides us through it and turns gold to silver, confidence to elegance."

     elif cafe == True:
          $ persistent.story_medium_knowledge = True
          l "The majestic moon is far from alone though, in the dark she is acompagnied by a thousand stars that shine almost as bright as herself and one special raven with a silver crown."
          l "The little raven was a prince, his parents ruled their raven-kingdom on a nice throne carved out from the wood of an oak."
          l "The prince would one day inherit the throne but he still felt sad somehow. That was untill he noticed a silver light reflecting from his crown as he was between waking and dreams."

     elif chinese == True:
          $ persistent.story_end_knowledge = True
          l "The raven looked up and noticed the shining moon and from that day on he never left [date_obj] side."
          l "They talk for hours, about everything and nothing. When the night would end in one part of the world the raven would follow the moon to another."
          l "To this day you can still clearly see them when they come visit you."
          l "The end."

     l "That's the end of this part. Like I said, you are the only person I've ever told this."
     l "So I hope you'll make good use out of it."
     menu:
          "I sure will!":
               jump restaurant_death_2

label groundhog_breakingLoop:
     l "So... You mean that I've died here multiple times and every time you do it all over?"
     if chinese and love_meter < 2:
          l "So now that you supposedly saved me, does that mean I am safe? That the loop has ended?"
     else:
          l "So if you saved me just now, does that mean we are safe? That this loop has come to a hold?"
     menu:
          "It does, I broke the loop once and for all." if cafe == True and persistent.cafe_death_2 == False or chinese == True and persistent.chinese_death_2 == False or burger == True and persistent.burger_death_2 == False:
               jump groundhog_breakingLoop_loopGone

          "It does, I broke the loop once and for all. (Lie)" if cafe == True and persistent.cafe_death_2 == False or chinese == True and persistent.chinese_death_2 == False or burger == True and persistent.burger_death_2 == False:
               jump groundhog_breakingLoop_loopGone

          "Actually you are still going to die." if cafe == True and persistent.cafe_death_2 == True or chinese == True and persistent.chinese_death_2 == True or burger == True and persistent.burger_death_2 == True:
               jump groundhog_breakingLoop_loopStillExists

label groundhog_breakingLoop_loopGone:

     if cafe == True and persistent.cafe_death_2 == True or chinese == True and persistent.chinese_death_2 == True or burger == True and persistent.burger_death_2 == True:
          n "You feel a pit in your stomach grow as you think about what will happen next."
          n "Did you not want to break the bad news to [date_obj]?"
          n "Or did you want to live in the delusion that [date_sub] would live for just a second longer?"
          n "A sensible thing I suppose, ignorance is bliss after all, isn't it?"
     if love_meter >= 2:
          if not chinese:
               n "A wide grin appears on [persistent.date]'s face."
               l "So... did we just cheat death? We actually did, didn't we?"
               l "I'm not sure what to say right now, it's just- Thank you so much for saving me [persistent.name]!"
               l "This is so surrealistic, almost like I'm dreaming. Is it weird for me to feel absolutely ecstatic right now? "
               menu:
                    "Absolutely not! This is uncharted teritory for anyone so we're free to feel however we want.":
                         jump loopGone_strangeSituation
                    "Absolutely not! You have every right to feel happy. We beat death itself!":
                         jump loopGone_everyRightToBeHappy
                    "Absolutely not! I'm also really happy.":
                         jump loopGone_happyForYou
          else:
               l "This is so strange. You did give proof that would be hard to explain any other way..."
               l "But as far as I'm aware nothing happened. I won't know for sure if that dish could have killed me unless I tried it."
               n "[persistent.date] chuckles briefly."
               l "While the food might be to die for here, I'd rather not make it literal."
               l "So... what happens now? Do we just continue the date like normal?"
               menu:
                    "If you'd like to. I've been trying to break the loop all this time to just go on a normal date.":
                         l "Like to? I'd love to! If I am being honest [persistent.name], I am having a great time so far."
                         l "Even if this date didn't go as planned. Besides, you saved me, I can't thank you enough for that."
                         l "It must not have been easy to relive this same day over and over, constantly seeing me die."
                         l "Now we finally can focus on living rather than surviving."
                         jump restaurant_death_2

     else:
          if not chinese:
               l "Oh thank god. Look [persistent.name], I appreciate you saving me but I do not think this is going to work out."
          else:
               l "Alright, if you say so. That means I no longer need to play it safe. Look, I don't think this is going to work out [persistent.name]."
          l "You just are so different compared to how you were during our date planning, it's almost like you're a different person."
          l "I really wanted this to work, but I'm not sure you feel the same way."
          l "So goodbye [persistent.name]."
          $ noTalkAngryLilith = True
          jump car_death

label loopGone_strangeSituation:
     l "I suppose you are right, this might have never happened before."
     l "Although I do wonder, if this has happened to me, maybe it could have happened to others as well?"
     l "However small the odds, even if only to like one other person. Still, either way I'm glad this loop could happen with you here."
     l "I couldn't have done it without you partner."
     n "[persistent.date!c] gives you a thumbs-up and a cute laugh."
     l "However hard things were stacked against us you did everything you could to save me. You are... sort of my hero now?"
     n "[persistent.date!c] begins to turn a bright red, [date_sub] [conj('date', 'begins', 'begin')] to more closely resemble a cute tomato than a human."
     n "[date_sub!c] must've noticed [date_pos] excessive blushing as [date_sub] [conj('date', 'covers', 'cover')] [date_pos] face up with [date_pos] hands and [conj('date', 'begins', 'begin')] to giggle."
     l "Sorry, once I start blushing there's no stopping to it."
     jump restaurant_death_2

label loopGone_everyRightToBeHappy:
     l "...You're right, aren't you? I don't need to seek justification for my feelings."
     l "Especially now, we literally defeated and cheated death itself! We have every right to celebrate."
     l "It was mostly your work but still, that doesn't take away one bit of what we acomplished here today."
     n "[persistent.date!c] lets out a small chuckle."
     l "Although for you I suppose it also didn't happen today multiple times, until it did."
     n "[persistent.date!c] pauses for a few seconds while looking you into the eyes. A soft smile has formed on [date_pos] lips."
     l "Thank you [persistent.name]. Thank you for not giving up even though you had to try over and over."
     l "Thank you for saving me from my impending doom and for this date in general."
     l "I would really like to do this again some time, the date that is, not the timeloop."
     l "I'm sure you must had your fill from the second, hopefully not from the first."
     l "I am really having a blast right now, although I must admit I have a slight headache wrapping my head around this whole thing."
     jump restaurant_death_2

label loopGone_happyForYou:
     l "Then come dance with me!"
     n "[persistent.date!c] gets up, beckoning you closer with a wide smile."
     n "The two of you begin to move around with all kinds of limb-shaking that probably could be considered dancing by some."
     if burger == True:
          if persistent.burger_death_2 == True:
               jump loopGone_happyForYou_real
          else:
               jump loopGone_happyForYou_fakeout
     elif cafe == True:
          if persistent.cafe_death_2 == True:
               jump loopGone_happyForYou_real
          else:
               jump loopGone_happyForYou_fakeout

     elif chinese == True:
          if persistent.chinese_death_2 == True:
               jump loopGone_happyForYou_real
          else:
               jump loopGone_happyForYou_fakeout

label loopGone_happyForYou_fakeout:
     n "You are filled with seemingly endless energy knowing you finally saved [persistent.date]."
     jump restaurant_death_2

label loopGone_happyForYou_real:
     n "You happily indulge in the dancing, as it makes you spend some precious time with [persistent.date]."
     n "You are however not happy knowing what is to come, however hard you try to phase it out, the thought lingers all the same."
     jump restaurant_death_2

label groundhog_breakingLoop_loopStillExists:
     l "...So the loop isn't broken yet? However horrible that is maybe we need to look at the bright side."
     l "We could form our own superhero team, think about how much good we could do with a timeloop!"
     l "We would be able to prevent disasters even before they happen."
     l "...Well, that is if we ever get out of here alive in the first place."
     n "[persistent.date!c] lets out a small chuckle but you can clearly see the concern in [date_pos] eyes."
     l "Sorry... I know I'm being over the top. It's just that joking about things helps make it feel slightly less real."
     l "Right now I especially need that. A part of me needs to believe you are wrong to keep it even remotely together."
     l "Even though deep down I do believe you, which might be even more terifying."
     n "[persistent.date!c] lets out a small sigh and tries to give you a sincere smile."
     l "...It's not that useful to keep groaning about things, is it?"
     l "We should probably get some more useful info."
     n "[persistent.date!c] pauses for a few seconds, seemingly deep in thought."
     l "For example, what do you think will happen once we make it through this date? Through this day even, do you think you the loop would keep existing forever when we are together?"
     l "Or do you think that after today it will be broken?"
     menu:
          "It might continue for the rest of our lives.":
               jump loopStillExists_forTheRestOfOurLives

          "After today things should be fine, I hope so atleast.":
               l "That makes me wonder why it's this day specifically. What caused the loop to happen?"
               l "Is it because of our date, if so then what would we need to do to stop it?"
               menu:
                    "I don't think that's the cause, it's probably unrelated.":
                         l "You really think so? It sure is possible... but you have to admit that feels very unlikely"
                         l "If it is unrelated then it's one hell of a coincidence I keep dying isn't it? That'd make us very lucky to be in this loop, otherwise I couldn't be saved."
                         l "Without this loop we'd just have one date that ends up with me dying."
                         l "Maybe someone looking out for me created the loop? Meaning it's less of a straitjacket and more of a harness?"
                         l "Or maybe I'm just reading into it more than I'm supposed to. Maybe it doesn't matter..."

                    "Maybe next loop we shouldn't go on this date?" if persistent.burger_death_2 and persistent.cafe_death_2 and persistent.chinese_death_2:
                         if love_meter >= 2:
                              l "...You really think so? As much as I hate to admit it, you might be right."
                              l "Maybe our loop is the Universe itself being against our date, as ridiculous as that sounds."
                              l "Although I really am enjoying my time with you, so I hope there is another way."
                              l "Still, if all else fails we should keep that option in mind."
                         else:
                              n "[date_sub!c] [conj('date', 'lets', 'let')] out a small sigh of relief."
                              n "[date_sub!c] seemingly [conj('date', 'is', 'are')] not aversed to the idea."
                              l "I think you are right. This loop might be trying to show that we do not work well together."
                              l "So who are we to fight against that?"

                    "Maybe we just need to keep you safe? Perhaps the loop is your protector?":
                         l "That is an interesting idea. Either way, as long as you keep me safe I'm not complaining."
                         l "Although before this loop I never really came close to dying at all. So it is strange I did at the same time of the loop."
                         l "Still, right now any logical lead at all might be worth following."
                         if persistent.dumbo_knowledge:
                              call allergyInterject from _call_allergyInterject



               if burger == True:
                    $ changeableWord = "was killed by that lost bullet"
               elif cafe == True:
                    $ changeableWord = "was killed by that merlin"
               elif chinese == True:
                    $ changeableWord = "died because of my allergy"
               l "So last time I [changeableWord], right?"
               n "You give [date_obj] a quick nod."
               l "This time I didn't, and yet you said the loop was still not broken, so what will happen next?"
               menu:
                    "You're still going to die, this time because of a swarm of geese." if chinese and persistent.chinese_death_2:
                         jump loopStillExists_stillDying

                    "You're still going to die, this time due to a gas explosion." if burger and persistent.burger_death_2:
                         jump loopStillExists_stillDying

                    "You're still going to die, this time by drowning." if cafe and persistent.cafe_death_2:
                         jump loopStillExists_stillDying

                    "I don't know, we never got this far here before. I just have a hunch we aren't out yet.":
                         l "I see, but then there's still a chance I will li-" #TODO: Convert this one aswell with the interupted text?
                         jump restaurant_death_2

               label loopStillExists_stillDying:
                    #TODO: Convert this one aswell with the interupted text?
                    if chinese:
                         l "What? Geese? That's ridiculou-"
                    else:
                         l "{size=*2}What? We need to do somethi-"
                    jump restaurant_death_2

menu allergyInterject:
     "Didn't you have a severe allergic reaction as a kid once? From what you told me it could have easily killed you.":
          if not chinese:
               if groundhog:
                    l "Really? I told you about that? When would that have been relevant?"
                    l "It's kind of crazy how much you know about me isn't it? Even I had forgotten about that story."
               else:
                    l "You know about that?... I suppose you {i}are{/i} a psychic so it shouldn't suprise me as much."
          else:
               if dumboStoryTold == True:
                    l "Oh right, how could I have forgotten? I literally just told you the story!"
                    l "Good catch [persistent.name]."
               else:
                    if groundhog:
                         l "...I must have told you that story in another loop didn't I?"
                         l "I suppose it makes sense..."
                    else:
                         if love_meter >= 2:
                              l "Oh right, I forgot about that for a moment..."
                              l "Although I had thought of it just a bit ago."
                              l "Did you really read my mind?..."
                              l "Does that mean you actually told the truth?"
                         else:
                              l "Did you learn that story from someone?"
                              l "Was all of this just a setup to make me believe you really could read minds?"
                              l "I can't do this anymore [persistent.name]. Something feels very wrong."
                              l "It's just better if I leave. Goodbye."
                              jump car_death

          l "So I already came into close contact with death before, but that time I didn't... you know, die."
          l "What does that have to do with this time? If it's even related at all."
          menu:
               "Maybe it's death trying to finish things and the loop trying to stop it?":
                    l "Does that mean I was supported to die...all that time ago?"
                    l "To the point Death itself grows more and more desperate in how it tries to kill me?"
                    l "Then, if the loop really is my protector, who set it up?"
                    l "Whoever or whatever would be powerful enough to go against Death?"
                    $ death_narration = "It seems in truth no one is powerful enough to face Death. I do however have a feeling [date_sub] will face it again all the same."
                    jump restaurant_death_2

               "I don't think they are linked at all, I just thought it was worth bringing up.":
                    if love_meter >= 2:
                         l "I... suppose it was?"
                         l "But don't you think we might be running out of time?"
                         l "Shouldn't we try to instead think about what will happen next?"
                         l "Or maybe try to think of a way to break this loop once and for all, without me dying?"
                         #TODO: Convert this one aswell with the interupted text?
                         l "Surely that'd be a better use of our ti-"
                         jump restaurant_death_2
                    else:
                         l "Really? Are you sure there aren't...  {size=*2}more important matters at hand?!{/size}"
                         l "Look, I didn't mean to yell, but if you really want to save me then we shouldn't waste our time, should we?"
                         l "We should focus on finding a way to stop me from dying to break this loop."
                         #TODO: Convert this one aswell with the interupted text?
                         l "That's clearly a better use of our ti-"
                         jump restaurant_death_2


     "*Don't say anything.*":
          n "Deciding it would be better to just let her talk you choose to not interject."
          return

label loopStillExists_forTheRestOfOurLives:
     l "I hope that won't be the case, ofcourse I'm scared to die but when my time comes after a long life I could have peace with it."
     n "[persistent.date!c] looks at you as to make sure you're processing all of this, you give [date_obj] a silent nod and [date_sub] [conj('date', 'continues', 'continue')] ."
     l "Imagine what a nightmare it would be for us. You would be forced to save an old lady that could literally die any moment, merely buying [date_obj] a few extra hours."
     l "I would be cursed with never getting to pass away, eventually becoming a heap of flesh and wrinkles after 200 or so years."
     l "No matter how much I would pray for the sweet release of death it would never come, or atleast it would always be made undone by you."
     n "[persistent.date] shudders."
     l "Let's just hope that this will all end before we reach that point."
     n "Shaken by the images of a living heap of flesh and wrinkles you can only agree with [date_obj]."
     jump restaurant_death_2

label groundhog_escapeFate:
     l "So I really keep dying?..."
     if burger == True:
          l "Before that stray bullet I never really got in close contact with death."
     elif cafe == True:
          l "Before that merlin I never really got in close contact with death."
     elif chinese == True:
          l "Before that alleged allergic reaction I never really got in close contact with death."

     if persistent.dumbo_knowledge:
          call allergyInterject from _call_allergyInterject_1

     l "So, why is all of this happening all of the sudden?"
     l "Surely this isn't random at all, right?"

     menu:
          "I think it has to do with me, you seem to die every time we're together.":
               jump groundhog_escapeFate_myFault

          "It seems as if it's fated.":
               jump groundhog_escapeFate_yourFate

label groundhog_escapeFate_myFault:
     n "[date_sub!c] [conj('date', 'lets', 'let')] out a nervous laugh."
     l "Sorry [persistent.name], it's just a bit too much to properly take in, scratch that, it's way too much."
     if chinese:
          if love_meter >=2:
               l "None of this feels real. I really want to believe you [persistent.name.]"
               l "Well, to an extent ofcourse. If you are telling the truth than I will probably die soon again, right?"
               l "I'd rather not, but I can tell you atleast believe what you are saying and you also did give some proof."
               l "So for now I'll play along, but I'll keep it at that, pretend. I don't feel comfortable enough to accept it as a reality."
          else:
               l "So you mean to tell me whenever we are together I \"die\"?"
               l "Seems to me there's a very easy solution to that isn't there?"
               l "Good riddance [persistent.name]."
               jump car_death
     else:
          if love_meter >= 2:
               l "Sometimes I laugh when I'm uncomfortable, it's a coping mechanism I'm afraid."
               l "It allows me to distance myself from the seriousness of any given situation."
               l "A part of me is just desperate to make light of this, to pretend like I don't believe it."
               l "Because the alternative just makes it even more real. Still, you need my help to break this loop somehow."
               l "It's not like me denying the situation is going to help at all, I'll try not to lose it. For our sakes."
          else:
               l "You have to admit that all of this sounds so unbelievable."
               l "If we didn't literally {b}just{/b} evade death there is no way I'd buy this."
               l "But now, as much as I hate to admit it, you might just be right."
               l "I don't think I can take the risk believe otherwise."

     l "So whenever we're together on a date it ends up killing me?"
     if love_meter >= 2:
          l "...what would happen if  we don't go on a date?"
          l "Have you ever tried cancelling? Maybe that would save me?"
     else:
          l "Have you ever considered not going on this date?"
          l "Surely then I wouldn't die?"

     menu:
          "I tried to cancel the date, have it somewhere else, or just not show up, but it all ends with you dying. (Lie)" if persistent.plane_knowledge and persistent.ending_breakup and persistent.times_phone_declined > 0:
               #This is a lie. Not picking up the phone makes her live.
               jump escapeFate_myFault_ITriedTo

          "But I love spending time with you, I'd hate to have to throw all of that away.":
               jump escapeFate_myFault_butILoveYou

          "I haven't tried that yet actually.":
               jump escapeFate_myFault_didNotTryYet

label escapeFate_myFault_ITriedTo:
     l "Really?... I'm sorry [persistent.name], I don't know what to say..."
     l "Things are even worse than I thought. If everything ends up killing me, what hope is there?"
     if persistent.ending_breakup == True:
          n "Luckily for [persistent.date] [date_sub] [conj('date', 'does', 'do')] survive cancelling the date. Unluckily for [date_obj], you don't tell [date_obj] that."
          n "Why I wonder? Are you scared [date_sub] wouldn't put up with you if [date_sub] knew?"
          n "Is crushing [date_pos] hope that much better of an alternative, player?"

     l "We seem to be stuck in this loop forever."
     l "I want to believe there is a way out, I really do. However, the odds really are stacked against us."
     l "So I guess we have no choice but to go through it over and over and over."
     l "...Maybe there's still a loophole somewhere? Perhaps we just need to try something different?"
     l "Who am I kidding?... At this point I'm just trying to cope."
     l "If things have to end, I need atleast a sliver of hope left in my heart, even if it's just pretend."
     jump restaurant_death_2

label escapeFate_myFault_butILoveYou:
     if love_meter >= 2:
          l "Well, I also like spending time with you... It would be a shame if that had to end."
          l "You'd still have your memories of our time together, but for me it would be like none of it ever happened, wouldn't it?"
          l "If I could choose I'd rather hold on to my memories for now. This time with you, however unconventional, has been just what I needed."
          l "That's why it's such a shame the universe itself seems to be against it. Still, this doesn't concern the universe, right? It concerns us."
          l "Which is why we should really give it our all to find a different way. However if all else fails we might have to consider ending it."
          n "[date_sub!c] [conj('date', 'lets', 'let')] out a big sigh."
          l "Still, we can't give, surely there's another way to solve things. If all else fails we'll just have to confront the Moirai themselves!"

     else:
          if not chinese:
               l "I'm not sure you understand [persistent.name], my life is literally at stake."
          else:
               l "Well, if I were to trust you, this is literally a matter of life and death, mine."
          l "Would you really squander that just because you like spending time with me?"
          l "Have you ever considered how that'd make me feel [persistent.name]? It sounds like you didn't at all."
     jump restaurant_death_2

label escapeFate_myFault_didNotTryYet:
     if love_meter >= 2:
          l "Well... it might be a worth a shot. Although I really wish there's another way."
     else:
          l "Well, I think you should."
     menu:
          "Then none of this would've happened. ":
               jump didNotTryYet_neverMeet

label didNotTryYet_neverMeet:
     if love_meter >= 2:
          n "[persistent.date!c] rubs [date_pos] chin for a moment, seemingly deep in thought."
          l "I fear you might be right."
          l "If you break this loop by not showing up at all I might not want to have anything to do with you. Even if you merely canceled things might not be the same."
          l "Even if it would be the same, I doubt you'd be convince me about us being trapped in a timeloop."
          l "Unable to relive the same moment your tricks would quite literally be useless"
          n "[date_sub!c] looks saddened for a moment before [date_sub] [conj('date', 'tries', 'try')] to give you a wide smile, you can tell it's quite forced."
          l "You know, I have a feeling we'll see eachother again somehow no matter what."
          n "[date_sub!c] [conj('date', 'grows', 'grow')] silent for a moment."
          l "Although just in case, I want you to know that I really liked our time together..."
          l "Now you know what to do next time, right [persistent.name]?"
     else:
          l "...So that's what's stopping you from doing the sensible thing?"
          l "You're clinging onto the rosecolored memories?"
          l "Then why does it feel as if you don't like me at all right now?"
          l "Look, if you truly even slightly care for me, next time you know what to do."
     jump restaurant_death_2

label groundhog_escapeFate_yourFate:
     l "...What? Why would fate have a bone to pick with me? That's rather strange isn't it?"
     l "Whatever did I do that could possibly warrant that?..."
     l "You prevented my death before, right? Maybe this is what happens by defying fate?"
     l "Maybe it is trying to correct it's mistake by making sure that what needs to happen..."
     n "[date_sub!c] [conj('date', 'trails', 'trail')] off for a moment, seemingly deep in thought."
     l "Although I'm not sure about this- It'd be horifying if I was really destined to die."
     l "There's still so much I want to do, so much to live through."
     l "That's now all ripped away, just like that. Because fate had other plans than I did."
     l "Even if we temporarily free ourselves from fate, who's to say it won't ensnare us once more?"
     l "We're at the mercy of a force we can't comprehend. We'd be in fear of it striking back for all eternity."
     l "If you knew you could die at any moment, could you really live at all?"
     menu:
          "Can't everyone die at any moment? Death is quite random in that regard.":
               l "I don't think I fully agree with that honestly... usually death has a clear cause."
               l "Even if it's as unfortunate as merely being in the wrong place at the wrong time."
               l "Even then, can't you see [persistent.name]? If anything this shows it's far from random."
               l "It would be one thing if it was just this death that happened to me, but there's others, right?"
               l "Multiple deaths at different locations and under different circumstances..."
               l "Something more is going on. I'm sure of it. Wheter it's fate or not, this can't just be merely random."
               jump restaurant_death_2

          "We precisely should try to truly live because we could die any time.":
               l "I can definetly see the logic in that [persistent.name]... I'm already dead if I never let the fear of dying go."
               l "I wouldn't be able to appreciate this extra time you gave me. Still, something is gnawing away at me..."
               l "How much extra time did you give me? Is it a day or so? A few hours? Or a few minutes?"
               if burger == True:
                    $ death_narration = "It seems [date_sub] [conj('date', 'was', 'were')] quite optimistic, you only bought [date_obj] a few extra seconds."
               elif cafe == True:
                    $ death_narration = "It seems [date_sub] [conj('date', 'had', 'have')] a few extra minutes of life thanks to you. Although maybe [date_sub] would wish [date_sub] didn't."

               jump restaurant_death_2

label psychic_auraOfDeath:
     l "An aura of death? Is this some sort of joke?..."
     n "She gives you a tentative look, turning pale when [date_sub] [conj('date', 'finds', 'find')] the answer she was looking for."
     l "You're being serious?... It would explain somewhat what happened I suppose. Although why would I have such an aura?"
     l "Did I cause that somehow? Or is it something I can't help? Did something else curse me?..."
     l "All of this seems almost too silly to even entertain. Still, thank you for trying to look out for me."
     l "Do you think it is finally over? You did just save me so that must mean it is, right?"
     menu:
          "It sure is!":
               jump explanation_stoppedDeath

          "Actually you're still going to die, this time because of a swarm of geese." if chinese and persistent.chinese_death_2:
               jump explanation_stillDying

          "Actually you're still going to die, this time due to a gas explosion." if burger and persistent.burger_death_2:
               jump explanation_stillDying

          "Actually you're still going to die, this time by drowning." if cafe and persistent.cafe_death_2:
               jump explanation_stillDying

label explanation_stoppedDeath:
     if burger == True and persistent.burger_death_2 == True or cafe == True and persistent.cafe_death_2 == True or chinese == True and persistent.chinese_death_2:
          n "... Do you truly believe that player? You have seen what comes next, right?"
          n "Then why do you think something is going to change? Perhaps you're just lying to yourself?"
          n "...Or maybe you are lying to [date_obj]? Either way, both of you will find out soon enough."

     l "...I- I'm not sure what to say. Thank you, a thousand times over!"
     l "I'm not sure what I would have done without you [persistent.name]."
     n "[persistent.date!c] flashes you a wide smile, you feel as if you could beat the universe itself, as if you just did."
     menu:
          "You're finally saved, I still can't believe it!":
               jump restaurant_death_2

label explanation_stillDying:
     if chinese == False or chinese == True and love_meter >= 2:
          l "What?- What are we waiting for then [persistent.name]?"
          l "We need to get out of here as fast as possible."
          menu:
               "You're right, we have no time to waste.":
                    jump explanation_noTimeToExplain

               "We can't, you will die aswell if we step outside." if (not car_free or not car_caught) and ((burger and persistent.burger_car_death) or (cafe and persistent.cafe_car_death) or (chinese and persistent.chinese_car_death)):
                    l "So that's it?... We wait until death catches up with me?"
                    l "Can't we do anything else?"
                    if cafe:
                         l "Maybe we could go to the second floor? Surely the water can't climb up that high."
                         menu:
                              "That's a great idea, the only problem is that there is a really big and heavy closet blocking the stairway.":
                                   jump restaurant_death_2_preventionAttempt
                    elif chinese:
                         l "Maybe we could try hiding out in the restrooms so the geese can't find us?"
                         menu:
                              "That's a great idea, not like we have much other options so we'll give it a shot.":
                                   jump restaurant_death_2_preventionAttempt
                    else:
                         l "I guess not... The best we can do is seeking cover, to be somewhat safer."
                         l "So this really is it?... I'm so scared [persistent.name]."
                         menu:
                              "I am aswell [persistent.date].":
                                   l "...Is it weird that's kind of comforting? I'm glad we atleast get to share this burden together."
                                   l "You've already seen this death right? Is it bad?..."
                                   l "Actually, don't tell me, I'd prefer not to know."
                                   l "Not a whole lot of people know the exact way they will die or on what moment it will happen."
                                   l "I don't want to know the aftermath of my death aswell, I'm already cursed with too much info."
                                   l "But before..."
                                   l "Well, you know..."
                                   l "I'd just like to tell you that I don't blame you for telling me what comes next. I appreciate the honesty."
                                   l "After all, I'd like to believe we are a team. We share this burden afterall, you take it from me, but I also take it from you."


                              "It will all be over soon, don't worry.":
                                   l "I'm not sure if that makes it any better to be honest."
                                   l "Because if it'll be over soon it's also soon approaching."
                                   l "And as that moment gets closer I can feel my stomach shriveling up out of fear."
                                   l "Usually you aren't aware of when you die, even if you do it's never the specific time."
                                   l "Now we both know how it's going to end for me all we can do is just wait for the inevitable."
                                   l "It kills me how we can't do anything at all, my mind's rapidly racing trying to come up with a remedy yet can't find any."
                                   l "If I could fully accept that this is the end, maybe it'd be easier? But I can't. Accepting that would break me."

                    jump restaurant_death_2

     else:
          l "Really? I was already sceptical and now the new thing is geese killing me? That's just ridiculous."
          if psychic == True:
               $ fritfood == "word"
          else:
               $ fritfood == "number"

          l "I can't entirely explain how you guessed my [fritfood] but this, all of this, is just some sort of practical joke, right?"
          l "Besides, it really doesn't matter if it's true or not. Your actions spoke volumes. You don't care enough about me to want to save me."
          l "If that wasn't the case, why would you treat me this way? I'm out [persistent.name], whatever this is, I don't want a part in it."
          jump car_death

label restaurant_death_2_preventionAttempt:
     if burger and burger_car_death:
          $ stillDying_noEscape = True
     if cafe and cafe_car_death:
          $ stillDying_noEscape = True
     if chinese and chinese_car_death:
          $ stillDying_noEscape = True

     if cafe:
          l "Is it really that heavy? We don't need to move it all the way afterall, just enough to slip past."
          l "Let's check it out, just in case."
          n "[persistent.date!c] and you walk to the enormous closet made of lignum vitae."
          n "[date_sub!c] [conj('date', 'inspects', 'inspect')] it for a brief moment, placing [date_obj] firmly against it. Then [date_sub] [conj('date', 'starts', 'start')] pushing with all of her might."
          n "However, the closet refuses to even budge in the slightest."
          n "Soon a few guests closest by turn to judge the situation."
          n "This seems to serve as a big enough nudge to steer her away from continuing her efforts."
          l "...There is no way we can move {b}{i} that{/i}{/b}, right? Why is it placed so terribly anyway?"
          l "Maybe we should just ask the barista? Maybe there is other staff somewhere that could help clear the stairway."
          n "[persistent.date!c] and you walk away from the closet and are heading towards the barista. As [date_sub] [conj('date', 'passes', 'pass')] you, you notice the urgency in [date_pos] step."
          l "Hello, I'm really sorry to bother you, but we wanted to go to the second floor and noticed this gigantic close-."
          b "Ah yes, the closet... I'm really sorry about that."
          b "Our manager thought it would be a nice display piece on the second floor."
          b "... He may have slightly understated how many steps the stair {b} really {/b} has to get out of paying an extra moving fee."
          b "When the crew saw for themselves, they left it right there."
          b "We're currently looking into getting it upstairs safely. Our manager said the job would be done by tomorow."
          b "In the meantime I'm afraid you can't go up there, we are sorry for the inconvenience."
          menu:
               "But it's an emergency! We need to get that closet out of the way now!":
                    b "What is the emergency?"
                    menu:
                         "We really want to see rest of the aquarium upstairs.":

                              b "I'll be with you in a bit. There are some other customers that need to be served first."
                              n "It might be your imagination but the barista seems to be deliberately taking his time with every customer."
                              n "When everyone is finally served he looks around one last time to see if no one else, anyone else, needs him."
                              n "He even waits for a few seconds in the hope that someone might want to order something extra and delay him from talking to you, even if just for a minute or so."
                              n "When no one comes by the barista lets out a heavy sigh and tries to put on a fake smile."
                              n "It fails miserably. For a second you can see he is thinking about whether or not to attempt it again but he just shakes his head ever so slightly and drops his fake smile instantly."
                              b "Look, while I understand that the both of you want to take a look, that is far from an emergency in my eyes."
                              b "If you really want to do so I would recommend to come back after tomorow, by that time the closet will be removed."
                              n "But you don't have until then, in fact every word the barista utters makes you uttery aware of how little time you have left."
                              n "Suddenly the sound of cracking glass begins to rapidly spread all over the aquariums."
                              n "The weakened glass can't contain the water much longer as it bursts through its confines."
                              n "The water pouring out of the aquariums, the fish flopping on the floor, disaster is impending once more."
                              n "The floor is covered in about a few centimeters of water already. The people in the cafe desperately make their way to the exit."
                              l "When they notice the exitseems to be stuck panic grows even more. They push against it with all of their strength, but the door doesn't even budge."
                              n "Soon the fish are no longer flopping, instead freely swimming around in the water, whihc now is flowing up to your middle."
                              n "[persistent.date!c] and you give eachother a knowing look."
                              if love_meter > 2:
                                   n "The two of you wait for death in eachothers arms."
                              else:
                                   n "All you can do is wait for death."

                              n "You do not have to wait long at all for it."
                              jump gameOver

                         "We are all going to die! This whole place will flood!":
                              n "Upon speaking those words the commotion in the cafe turn into pure silence."
                              n "All the people happily chatting it away while eating, instead just staring at you. Then they start to whisper."
                              n "The barista notices too, his face rapidly growing pale."
                              b "Listen, I'm kindly going to have to ask you to leave, you are scaring our customers."
                              b "The cafe won't flood, the aquariums are very sturdy."
                              n "He tries to say that last part as convincing and assuring as a slightly awkward teenager can."
                              n "Sadly, regardless of the quality of his performance, your words robbed a lot of people their appetite."
                              n "Quite a few customers begin to leave."
                              n "The barista looks even more terified now."
                              b "I would like you to leave now please, or I will have to call the cops."
                              n "[persistent.date!c] and you shamefully start headingtowards the exit."
                              l "I think you might have come across slightly too strong [persistent.name]."
                              n "Things are quiet for a moment, the few customers that remain just awing at you in silence."
                              l "...So, when we step outside we- I'll die, right?"
                              n "[date_sub!c] [conj('date', 'whispers', 'whisper')] it, not wanting to freak out the remaining customers even more."
                              l "But if we stay here we drown... I guess getting hit by a car is better in that case? Probably a lot quicker."
                              n "You can cleary hear the fear in [date_pos] voice, even though [date_sub] [conj('date', 'is', 'are')] trying to seem put together."
                              l "Still, I feel slightly better knowing some customers escaped through our failed attempt."
                              n "The two of you leave the cafe in shame."
                              if persistent.cafe_car_death == True:
                                   n "Just like clockwork the red Sedan shows up once more."
                              elif persistent.chinese_car_death or persistent.burger_car_death or persistent.kokiri_death_2:
                                   n "Suddenly you notice the red Sedan. It seems you aren't safe from it in here either."
                              else:
                                   n "Suddenly you notice a red Sedan."
                              n "It drives straight into the two of you."
                              jump car_death_result
     elif chinese:
          n "[persistent.date!c] and you walk into the women's restroom together."
          n "There is no one else there. You smell the destinct scent of roses, upon further inspection it seems to come from an aroma difuser."
          l "So, in here we should be safe, right?"
          n "You can only hope, but you are far from certain."
          n "Suddenly you hear it again. The sound of screaming, slowly overpowered by quacking."
          l "So that is how I died?... It's hellish."
          n "For a moment you consider telling [date_obj] you're unsure if [date_sub] died to the geese but that might have been the best to come out of that situation."
          n "You refrain from telling [date_obj] that, it would probably sound rather strange."
          n "[persistent.date!c]’s hands tremble as [date_sub] [conj('date', 'grips', 'grip')] the edge of the sink."
          n "[date_pos!c] breathing shallow and uneven, [date_pos] eyes darting around the small restroom as though expecting the walls themselves to collapse inward."
          n "Tears well up but don’t fall, [date_pos] face frozen in a mixture of fear and desperation."
          l "This isn’t real, right? I mean... it can’t be real. It’s just geese. Just stupid birds..."
          n "This could not end soon enough for the two of you. Yet it doesn't seem to any time soon."
          n "In fact, it seems to last longer than you remember. Something's different, but what?"
          n "It's the same day over again, right? Nothing can be different except..."
          n "Except you, hiding with [persistent.date] in the bathroom."
          n "Are they searching you? No, last time they didn't take you with them."
          n "They are searching [date_obj]."
          n "The restroom door bursts open with a deafening bang, the force rattling the hinges."
          n "A cacophony of flapping wings and maddening quacking fills the air as several geese flood into the small room, their eyes gleaming with malicious intent."
          n "[persistent.date!c] lets out a strangled scream, backing away until [date_sub] [conj('date', 'is', 'are')] pressed against the tiled wall."
          n "You try to shield [date_obj], but it's futile. You are no match for 100 geese, nor 1000 geese, nor an uncountable amount of them."
          n "The restroom door bursts open with a deafening crash, and before you can fully process what’s happening, a blizzard of white feathers engulfs the room."
          n "You try to shout, to do something, but before you can make another sound, everything turns to white, the white of pesky geese feathers."
          n "The pain you feel is excruciating, sharp and overwhelming, as the geese descend upon you like a merciless force of nature. The cacophony of honking grows distant as darkness takes over, and you fall unconscious."
          n "When you wake up again, the restroom is silent and [persistent.date] is gone."
          n "The room is completely filled to the brim with geese feathers. Just thinking about it makes your nose itch, and you begin to sneeze uncontrollably."
          n "Between sneezes, you notice it, the same sticky note they left last time, on your hand once again."
          n "You already know what it says but decide to read it anyway."
          n "It reads as follows: \"We took everyone and you won't be seeing them back. Let this be a lesson on why you should not eat or serve geese or ducks, as those are also part of our family. Also, we are not stupid. - Sincerely, the geese\""
          jump gameOver

label psychic_dateToSave:
     l "...That's rather convoluted isn't it?..."
     l "Couldn't you just have told me this like a week before it would happen?"

     menu:
          "Oh yeah, and you would just believe a random person telling you that you will die of an allergy in a Chinese restaurant on a specific day?" if burger:
               jump psychic_dateToSave_youWouldNotBelieveMe

          "Oh yeah, and you would just believe a random person telling you that you will die by being crushed by a great white shark in a fish themed cafe on a specific day?" if cafe:
               jump psychic_dateToSave_youWouldNotBelieveMe

          "Oh yeah, and you would just believe a random person telling you that you will die because of a gunshot wound in a burger restaurant on a specific day?" if chinese:
               jump psychic_dateToSave_youWouldNotBelieveMe

label psychic_dateToSave_youWouldNotBelieveMe:
     if burger or cafe:
          l "I suppose that is a fair enough point, even right now, with you preventing it I don't entirely believe it.."
     else:
          l "I suppose that is a fair enough point, even right now I don't believe it fully."

     l "It still sounds like there were better, less convoluted ways to save me. However that doesn't change that you did."
     l "We actually escaped death itself, take that death!"
     menu:
          "I think it might not be wise to tease death itself. ":
               jump youwouldntbelieveme_doNotteaseDeath

          "Take that death, we've won, woohoo!":
               jump youwouldntbelieveme_teaseDeath

          "Actually you're still going to die if we keep sitting here, this time it'll be a gas explosion." if burger and persistent.burger_death_2:
               jump explanation_stillDying
          "Actually you're still going to die if we keep sitting here, this time by an army of angry geese." if chinese and persistent.chinese_death_2:
               jump explanation_stillDying
          "Actually you're still going to die if we stay here, this time by drowning." if cafe and persistent.cafe_death_2:
               jump explanation_stillDying

label youwouldntbelieveme_doNotteaseDeath:
     l "Common, let's celibrate. We just cheated death!"
     l "Don't be so worried, what's the worst thing that could happen?"

     menu:
          "Yeah, you're probably right- Wait, why did you say that? Now we are going to die for sur-.":
               jump restaurant_death_2

label youwouldntbelieveme_teaseDeath:
     $ teaseDeath = True
     n "[persistent.date!c] and you high five eachother, you've won. Congratulatons!"
     if persistent.teaseDeath_fakeOut_knowledge == False:
          n "That's what I'd say if either of us thought it was the truth. After all, you came back here for a reason didn't you?"
     jump restaurant_death_2

label psychic_justHelpingOut:
     if chinese == True:
          l "So you somehow sensed I'm allergic to something in this dish? That sounds really far-fetched if I'm being honest."
          l "There's certainly a possibility that I might be unaware of an allergy to an ingredient, but you {b}sensing{/b} it?"
          if love_meter == 1:
               l "What, are you a psychic allergist? Well, I get the gist alright, the gist that you are just making this nonsense up as you go."
               l "Although... there is {i}some{/i} truth to what you are saying, isn't there?"
               l "I feel it somehow. I guess that makes me a psychic too, huh?"
               n "[date_sub!c] practically [conj('date', 'scoffs', 'scoff')] those words at you."
               l "So, am I safe now? Or is there still something else?"
          else:
               l "That's where I struggle to accept this whole scenario a bit."
               l "Although somehow, I don't think you're lying about the allergy thing. Besides, I can either believe you or risk it and maybe die."
               l "The food here is to metaphorically die for, but I wouldn't like to make that literal."
               l "I think I'll just order something different, probably something small though. A prophesied death isn't exactly stimulating for the appetite."
               l "Anyway, that's not my main concern right now, am I safe now?"
     else:
          l "Now that's quite the story. It might be hard to believe but I guess you are right."
          l "I don't really want to think about what would have happened if you didn't interfere..."
          l "So am I in the clear now?"
     menu:
          "Yes, you are completely safe now!":
               jump psychic_justHelpingOut_totallySafe

          "Actually I sense another death approaching, this time it will be a swarm of geese." if chinese and persistent.chinese_death_2:
               jump explanation_stillDying

          "Actually I sense another death approaching, this time it will be a gas explosion." if burger and persistent.burger_death_2:
               jump explanation_stillDying

          "Actually I sense another death approaching, this time you will drown." if cafe and persistent.cafe_death_2:
               jump explanation_stillDying

label psychic_justHelpingOut_totallySafe:
     n "[persistent.date!c] gives you a thumbs up and plays a few notes on an air gitar."
     l "We actually did it, that's awesome!"
     n "[persistent.date] opens [date_pos] arms and motions to you with [date_pos] head."
     l "Come and give me a hug [persistent.name]"
     $ hugRequestedBeforeDeath = True
     jump restaurant_death_2

label prevented_psychic:
     $ psychic = True
     $ groundhog = False
     if burger == True:
          l "So you knew I was going to get shot because you're psychic?"
          l "However thankful I am for you saving me you have to admit that sounds quite far-fetched."
          l "Do you have any proof to maybe show you're a psychic?"
     if chinese == True:
          l "So you knew I was allergic to something in this dish because you are psychic?"
          l "Unless you have proof it's quite convenient that I can't test out your claim, isn't it.?"
     if cafe == True:
          l "So you knew I was going to be skewered by a merlin because you are psychic?"
          l "However thankful I am for you saving me you have to admit that sounds quite far-fetched."
          l "Do you have any proof to maybe show you're a psychic?"

     menu:
          "I'm not sure how to convince you honestly":
               jump prevented_noProof

          "Alright, pick a word, doesn't matter which one but make it hard to guess.":
               jump prevented_proof

label prevented_silent:
     l "...Listen, I can't do this."
     if chinese:
          l "You can't just say something like that without elaborating."
          if love_meter < 2:
               l "Is this your idea of a joke? It's sick."
               l "I'm done, this is too much for me."
          else:
               l "Look, I really want to believe you [persistent.name]."
               l "But you need to understand that you give me very little to work with here."
               l "This just comes of as weird if I'm being honest."
     else:
          l "You can't just not give me any explanation after what just happened."
          l "I'm really thankful for you saving my life and everything but I think at the very least I deserve one."
          l "I want to understand [persistent.name], I really do., but this is just too much."
     l "I think it's better for the both of us if I just leave."
     jump car_death

label explanation_noTimeToExplain:
     if chinese == True:
          if car_caught == True:
               if persistent.fleeingDeaths_counter_knowledge == 0:
                    n "Together you burst through the exit, bracing yourself for the impact of the red Sedan."
                    n "However, nothing happens. It seems like your call to the police worked out well enough."
               else:
                    n "Together you burst through the exit, finally having dealt with the drunk driver."
               n "Once out the two of you continue to run as if death itself follows."
               n "[persistent.date!], still unaware of why [date_sub] even [conj('date', 'is', 'are')] running, merely doing so because [date_sub] [conj('date', 'doesn', 'don')]'t want to find out whatever you're running away from."

               if persistent.fleeingDeaths_counter_knowledge == 0:
                    n "Eventually the two of you pass by the side of an empty street. The calm feels like a welcome break from all the chaos you have been slowly getting accustomed to."
                    n "It's not quiet for long, as soon the sound of screeching wheels and loud laughter takes it place."
                    n "When you try to look at the source of the noise you see a bus full of elderly people barreling straight towards you and [date_obj]."
                    n "You manage to jump away from it just in the nick of time but [persistent.date] of course doesn't."
                    n "You know what you have to do, you've come too far to just give up now."
                    $ persistent.fleeingDeaths_counter_knowledge += 1
                    menu:
                         "I retry.":
                              jump explanation_noTimeToExplain

               if 0 < persistent.fleeingDeaths_counter_knowledge < 3:
                    n "Once again the two of you are found themselves on the sidewalk of the empty street. Taking a deep breath before things turn to the same tumult you know well by know."
                    n "This time you manage to push [persistent.date] aside right before the bus barrels towards her. Besides a bruised arm [date_sub] [conj('date', 'is', 'are')] unharmed."
                    n "You quickly help [date_sub] back up before you continue running to escape your fate."

                    if persistent.fleeingDeaths_counter_knowledge == 1:

                         n "Mere moments after the bus you saved [date_sub] from a truck tumbles towards the two of you."
                         n "You curse at the sky, trying to reach whoever just now caused her to die."
                         $ persistent.fleeingDeaths_counter_knowledge += 1
                         menu:
                              "I retry.":
                                   jump explanation_noTimeToExplain

                    if persistent.fleeingDeaths_counter_knowledge == 2:
                         n "With your knowledge of the truck the both of you manage to barely slip by it. Time is begining to blend together with how many times you have been here. It almost seems like you just pick right up where you left of."
                         n "Determined, you continue running until the sound of thunder. Lightening strikes."
                         n "However, this time it appears [date_sub] [conj('date', 'is', 'are')] lucky, as it hits right past [date_sub]."
                         n "Suddenly fire erupts up from the ground. It seems the truck began to leak it's fuel. Right, you did think it was odd you got a lucky break."
                         n "The flames try to consime [date_obj], the hungry tongues don't let off until [date_sub] [conj('date', 'is', 'are')] beyond saving."
                         $ persistent.fleeingDeaths_counter_knowledge += 1
                         menu:
                              "I retry once again.":
                                   jump explanation_noTimeToExplain

               else:
                    if persistent.fleeingDeaths_counter_knowledge == 3:
                         n "You run to a diverging street, knowing full well that other empty street is cursed."
                         n "Suddenly you feel a terrible trembling coming from the ground."
                         n "It almost resembles an earthquake, but not quite."
                         if persistent.kokiri_death_4 == True:
                              n "It actually kind of reminds you of what you felt when the ufo revealed itself in the kokiri forest."
                         n "It seems to very quickly pass for an earthquake As soon as it started it ends, [persistent.date] is even still alive."
                         n "However, a safety hazard of a building that shouldn't have been built in the first place collapses in, right on [date_obj]."
                         $ persistent.fleeingDeaths_counter_knowledge += 1
                         menu:
                              "Retry. Retry. Retry.":
                                   jump explanation_noTimeToExplain

                    if persistent.fleeingDeaths_counter_knowledge == 4:
                         n "This time the two of you reach your car parked a few streets further, you decide to try to drive away as far as you can."
                         n "After driving for a while you pass a bigger city, maybe things will be safe here?"
                         n "You look [persistent.date] in the eyes, praying for [date_sub] safety."
                         n "The prayer gets cut short, seemingly by a cacaphony of animal sounds. Glancing in the side mirrors shows a swarm of animals stampeding towards you."
                         n "Immediately you spring into action, pressing your foot on the gas as hard as you possibly can, but then you notice something."
                         n "Weren't you planning on filling up your car after the date? Right then the car abruptly stops, not budging anymore no matter how hard you try to persuade it."
                         n "The stampede passed by around and over your car. In theory this should be fine, in practice there were also elephants among them."
                         $ persistent.fleeingDeaths_counter_knowledge += 1
                         menu:
                              "Sigh, retry.":
                                   jump explanation_noTimeToExplain

                    if persistent.fleeingDeaths_counter_knowledge > 4:
                         n "From now on you filled up your car in advance for the inevitable chase scene."

                         if persistent.fleeingDeaths_counter_knowledge == 5:
                              n "While speeding away as fast as possible from the stampede, more structures start to collapse, even the sturdier ones."
                              n "Things are becoming more and more over the top, but right now the mess is not your main concern, it's getting [date_sub] out of it."
                              l "[persistent.name], if we make it out of this city, where are we going next? Can't you see that whatever is happening won't stop?"
                              l "It's not as if we could leave the earth so eventually we will be cornered, having nowhere to escape to."
                              n "[persistent.date] gave you the greatest idea. Hugging [date_obj] tightly you tell [date_obj] [date_sub] [conj('date', 'is', 'are')] genius."
                              n "[persistent.date] turns beetred."
                              l "Oh, I wouldn't know about that... Although hang on, you aren't seriously thinking about leaving the planet, right?"
                              l "How would we even do that?"
                              n "Lifting your foot of the gas pedal you wait for death to cath up you and it sure does so fast."
                              n "Another car, trying to escape the commotion, crashes right against yours."
                              n "Even without checking it's clear [persistent.date] did not make it."
                              $ persistent.fleeingDeaths_counter_knowledge += 1
                              menu:
                                   "Retry, this could be it!":
                                        jump explanation_noTimeToExplain

                         if persistent.fleeingDeaths_counter_knowledge > 5:
                              n "Remembering what [persistent.date] said, you drive straight to the kokiri forest. The ufo could be your way out."
                              n "After scaling the hill you manage to eventually stumble upon one of the entrance hatches."

                              if persistent.fleeingDeaths_counter_knowledge == 6:
                                   n "However, an onslaught of unidentifiable buttons, levers and contraptions await you."
                                   n "It seems the controls will take some time to learn before you'll be able to get out of here."
                                   menu:
                                        "I'll retry untill I get it right!":
                                             n "After more than a hundred attempts you manage to take of without instantly plummeting to your death."
                                             $ persistent.fleeingDeaths_counter_knowledge += 1
                                             jump explanation_noTimeToExplain

                              if persistent.fleeingDeaths_counter_knowledge > 6:
                                   n "Upon lifting off into space the sun absorbs the earth, seemingly atleast a milion years too early. Things are really getting out of hand aren't they?"

                              if persistent.fleeingDeaths_counter_knowledge == 7:
                                   n "Suddenly a speeding ufo smashes into yours. The ship analysis informs you the driver was drunk."
                                   n "It seems that even in space there are drunk drivers."
                                   menu:
                                        "Retry. Retry. Retry and retry once again.":
                                             $ persistent.fleeingDeaths_counter_knowledge += 1
                                             jump explanation_noTimeToExplain
                              if persistent.fleeingDeaths_counter_knowledge == 8:
                                   n "Things blend together even more. Wheter or not you even progress remains to be seen."
                                   n "Death by colliding stars."

                                   $ persistent.fleeingDeaths_counter_knowledge += 1
                                   menu:
                                        "Retry.":
                                             jump explanation_noTimeToExplain
                              if persistent.fleeingDeaths_counter_knowledge == 9:
                                   n "Death by a storm of asteroïds."

                                   $ persistent.fleeingDeaths_counter_knowledge += 1
                                   menu:
                                        "Retry.":
                                             jump explanation_noTimeToExplain
                              if persistent.fleeingDeaths_counter_knowledge == 10:
                                   n "Death by crashlanding on a planet."
                                   $ persistent.fleeingDeaths_counter_knowledge += 1
                                   menu:
                                        "Retry.":
                                             jump explanation_noTimeToExplain

                              if persistent.fleeingDeaths_counter_knowledge > 10:
                                   jump explanation_noTimeToExplain_ufoTalk
          else:
               jump explanation_noTimeToExplain_hitByCar
     else:

          label explanation_noTimeToExplain_hitByCar:
               if burger == True:
                    $ resname = "burger restaurant"
               elif cafe == True:
                    $ resname = "cafe"
               elif chinese == True:
                    $ resname = "Chinese restaurant"

               n "As [persistent.date] and you run out of the [resname] together you spot something that makes your stomach drop."
               n "You see a red Sedan."
               n "Not just any red Sedan, but the one you wish you could never see again."
               n "And yet, here it is again."
               if car_free:
                    n "It seems your efforts of trying to call the police lead to nothing, maybe you should have sent them to a different place?"
               elif car_caught:
                    n "It seems like the police hadn't been able to arrest the driver yet, maybe you should try to go to a different place?"
               else:
                    n "You are not sure why you are surprised, you knew that this was very likely to happen if you didn't get rid of it somehow."
                    n "But how are you going to manage that?"
                    if not persistent.kokiri_death_2_call or persistent.kokiri_death_2_alternate or persistent.kokiri_death_2:
                         n "You try to think of an idea but can't really come up with anything."
                         n "Maybe later you will be able to think of something good?"
                    else:
                         n "Maybe it's time to try to call the cops like you've been thinking about before."
               n "All those thoughts in your mind are trying their best to obfuscate the worst one."
               n "An image of the aftermath that is about to happen."
               n "You try to ignore it, try to change it, by attempting to push [persistent.date] aside as fast as you can."
               n "But no matter how hard your mind tries to fight it, your body is frozen in place."
               n "Your mind is flooded with thoughts that all somehow overlap, causing you to be barely able to make sense of any of them."
               n "You let out a bloodcurdling scream for [date_obj] to move away, for anyone to save [date_obj] somehow."
               n "But as you get flung aside by the car, you already know what happened to [date_obj]."
               n "No one could save [date_obj] this time, just like the last time. And just like the next time, if nothing changes."
               n "The horrible aftermath you tried so hard to avoid has caught up with you once again."
               jump gameOver

label explanation_noTimeToExplain_ufoTalk:
               n "The universe settles, seemingly growing tired from the onslaught of deaths."
               n "Setting the ship to steer automatically you step away from the controls."
               n "[persistent.date] just stands there, if [date_sub] [conj('date', 'was', 'were')]n't shivering [date_sub] would be completely stuck in place."
               l "{size=*0.5}...It's- all gone? No, no, no. No!{/size}"
               l "{size=*0.5}This, it's not real. That's it! It's all just a nightmare.{/size}"
               l "{size=*0.5}I will wake up any moment now. Any moment... please wake up.{/size}"
               menu:
                    "This is not a dream [persistent.name].":
                         l "It isn't? But then, this is real? How do you explain any of this?"
                         l "How did you know about the Kokiri forest, or that there was an ufo there?"
                         l "Scratch that, how in the world do you even know how to fly it succesfully?"
                         l "What's this all about? {size=*0.5}Are you... an alien?{/size}"
                         if groundhog == True:
                              l "Or are you really in a timeloop?"
                         else:
                              l "Or are you really a psychic?"

                         menu:
                              "Actually neither. You are a character in a game, I am the player and need to keep you safe.":
                                   l "{size=*0.5}I'm a character in a game? Yes! None of this is real, that must be the truth.{/size}"
                                   l "{size=*0.5}Nothing happened, my family is still fine, it's just pretend...{/size}"
                                   l "The speed with which you said that... I assume we've had a similair chat a few times?"
                                   n "You nod your head."
                                   l "I see... So does that mean we went to all three restaurants some other time?"
                                   menu:
                                        "Yes, we did, we also went to the Kokiri forest and visited the beach.":
                                             l "... So that's how you know about the Kokiri forest?"
                                             l "it makes sense, I've never told anyone that name afterall."
                                             l "Quite clever, even if I'm not sure how you convinced another version of me to tell you, [persistent.name]."
                                             l "Sounds like we had quite a busy first date, didn't we?"
                                             n "[persistent.date] laughs."
                                             l "It's a shame I don't remember anything of it though, what was your favourite place we went?"
                                             menu:
                                                  "Probably the beach.":
                                                       $ persistent.favouriteFirstDate = "beach"
                                                       jump ufo_talk_favouriteFirstDate

                                                  "Probably the burger restaurant.":
                                                       $ persistent.favouriteFirstDate = "burger"
                                                       jump ufo_talk_favouriteFirstDate

                                                  "Probably the cafe.":
                                                       $ persistent.favouriteFirstDate = "cafe"
                                                       jump ufo_talk_favouriteFirstDate

                                                  "Probably the Chinese restaurant.":
                                                       $ persistent.favouriteFirstDate = "chinese"
                                                       jump ufo_talk_favouriteFirstDate

                                                  "Probably the Kokiri forest.":
                                                       $ persistent.favouriteFirstDate = "kokiri"
                                                       jump ufo_talk_favouriteFirstDate

                    "*Stay silent*" if persistent.ufoCrash_knowledge:
                         n "You can't bare talking to [date_sub]. Not after knowing what is to come."
                         n "[persistent.date] is too shocked [date_ref] to break the silence. Maybe it's better that way?"
                         n "Hopefully it will make the next part less hard."
                         jump ufo_alert

label ufo_talk_favouriteFirstDate:
     if persistent.favouriteFirstDate == "beach":
          l "Great minds think alike, I also absolutely love the beach!"
          l "There's just so much you can do there. What was your favourite thing we did [persistent.name]?"

     elif persistent.favouriteFirstDate == "burger":
          l "Why does that not suprise me one bit? Rose's burgers are just unbeatable when it comes to their amazing taste!"
          l "Just thinking about it now makes me really yearn for a juicy cheeseburger."
          n "[persistent.date]'s stomach growl as [date_sub] quickly [conj('date', 'places', 'place')] a hand on it as to quiet it down."
          n "[date_sub!c] [conj('date', 'turns', 'turn')] beetred."
          l "Uhm anyway, was their anything in particular you liked on that date [persistent.name]?"

     elif persistent.favouriteFirstDate == "cafe":
          n "You tell [date_obj] how beautiful the aquariums of the cafe are."
          l "...That sounds absolutely wonderful!"
          l "I'm having a hard time imagining it though, I wish I could see it for myself. Not like I can anymore..."
          l "Well, I suppose I did, didn't I?"
          l "I just wish I could remember it, that I could remember all of our dates together."
          l "However, I can ask straight from the source. Imagine there's one thing we did that you really want to share, your favourite."
          l "What would it be [persistent.name]?"

     elif persistent.favouriteFirstDate == "chinese":
          l "That was your favourite? I'm glad I got to share it with you then!"
          l "Well, unless it was a different version of that date, even then, you still got to share it with another me."
          l "Although I secretely hope you meant this specific date if I'm being honest, even if this date surely didn't go as planned."
          l "If it isn't I can't blame you, we hardly spent any time in the chinese restaurant itself now, and then there was all that chaos..."
          l "What made that date specifically your favourite [persistent.name]? Maybe we can still one-up it."
          n "[persistent.date] gives you a cute little smile."
          l "I'd like that."

     elif persistent.favouriteFirstDate == "kokiri":
          l "I still can't even believe that we went there. It's a lovely place for a date, but like I said, I'd never would have thought I'd tell anyone..."
          l "Those woods are very special to me after all."
          if love_meter >=2 :
               n "[date_sub!c] [conj('date', 'thinks', 'think')] to [date_pred] for a brief moment."
               l "But then again, if I have to share it with anyone, I'm happy it got to be you."
          l "Was there anything we did there close to your heart [persistent.name]?" #TODO: Probably rewrite this line


     $ player_input("My favourite moment was...")
     l "That sounds really lovely [persistent.name]!"
     $ player_input("")
     l "That sounds great!"
     $ player_input("")
     l "..."
     $ player_input("")
     l "..."
     n "[persistent.date] is staring right into your soul without saying a word."
     n "[date_sub!c] somehow [conj('date', 'seems', 'seem')] to have lost everything that made [date_obj] feel human."
     $ player_input("")
     l "..."
     n "Once every room felt more warm because of [date_pos] presence, now this iron ship feels colder than ever with [date_pos] silence in it."
     n "It's almost seems as if [date_sub] [conj('date', 'has', 'have')] run out of things to say. Was the game programmed with responses for her this far out at the edge of the universe?"
     $ player_input("")
     n "In [date_pos] frozen, wordless nature [date_sub] [conj('date', 'seems', 'seem')] more like a replica of the woman you once knew than the real deal."
     n "You have seen [date_obj] die many times but this somehow feels even more wrong. A fate worse than death has befallen [date_obj]."
     $ player_input("")
     n "Just then you hear something. Not [date_sub], it's a loud beeping sound emanating from the ship itself."
     jump ufo_alert

     label ufo_alert:
     ship "Alert: Universal inconsistency has been detected."
     ship "Previous stabilisation attempts proved fruitless."
     ship "Implosion of universe is set in motion as last effort to remove inconsistency."
     ship "Brace yourself."
     ship "Brace yourself."
     ship "Brace yourself."
     ship "{size=*0.5}All hope is lost.{/size}"
     #TODO: Convert this one aswell?
     ship "Brace yourse-"
     jump ufo_crash

label reunion_davidPresent:
     n "[persistent.date_dad] sat at the fountain. [dad_sub!c] [conj('dad', 'seems', 'seem')] rather worried as [dad_sub] [conj('dad', 'searches', 'search')] for any sign of [dad_obj] family."
     n "Worried that they won't come."
     n "Worried that they will."
     n "Both [dad_obj] worries will half be eased, half be validified. Right at that time [persistent.date] walks up to the fountain."
     l "[persistent.date_dad[:2]]- [persistent.date_dad]? What are you doing here?"
     d "I'm not really sure... Someone told me to be here for a reunion with you, with the others."
     l "No! You seriously think you can just walk right back into their lives, into my life like nothing happened?"
     l "All because a random stranger told you that you could? Well I say you can't!"
     l "{u}You{/u} did this [persistent.date_dad]. {u}{i}You{/i}{/u} dug your own grave. {u}{i}{b}You{/b}{/i}{/u} left us behind as if we were nothing."
     call interrupted_dialogue(d, _( "[persistent.date_nickname], please I-"), l, _( "No! Spare the air you'd waste on your meaningless words. I don't want to hear it." )) from _call_interrupted_dialogue_23
     #TODO: Continue this.

     jump polaroidZone_narratorSlipping1

label badReunionTransferUniverse:
     n "You focus all your energy into tapping in to another world. One where [persistent.date_ghost] is standing in this exact place."
     n "Slowly but surely you open a rift big enough to pull something, someone from that world into this one."
     n "Almost instantaniously a figure appears in front of you."
     n "Everyone's faces turn white. They look like they just saw a ghost."
     n "No, worse, a ghost turned alive."
     l "[persistent.date_ghost_nickname[0]]- [persistent.date_ghost_nickname], is that you?"
     n "Now [persistent.date_ghost]'s face follows suit."
     j "[persistent.date_nickname]?... But that's not possible."
     li "This can't be real, I watched them burry you."
     d "We were healing our wounds but oh god, looking at you just takes me back to that day..."
     n "[persistent.date_dad] and [persistent.date_mom] run off in pure shock."
     a "I... better go check on them."
     n "[persistent.date_sis] starts catching up towards [sis_pos] parents."
     j "What happened? We were right here having this reunion, and suddenly {i}[date_sub]{/i} [conj('date', 'is', 'are')] here with us again?"
     j "Why is everyone acting like I am the one that... died?"
     l "That's- we were having this reunion, and you suddenly showed up out of nowhere!"
     j "Wait [persistent.name], what are you doing here?"
     l "...You know [persistent.name]?"
     j "...Yes? We were supposed to go on a date, before this reunion ha- How do you know [persistent.name]?"
     l "We also were supposed to go on a date..."
     l "What's going on here [persistent.name]?"
     menu:
          "I put the [persistent.date_ghost] of another world where [ghost_sub] [conj('ghost', 'does', 'do')]n't die but you do into yours where the opposite happens.":
               l "So there are worlds where [ghost_sub] [conj('ghost', 'lives', 'live')] and I die?"
               l "Still, why did you take it upon yourself to make everything so much more difficult?"
               l "I'm sure it wasn't your intention but didn't you see how [mom_parShort] and... [dad_parShort] reacted?"
               l "You can't just pluck another [persistent.date_ghost_nickname] from somwhere else and expect things to move along smoothly."
               j "You ripped me away from my own reunion? Everyone must be so worried. And for what? To reopen a wound that was finally healing?"
               j "For a family that has to look at a living ghost?"
               l "From what I hear we both had a good thing going until it was meddled with."
               l "Don't get me wrong [persistent.name], a part of me is glad to know a version of [persistent.date_ghost] survived, to see [ghost_obj] again."
               l "But this is just unnatural. We have to keep moving forward, we can't cling onto the past."
               j "Can you put me back in my world? The one where I don't freak my own family out?"
               j "Where they don't have to look at their dead [ghost_child] and [ghost_sib]?"
               n "You focus all your attention into creating another rift, eventually you conjure one up, swallowing [persistent.date_ghost] whole."
               l "Good. I'm glad that worked atleast but don't think everything is back to how it was [persistent.name]."
               l "Have you seen the look on my parents faces being confronted with a living ghost?"
               l "And that version of [persistent.date_ghost]'s parents, for a moment they lost two kids, I can only imagine how terrified they must have been."
               l "[ghost_sub!c] [conj('ghost', 'is', 'are')] back now, but we can never step back in that same river, pretend that it never happened."
               l "I suppose it's a good thing our family is reunited since that might be the only way to heal this."
               l "I'm guessing your motivations were pure, but you do know how horrifying what you just did was, right?"
               l "I'm trying to keep myself calm but this is all too much for me."
               l "I think it's just better if we go our seperate ways [persistent.name]. Forever."
               l "Goodbye."
               n "[date_sub!c] [conj('date', 'rushes', 'rush')] in the direction where [persistent.date_sis] and [date_pos] parents ran off into, never to be seen again."
               #Ending
               $ lilithAliveEnding = True
               $ ending_check = "traumaReunion"
               jump gameOver

label triumvirate_ending:
     #TODO: For this ending you need to find Moon, Sun and Lake. They summon you when the game restarts again.
     #You are Raven(prince), god of death and endings, and all stories need these. They ask you to join them as they journey to other works, to other media.
     #When you then retry the game it says it all was merely a dream. Or maybe this game is the dream of the raven that flew away with the three figures?
     #It would explain so many references to ravens.
     n "As such you and the trinity leave together for another world to touch and be touched by."
     n "What kind of story will you set sail for?"
     #A reference to all the potential game ideas
     menu:
          "I really liked the forest, what about something set in one again?":
               n "Really? Haven't you spent like most of your time there already?"
               n "Atleast, I'm fairly certain most of the content was in the forest."
               n "Oh well, who am I to judge? I just think you'll have your fill of forests by the time you're done with that world."

          "...Did you ever read Poe?":
               n "Ah, quite fitting. Given that you are a raven and all."
               n "Still, what does that mean? Do you want to play through a particular story?"
               n "There are quite a few, so which one do you specifically mean?"
               menu:
                    "Yes.":
                         n "Fine, be like that."
                         n "I just hope I won't have to be the one to narrate that mess..."

          "How about another dating game?":
               n "Hmm?... Oh right, this was kind of supposed to be that, wasn't it?"
               n "A wise choice! Let's just hope this time there will be no shenanigans."
               g "Ah but where is the fun in that?"

     if equipment_count("?????") > 0:
          n "Yet, you do not stay long in this world. As you peak through the crystal you grow painfully aware of how fictious this world is."
          n "It is yet another prison, even if the shape and look varies."
     jump gameOver

label before_main_menu:
     $ profile_clear_saves_after_persistent_wipe()
     $ profile_sync_active(save_persistent=True)
     if (persistent.date_sis is None or persistent.date_dad is None or persistent.date_ghost is None  or persistent.date_mom is None or persistent.mysteriousCallerName is None):
          $ reset_to_default_names()
