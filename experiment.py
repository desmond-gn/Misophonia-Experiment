import numpy as np
from numpy import random
rng = random.default_rng()

def get_response(prompt, validresponses):
    ix = True
    while ix:
        response = input(prompt)
        if response in validresponses:
            print(response)
            ix = False
        else:
            print("Invalid Response, Try Again")
            
    return response

def two_intervals(sound1, sound2, silence=0.5, sr=44100):
    order = rng.permutation([1, 2])
    gap = np.atleast_1d(np.zeros(int(silence * sr)))
    s1 = np.atleast_1d(sound1)
    s2 = np.atleast_1d(sound2)

    if order[0] == 1:
        stimulus = np.concatenate([s1, gap, s2])
    else:
        stimulus = np.concatenate([s2, gap, s1])
    return stimulus, order

def trial(f, df, sound_module, duration=0.5, silence=0.25, sr=44100):
    _, tone1 = sound_module.make_tone(f, duration, sr=sr)
    _, tone2 = sound_module.make_tone(f + df, duration, sr=sr)

    stimulus, order = two_intervals(tone1, tone2, silence=silence, sr=sr)
    # order[0] == 1 -> tone1 (f) first, tone2 (f + df) second -> higher frequency is 2
    # order[0] == 2 -> tone2 (f + df) first, tone1 (f) second -> higher frequency is 1
    correct_answer = 2 if order[0] == 1 else 1

    sound_module.play_sound(stimulus, sr=sr)
    user_response = int(get_response("Which tone had a higher frequency (1 or 2)? ", ["1", "2"]))
    is_correct = user_response == correct_answer
    return df, correct_answer, user_response, is_correct


    