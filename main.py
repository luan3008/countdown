for index in range(5):
    music.play(music.tone_playable(262, music.beat(BeatFraction.QUARTER)),
        music.PlaybackMode.UNTIL_DONE)
    basic.show_number(3 - index)
music.play(music.tone_playable(392, music.beat(BeatFraction.WHOLE)),
    music.PlaybackMode.UNTIL_DONE)
basic.show_string("Go")