
label gdwl_functions:
    init python:

        def check_death_skip(death_id):
            # Increments the seen-count for this death and returns the new total.
            # Also remembers the cause so gameOver can log it for the graveyard.
            store.death_cause = death_id
            if persistent.death_seen_counts is None:
                persistent.death_seen_counts = {}
            count = persistent.death_seen_counts.get(death_id, 0) + 1
            persistent.death_seen_counts[death_id] = count
            return count

        def is_death_skipped(death_id):
            # Returns True if the player has opted in to always skip this death.
            if persistent.death_skip_always is None:
                persistent.death_skip_always = {}
            return persistent.death_skip_always.get(death_id, False)

        def set_death_always_skip(death_id):
            # Marks this death to always be skipped from now on.
            if persistent.death_skip_always is None:
                persistent.death_skip_always = {}
            persistent.death_skip_always[death_id] = True

        def death_skip_prompt(death_id):
            # First-time message is picked by the order this death_id was first encountered.
            # Repeat visits to the same death use a separate set of repeat messages.
            if persistent.death_skip_prompt_counts is None:
                persistent.death_skip_prompt_counts = {}
            if persistent.death_skip_id_order is None:
                persistent.death_skip_id_order = []

            # Assign an encounter-order index to this death_id the first time it appears.
            if death_id not in persistent.death_skip_id_order:
                persistent.death_skip_id_order.append(death_id)
            order_index = persistent.death_skip_id_order.index(death_id)

            # Track how many times THIS death's prompt has been shown.
            count = persistent.death_skip_prompt_counts.get(death_id, 0)
            persistent.death_skip_prompt_counts[death_id] = count + 1

            # First-time messages — indexed by encounter order across all deaths.
            first_messages = [
                "You've been here before, haven't you? Just not quite here. Want to skip to the end?",
                "Another ending you already know. Shall we just get to it?",
                "You're getting quite the collection of these. Skip ahead?",
                "At this point I'm not sure why I keep asking. Do you want to skip or not?",
            ]

            # Repeat messages — used when the player has already seen this prompt for this death.
            repeat_messages = [
                "You chose to see it anyway last time and the ending didn't change. Still want to go through all of it again?",
                "Still? Alright. Though I think we both know how this ends.",
                "I'll keep asking as long as you keep coming back. Skip to the end?",
            ]

            if count == 0:
                if death_id == "burger_death_1" and order_index == 0:
                    return "test"
                return first_messages[min(order_index, len(first_messages) - 1)]
            else:
                return repeat_messages[min(count - 1, len(repeat_messages) - 1)]
        
        def launch_quest_game(filename):
            import subprocess, os
            exe = os.path.join(renpy.config.basedir, "quest_player", "Quest.exe")
            quest_file = os.path.join(renpy.config.gamedir, "gallery", filename)
            subprocess.Popen([exe, quest_file])

        def get_lilith_current_loop_memory(location=None):
            global lilithCurrentLoopMemory
            if lilithCurrentLoopMemory is None:
                lilithCurrentLoopMemory = {}
            if location is None:
                location_keys = ["burger", "cafe", "chinese", "beach", "kokiri"]
                for key in location_keys:
                    if globals().get(key, False):
                        location = key
                        break
            if location is None:
                return {}
            if location not in lilithCurrentLoopMemory:
                lilithCurrentLoopMemory[location] = {}
            return lilithCurrentLoopMemory[location]

        def reset_lilith_current_loop_memory(location=None):
            global lilithCurrentLoopMemory
            if lilithCurrentLoopMemory is None:
                lilithCurrentLoopMemory = {}
            memory = get_lilith_current_loop_memory(location)
            for key in list(memory.keys()):
                value = memory[key]
                if isinstance(value, bool):
                    memory[key] = False
                elif isinstance(value, (int, float)):
                    memory[key] = 0
                elif isinstance(value, str):
                    memory[key] = ""
                elif isinstance(value, list):
                    memory[key] = []
                elif isinstance(value, dict):
                    memory[key] = {}
                else:
                    memory[key] = False
            return memory

        def record_attitude_event(event_name, is_positive):
            if not event_name:
                return
            attitude_memory = get_lilith_current_loop_memory("attitude")
            if not isinstance(attitude_memory.get("positive"), list):
                attitude_memory["positive"] = []
            if not isinstance(attitude_memory.get("negative"), list):
                attitude_memory["negative"] = []
            bucket = "positive" if is_positive else "negative"
            if event_name not in attitude_memory[bucket]:
                attitude_memory[bucket].append(event_name)

      

        def flash_screen(color_name="red", duration=0.5): 
            renpy.show(color_name, layer="overlay")
            renpy.pause(duration, hard=True)
            renpy.hide(color_name, layer="overlay") #An attempt to make the screen flash also go over the foreground

        def love_meter_result(alwaysJump):
            if love_meter <= 0 or alwaysJump == True:
                #Check for the location to send to the right place.
                if kokiri == True:
                    renpy.jump("angryLilith")
                elif beach == True:
                    "Filler"
                    #TODO: Make an angry [persistent.date] beach part once you start working on the beach.
                else:
                    renpy.jump ("car_death")
        def love_meter_updater(alwaysJump):
            global love_points
            global love_meter
            global minor_love_offence
            global major_love_offence
            global minor_love_comfort
            global major_love_comfort
            attitude_memory = get_lilith_current_loop_memory("attitude")
            love_meter += love_points
            if love_points == -1:
                minor_love_offence += 1
                persistent.minor_love_offence_counter += 1
            elif love_points <= -2:
                major_love_offence += 1
                persistent.major_love_offence_counter += 1

            if love_points == 1:
                minor_love_comfort += 1
                persistent.minor_love_comfort_counter += 1
            elif love_points >= 2:
                major_love_comfort += 1
                persistent.major_love_comfort_counter += 1

            attitude_memory["minor_love_offence"] = minor_love_offence
            attitude_memory["major_love_offence"] = major_love_offence
            attitude_memory["minor_love_comfort"] = minor_love_comfort
            attitude_memory["major_love_comfort"] = major_love_comfort
            love_points = 0
            if alwaysJump == True:
                love_meter_result(True)
            else:
                love_meter_result(False)


        def family_curiosity_checker():
            global family_ask
            global james_interest
            global james_obsession
            global david_interest
            global david_obsession
            global lila_interest
            global lila_obsession
            global abigail_interest
            global abigail_obsession
            global fam_obsession
            global fam_pronoun
            global no_fam_obsession
            global james_involved
            family_ask += 1
            if family_ask == 3:
                family_ask = 0
                if kokiri_chatchar_abigail == True:
                    if kokiri_chatchar_abigail_counter == 2:
                        abigail_interest = True

                    elif kokiri_chatchar_abigail_counter == 3:
                        abigail_obsession = True
                elif kokiri_chatchar_david == True:
                    if kokiri_chatchar_david_counter == 2:
                        david_interest = True

                    elif kokiri_chatchar_david_counter == 3:
                        david_obsession = True
                elif kokiri_chatchar_james == True:
                    if kokiri_chatchar_james_counter == 2:
                        james_interest = True

                    elif kokiri_chatchar_james_counter == 3:
                        james_obsession = True
                elif kokiri_chatchar_lila == True:
                    if kokiri_chatchar_lila_counter == 2:
                        lila_interest = True

                    elif kokiri_chatchar_lila_counter == 3:
                        lila_obsession = True





                if james_interest == True:
                    fam_obsession = persistent.date_ghost
                elif james_obsession == True:
                    fam_obsession = persistent.date_ghost
                    only_one_asked = True
                    fam_pronoun = "him"

                elif david_interest == True:
                    fam_obsession = "David"
                elif david_obsession == True:
                    fam_obsession = "David"
                    only_one_asked = True
                    fam_pronoun = "him"

                elif abigail_interest == True:
                    fam_obsession = persistent.date_sis
                elif abigail_obsession == True:
                    fam_obsession = persistent.date_sis
                    only_one_asked = True
                    fam_pronoun = "[sis_obj]"

                elif lila_interest == True:
                    fam_obsession = "[mom_parShort]"
                elif lila_obsession == True:
                    fam_obsession = "[mom_parShort]"
                    only_one_asked = True
                    fam_pronoun = "[mom_obj]"

                if only_one_asked == True:

                    renpy.say(l, "You know, you seem to have quite an interest in [fam_obsession].")
                    if fam_obsession == "[persistent.date_ghost]":
                        renpy.say(l, "You haven't been using info about [ghost_obj] to try to \"win\" the game, right?")

                    else:
                        renpy.say(l, "You haven't involved [fam_pronoun] in all of this yet, right?")


                else:
                    if fam_obsession == True:
                        renpy.say (l, "You know, you seem to have quite an interest in my family, [fam_obsession] in particular.")
                        if fam_obsession == "[persistent.date_ghost]":
                            renpy.say (l, "You haven't been using info about [ghost_obj] and my family to try to \"win\" the game, right?")
                        else:
                            renpy.say (l, "You haven't involved [fam_pronoun] or anyone else in all of this yet, right?")

                    else:
                        renpy.say (l, "You know, you seem to have quite an interest in my family.")
                        renpy.say (l, "You haven't involved them yet in all of this, right?")
                        no_fam_obsession = True

                if fam_obsession == "David":
                    renpy.say(l, "I don't want to have anything to do with [dad_obj] ever again or I atleast don't want to have [dad_obj] involved in any of this.")
                elif fam_obsession == "[persistent.date_mom]":
                    renpy.say (l, "I don't want to involve [mom_obj] in any of this. [mom_sub!c] [conj('has', 'have')] looked out for me for my entire life [persistent.name]")
                    renpy.say (l, "She doesn't deserve to be dragged into this mess.")
                elif fam_obsession == "[persistent.date_sis]":
                    renpy.say(l, "I don't want to involve [sis_obj] [persistent.name]. [sis_sub!c] means too much to me and I would hate to make [sis_obj] go through the same situation we are currently in.")
                else:
                    renpy.say(l, "It doesn't really impact them directly, I am the only one that keeps dying so I think it's better to leave them out of this mess.")

                if no_fam_obsession == True:
                    renpy.say (l, "[persistent.date] studies your face, seemingly in an attempt to gauge your reaction to [date_pos] next question.")
                    renpy.say (l, "You haven't involved them yet.... have you?")
                else:
                    if james_involved:
                        if fam_obsession == "[persistent.date_ghost]":
                            renpy.say(l, "Although I am fine with sharing stories about [persistent.date_ghost] I don't want you to use any memories of [ghost_obj] to further benefit you.")
                            renpy.say (l, "It already hurts enough just to have to live with these memories.")
                            if only_one_asked == True:
                                renpy.say(l, "[persistent.date] studies your face, seemingly in an attempt to gauge your reaction to [date_pos] next question.")
                                renpy.say (l, "You haven't used anything [persistent.date_ghost]-related to your befit yet... have you?")
                                persistent.abusedJamesInfo_knowledge = True

                            else:
                                renpy.say (l, "I would also prefer it if you didn't involve anyone of my family into this.")
                                renpy.say(l, "[persistent.date] studies your face, seemingly in an attempt to gauge your reaction to [date_pos] next question.")
                                renpy.say (l, "You haven't involved anyone yet.... have you?")
                        else:
                            renpy.say (l, "And although I am fine with sharing stories about [persistent.date_ghost] I don't want you to use any memories of [ghost_obj] to further benefit you. It already hurts enough just to have to live with these memories.")

                renpy.jump("didYouInvolveFamily")

        def family_curiosity_checker_movetox(): #This function moves you back to the right story about [persistent.date]'s family if you promise to not use them for your own gain.
            if familyCheck_talkedDavid == True:
                renpy.say (l, "Now that that is cleared up, what would you like to talk about [persistent.name]?")
                renpy.jump("talkKokiri")
            else:
                renpy.say (l, "Now, you asked for another story right?")
            if kokiri_chatchar_abigail_recent == True:
                renpy.jump("askAboutAbigail_tellMeAbout_" + str(kokiri_chatchar_abigail_counter))

            elif kokiri_chatchar_david_recent == True:
                renpy.jump("askAboutDavid_tellMeAbout_" + str(kokiri_chatchar_david_counter))


            elif kokiri_chatchar_james_recent == True:
                renpy.jump("askAboutJames_tellMeAbout_" + str(kokiri_chatchar_james_counter))

            elif kokiri_chatchar_lila_recent == True:
                renpy.jump("askAboutLila_tellMeAbout_" + str(kokiri_chatchar_lila_counter))

        def kokiri_conversation_silent(check_count=None):
            kokiri_silentMoment = True
            effective_count = check_count if check_count is not None else kokiri_conversation
            kokiri_meteoritewarn(effective_count)
            if effective_count == 2:
                if kokiri_meteorite_alert or kokiri_alternateplace == True: #The meteorite doesn't hit [persistent.date].
                    renpy.jump("kokiri_death_1_prevented")
                else:
                    renpy.jump("kokiri_death_1")

            else:
                renpy.say (n, "[persistent.date] grows quiet for a moment. [date_sub!c] [conj('date', 'gives', 'give')] you an expecting look, as if [date_sub] [conj('date', 'is', 'are')] waiting for you to say something.")
                renpy.jump("silentconversationsbackontrack")

        def kokiri_call_potentialdeathcheck():
            global kokiri_call_death_1_check
            global kokiri_call_death_2_check
            persistent.kokiri_call_death = True
            if kokiri_alternateplace == True:
                #The meteorite death check is not needed here, it is very far from her.
                #The car one does happen though.

                renpy.say (n, "The same meteorite that had previously ended up cutting your date with [persistent.date] short now passes by [date_obj], unnoticed as it breaks into several smaller pieces." )
                renpy.say (n, "They spreads across the entire forest, none of them landing even near [date_obj].")
                renpy.say (n, "You can't help but smile at the thought.")
                renpy.say (n, "[persistent.date] is so focussed on [date_pos] conversation that [date_sub] can't even suspect [date_pos] past death.")
                renpy.say (n, "You think it's better that way, ignorance is bliss.")
                if car_caught == True:
                    renpy.say (n, "While [persistent.date] is engrossed in [date_pos] conversation you notice the Red-Sedan isn't showing up. Looks like your call to the police worked wonderfully.")
                else:
                    kokiri_call_death_2_check = True
                    renpy.jump("kokiri_death_2")
            else:
                if kokiri_meteorite_alert == True:
                    renpy.say (n, "The meteorite breaks into many different parts that spread all around the forest. One of them lands right where [persistent.date] was sitting.")
                    renpy.say (n, "For a brief moment you are reminded of the horible state [date_sub] [conj('date', 'was', 'were')] in when it hit [date_pos] head.")
                    renpy.say (n, "You try to shake the feeling it gives you away and you half-succeed.")
                    renpy.say (n, "[persistent.date] [conj('date', 'looks', 'look')] at you with visible shock in [date_pos] eyes, knowing that [date_sub] [conj('date', 'does', 'do')]n't have much time left you point at the phone and motion [date_obj] to continue calling.")
                    renpy.say (n, "[date_sub] nods and frowns slightly, [date_sub] understands very well what you are not saying directly but thinking nonetheless.")
                    renpy.say (n, "The end is near.")
                    renpy.say (n, "[date_pos!c] end is near.")
                    renpy.say (n, "It might not be the meteorite.")
                    renpy.say (n, "It might not be right now.")
                    renpy.say (n, "But it will be something else.")
                    renpy.say (n, "It will happen soon.")
                    if car_caught == True:
                        renpy.say (n, "While [persistent.date] is engrossed in [date_pos] conversation you notice the Red-Sedan isn't showing up. Looks like your call to the police worked wonderfully.")

                    else:
                        kokiri_call_death_2_check = True
                        renpy.jump("kokiri_death_2")
                else:
                    kokiri_call_death_1_check = True
                    renpy.jump("kokiri_death_1")


        def kokiri_meteoritewarn(check_count=None):
            #Put this function at the front of the continue talking
            global met_check
            global kokiri_meteorite_alert
            global kokiri_meteorite_no_alert
            global kokiri_conversation

            effective_count = check_count if check_count is not None else kokiri_conversation
            if effective_count == 2:
                if persistent.kokiri_death_1 == True:
                    if kokiri_alternateplace == False:
                        renpy.say(n, "Suddenly you are plagued with a vision of the meteorite that killed [persistent.date]. You should probably try to warn [date_obj] this time.", interact=False)
                        met_check = menu([("You might want to sit on my right instead of my left first. Something's coming soon.","meteorite_warn"),("*Don't warn [date_obj].*","no_meteorite_warn")])
                        if met_check == "meteorite_warn":
                            kokiri_meteorite_alert = True
                        else:
                            kokiri_meteorite_no_alert = True

        def resetRegularFlags():


            # Set variables that need other default values
            globals()["love_meter"] = 3
            globals()["carDescription"] = ""
            globals()["changeableWord"] = ""
            globals()["neverEndingVariety"] = ""
            reset_lilith_current_loop_memory()
            globals()["dicenumber"] = 0
            globals()["dicenumber2"] = 0
            globals()["riddles"] = [{"rw": 0, "riddleAnswers": ""}, {"rw": 0, "riddleAnswers": ""}, {"rw": 0, "riddleAnswers": ""}]
            globals()["riddle_answer_time"] = 0.0
            globals()["riddle_answer_history"] = []
            globals()["rw_total"] = 0
            globals()["current_riddle"] = 0
            globals()["retry_variation"] = 0
            globals()["repeat_variation"] = 0
            globals()["skip_variation"] = 0
            globals()["family_ask"] = 0
            globals()["chinese_phoneTimeBeforeCaught"] = 0
            globals()["callsMade"] = 0
            globals()["kokiri_conversation"] = 0
            globals()["keySeenNow"] = False
            globals()["keyGot"] = False            
            
            
            globals()["met_check"] = ""
            globals()["tracker"] = 0
            globals()["questmade"] = 0
            globals()["love_points"] = 0
            globals()["eastername"] = ""
            globals()["minor_love_comfort"] = 0
            globals()["minor_love_offence"] = 0
            globals()["major_love_comfort"] = 0
            globals()["major_love_offence"] = 0
            globals()["other_phone"] = 0

 
            global_vars = [
                "called_phone", "burger", "cafe", "chinese", "nightmare", "kokiri_cherishAllDates", "burgerbeenBefore", "burgerGreatTaste", "abby_phoneToldSisDies", "kokiri_griefHasNoTimeLimit", "kokiri_groundhog_lie", "kokiri_psychic_lie",
                "car_caught", "car_free", "groundhog", "psychic", "hugRequestedBeforeDeath",
                # Locations
                "burger_poem_cleancheck", "burgerBeenBefore","riddleSkip", "burgerBeenBeforeMultiple", "onlyBurgers", "burgerFanatic", "burger_alt", "brotherasked", "burger_nightmare", "kokiri_jamesTalkBlock",
                "cafedicecheat", "cafe_badLove_lowbar", "cafe_badLove_justafeeling", "peking", "orange", "kokiri_goalSurvive",
                "riddle_loop", "poem_conversation", "teaseDeath", "angryLilith", "kokiri_poemBad", "kokiri_promiseCancelDate",
                "kokiri_poems_rated_once", "kokiri_poems_rateblock", "kokiri_alternateplace", "kokiri_holdhand", "kokiri_scenery_headhurt", "kokiri_scenery_breakfrombreakingyourhead", "kokiri_scenery_gamegoal", "kokiri_meteorite_alert", "kokiri_meteorite_no_alert", "kokiri_finalTalk", "kokiri_call_death_2_check", "kokiri_call_death_1_check", "kokiri_death_4_playerResponse", "damoclesAsked", "big_sis_mode", "lilithAliveEnding", "kokiri_positiveDavidStory", "kokiri_familyContacted", "called_James", "kokiri_ToldLillyHowManyRetries", "kokiriSceneryWatched", "kokiri_scenery_shutUpLackOfSelfEsteem", "kokiri_poem_time_recent", "kokiri_poem_sun_recent", "kokiri_poem_marble_recent", "kokiri_poem_beach_recent", "kokiri_griefHasNoTimeLimit", "kokiri_silentMoment",  "kokiri_notReadyToLetGo", "kokiri_entered_alone"

                # Kokiri recent poems
                "kokiri_poem_snowwoman_recent", "kokiri_poem_shadowman_recent", "kokiri_poem_lights_recent", "kokiri_poem_bang_recent", "kokiri_poem_window_recent",
                # Booleans to see who you ask about the most at familyask in kokiri
                "kokiri_chatchar_abigail", "kokiri_chatchar_james", "kokiri_chatchar_lila", "kokiri_chatchar_david", "kokiri_call", "james_interest", "abigail_interest", "david_interest", "lila_interest", "james_obsession", "abigail_obsession", "david_obsession", "lila_obsession", "no_fam_obsession", "james_involved", "kokiri_chatchar_abigail_recent", "kokiri_chatchar_james_recent", "kokiri_chatchar_david_recent", "kokiri_chatchar_lila_recent", "familyCheck_talkedDavid",
                # Conversation trackers
                "conversationtracker_poems", "conversationtracker_tellheraboutnarrator", "conversationtracker_questmade", "conversationtracker_abigail", "conversationtracker_david", "conversationtracker_james", "conversationtracker_lila", "conversationtracker_blamedavid", "conversationtracker_poem_window", "conversationtracker_poem_snowwoman", "conversationtracker_poem_shadowman", "conversationtracker_poem_lights", "conversationtracker_poem_bang", "conversationtracker_mayo", "conversationtracker_determinism", "conversationtracker_crosser", "conversationtracker_becomeGame", "conversationtracker_nightmares",
                # Other flags
                "abby_askedAboutGameTheme", "nmDetect", "mDetect", "hard_rude", "easy_rude", "demetrius", "adriel", "currentcar", "bookloverTalked", "musicloverTalked", "phone_wrongPassword_graceSystem", "burger_explosion_outside", "onlyDates", "davidPromise", "abbyCalled", "lilaCalled", "jamesCalled", "davidCalled", "policeCalled", "rockMode_rockBand", "rockModeBackToStart", "reunion_davidPresent", "reunion_lilaPresent", "dumboStoryTold", "endRiddleTalk",  
                # Beach
                "beachStart_doneBook", "beachStart_doneDunes", "beachStart_doneBeach", "beachStart_doneFriterie", "beachStart_doneIce", "beachStart_doneCinema", "ice", "raintalked",
                # QOL-settings
                "no_nightmare", "hypotheticalBurger", "fakeBurger"
            ]

            for var in global_vars:
                if var == "burger_poem_cleancheck":
                    globals()[var] = ""
                else:
                    globals()[var] = False
            globals()["burger_poem_cleancheck"] = ""

            
        def showContinueTalk():
            global showContinueTalkKokiri
            if conversationtracker_poems or conversationtracker_questmade:
                showContinueTalkKokiri = True
            else:
                showContinueTalkKokiri = False

        def dwindlingReturn():
            values = (
                riddles[0]["rw"],
                riddles[1]["rw"],
                riddles[2]["rw"]
            )

            # Strictly decreasing
            if values[0] > values[1] > values[2]:
                return "decr"

            # Strictly increasing
            elif values[0] < values[1] < values[2]:
                return "incr"

            # Decreasing, but not strictly
            elif values[0] >= values[1] >= values[2] and values[0] != values[2]:
                return "decr_false"

            # Increasing, but not strictly
            elif values[0] <= values[1] <= values[2] and values[0] != values[2]:
                return "incr_false"

            return False
                
        def progressUpToWoods():
            persistent.lildeaths = 9
            persistent.burger_death_1 = True
            persistent.burger_death_2 = True
            persistent.cafe_death_1 = True
            persistent.cafe_death_2 = True
            persistent.chinese_death_1 = True
            persistent.chinese_death_2 = True
            persistent.story_start_knowledge = True
            persistent.story_medium_knowledge = True
            persistent.story_end_knowledge = True
            persistent.psychic_answer_right_knowledge = True
            persistent.groundhog_answer_right_knowledge = True
            persistent.kokiri_knowledge = True

        def callKnowledge():
            
            persistent.abigail_call_knowledge = True
            persistent.drownRaven_knowledge = True             
            persistent.lilaCallRecievedAbbyProof_knowledge = True  
            persistent.david_love_knowledge = True            

            
            persistent.david_call_knowledge = True
            persistent.david_nolove_knowledge = True         
            persistent.david_blame_knowledge = True           
            persistent.davidPayedMoney_knowledge = True       
            persistent.david_apology_made_knowledge = True    

            
            persistent.james_call_knowledge = True
            persistent.jamesFakoutNumber_knowledge = True    
            persistent.lilithKeepsCalling_knowledge = True    
            persistent.keptJamesNumber_knowledge = True       
            persistent.james_story_knowledge = True           

            # Knowledge unlocked from calling [persistent.date_mom]
            persistent.lila_call_knowledge = True
            persistent.lilaCallNeedsAbbyProof_knowledge = True     
            persistent.lilaToldAbbyOpportunity_knowledge = True    

        def allProgress():
            progressUpToWoods()
            persistent.gallery_unlocked = True
            persistent.kokiri_death_1 = True
            persistent.kokiri_death_2 = True
            persistent.kokiri_death_3 = True
            persistent.kokiri_death_4 = True
            persistent.lilithKeepsCalling_knowledge = True
            persistent.kokiri_determinism_knowledge = True
            persistent.mayoFreak = True
            persistent.jamesconversation_becomethegame_knowledge = True
            persistent.burger_poem_knowledge = True
            persistent.lila_call_knowledge = True
            persistent.david_call_knowledge = True
            persistent.james_call_knowledge = True
            persistent.beachroute_visited_knowledge = True
            persistent.beach_knowledge = True
            persistent.david_apology_knowledge = True
            persistent.david_apology_made_knowledge = True
            persistent.lilithOpenToReunion_knowledge = True
            persistent.bedcheck_knowledge = True
            persistent.joke_knowledge = True
            persistent.quest_knowledge = True
            callKnowledge()

            
            
      
           
           
          
            
          
            
           
        
            
           
            
            
    jump after_setup

                

