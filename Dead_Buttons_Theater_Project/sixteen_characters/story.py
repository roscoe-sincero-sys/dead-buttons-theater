from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')

# Bars split captions. The last value is a pause in seconds.
BEATS = [
    ('reset', 'Brain', 'Reset the test password. We need it to try Pay Now.', .32),
    ('long', 'Pinky', 'Sixteen characters. Save is grey.', .40),
    ('click', 'Brain', 'You’re clicking above it. Click Save.', .66),
    ('max', 'Pinky', 'I’m on it. Fifteen is the maximum.', .40),
    ('take', 'Brain', 'Take one off the end.', .62),
    ('min', 'Pinky', 'Now it says sixteen is the minimum.', .40),
    ('same', 'Harry', 'Same form?', .31),
    ('sameform', 'Pinky', 'Same form. One character later.', .45),
    ('rules', 'Kumar', 'The old form caps it at fifteen. | The new policy requires sixteen.', .36),
    ('wrote', 'Brain', 'I wrote that form. Fifteen was plenty.', .36),
    ('policy', 'Kumar', 'The policy shipped last night.', .35),
    ('when', 'Harry', 'When does the new form ship?', .35),
    ('month', 'Brain', 'Next month.', .46),
    ('people', 'Pinky', 'What do I tell people until then?', .36),
    ('help', 'Harry', 'We can update the help text.', .38),
    ('short', 'Brain', 'Use sixteen characters. | Keep it short.', .61),
    ('font', 'Pinky', 'What size font?', 1.06),
]
