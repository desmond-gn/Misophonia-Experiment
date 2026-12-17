# sound.py: functions to make and play sounds for experiments
import numpy as np
import sounddevice as sd


def make_tone(frequency, duration, sr = 44100):
    """Make a pure tone.

    frequency : frequency of the tone in Hz (cycles per second)
    duration  : length of the tone in seconds
    sr        : sampling rate in samples per second, 44100 by default
    returns time (the time points, in seconds) and tone (values from -1 to 1)
    """
    nsamples = int(duration * sr)  # number of samples = duration x sampling rate
    time = np.arange(nsamples) / sr  # time points: 0, 1/sr, 2/sr, ...
    tone = np.sin(2 * np.pi * frequency * time)
    return time, tone


def play_sound(sample, volume = 0.1, sr = 44100):
    """Play a sound through the sound card.

    sample : any numpy array, e.g. a tone from make_tone, or noise
    volume : between 0 and 0.25; anything larger is reduced to 0.25 for safety
    sr     : sampling rate in samples per second, 44100 by default
    returns the 16-bit integer sound that was played
    """
    if volume > 0.25:  # FOR SAFETY: never play louder than 0.25
        print('volume too high, using 0.25')
        volume = 0.25
    sample = sample / np.max(np.abs(sample))  # scale to the range -1 to 1
    sample = volume * sample  # set the volume
    sample = sample * 32767  # scale to the range of the sound card
    sample = sample.astype(np.int16)  # the sound card expects 16-bit integers
    sd.play(sample, sr, blocking = True)  # wait until the sound finishes
    return sample


def pop_scales():
    """Return a dictionary of note names and their frequencies in Hz,
    for the octave starting at A = 440 Hz.
    """
    scales = dict()
    scales['A'] = 440
    scales['Bb'] = 466  # B flat
    scales['B'] = 494
    scales['C'] = 523
    scales['C#'] = 554  # C sharp
    scales['D'] = 587
    scales['Eb'] = 622  # E flat
    scales['E'] = 659
    scales['F'] = 698
    scales['F#'] = 740  # F sharp
    scales['G'] = 784
    scales['Ab'] = 831  # A flat
    return scales


def scale_lists():
    """Return the note names and their frequencies as two lists,
    in the same order as pop_scales.
    """
    scales = pop_scales()
    names = list(scales.keys())  # the keys, as a list
    frequencies = list(scales.values())  # the values, as a list
    return names, frequencies
