from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')
VOICES = {
    'Brain': 'en-US-JennyNeural', 'Pinky': 'en-US-GuyNeural',
    'Harry': 'en-GB-RyanNeural', 'Kumar': 'en-IN-PrabhatNeural',
    'Menu': 'en-US-AriaNeural',
}
# The phone menu is heard through the call. It is not another meeting participant.
BEATS = [
    ('lunch', 'Brain', 'Pinky, we’ve added a phone menu for when you’re out at lunch.', .27),
    ('person', 'Pinky', 'Did we add another person?', .27),
    ('choices', 'Brain', 'We added choices.', .31),
    ('call', 'Kumar', 'I’ll call as a customer.', .46),
    ('menu', 'Menu', 'For payments, press one. | For a payment problem, press two. | For a supervisor, press three.', .29),
    ('one', 'Kumar', 'I’ll try payments.', .90),
    ('my_phone', 'Pinky', 'That’s my phone.', .42),
    ('two', 'Brain', 'Leave it. Try two, Kumar.', .86),
    ('still', 'Pinky', 'Still my phone.', .40),
    ('supervisor', 'Harry', 'Let’s try the supervisor.', .28),
    ('three', 'Kumar', 'Pressing three.', 1.01),
    ('transfer', 'Brain', 'Hello. One moment, I’ll transfer you.', .91),
    ('again', 'Pinky', 'That’s my phone again.', .39),
    ('asked', 'Kumar', 'I asked for a supervisor.', .27),
    ('supervised', 'Brain', 'You got one. I supervised the transfer.', .46),
    ('cover', 'Pinky', 'So who covers while I’m at lunch?', .27),
    ('answer', 'Brain', 'The phone menu.', .39),
    ('schedule', 'Harry', 'I’ll put the phone menu on the coverage schedule.', .38),
    ('tag', 'Pinky', 'Let me know when it starts taking calls.', .78),
]
