from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')

# Bars split captions. The last value is a pause after the line.
BEATS = [
    ('minute', 'Brain', 'One minute left. Pinky, why is Pay Now grey?', .33),
    ('show', 'Pinky', 'I’ve got the error. Let me share my screen.', .34),
    ('tracker', 'Brain', 'Before you do, did you log it in the tracker?', .35),
    ('yes', 'Pinky', 'Yes.', .36),
    ('support', 'Brain', 'And did you tell support?', .33),
    ('twice', 'Pinky', 'Twice.', .61),
    ('time', 'Harry', 'That’s fifteen minutes.', .39),
    ('extend', 'Brain', 'Click Extend Meeting.', .67),
    ('grey', 'Pinky', 'Extend is grey. The next slot is booked.', .42),
    ('row', 'Brain', 'You’re on the wrong row. Click our meeting.', .37),
    ('right', 'Pinky', 'I am. There’s another meeting starting now.', .38),
    ('same', 'Kumar', 'Same four people. Same link.', .41),
    ('purpose', 'Brain', 'What’s that one for?', .34),
    ('keep', 'Harry', 'Keeping standups to fifteen minutes.', .64),
    ('stay', 'Brain', 'Good. Keep the call open.', .42),
    ('error', 'Pinky', 'Can I show the error now?', .40),
    ('review', 'Brain', 'After we discuss where the time went.', 1.10),
]
