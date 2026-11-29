from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')
VOICES = {
    'Brain': 'en-US-JennyNeural', 'Pinky': 'en-US-GuyNeural',
    'Harry': 'en-GB-RyanNeural', 'Kumar': 'en-IN-PrabhatNeural',
}
# Caption breaks are marked with a bar. The final field is a reaction pause in seconds.
BEATS = [
    ('renewed', 'Brain', 'I signed the renewal. The license is active. | Let’s close the ticket.', .28),
    ('test', 'Pinky', 'I’m running a payment test from a customer account.', .25),
    ('worked', 'Brain', 'I already clicked Pay Now. It worked.', .50),
    ('which', 'Kumar', 'Which account?', .30),
    ('mine', 'Brain', 'Mine. I built the payments page, Kumar.', .26),
    ('notes', 'Harry', 'I’ll write “works for Brain.”', .39),
    ('grey_pay', 'Pinky', 'On the customer account, Pay Now is grey.', .23),
    ('actual', 'Brain', 'Click the actual button, Pinky.', .60),
    ('this', 'Pinky', 'This is the actual button.', .38),
    ('compare', 'Kumar', 'Same page. Same invoice. | Staff can pay. Customers can’t.', .29),
    ('separate', 'Brain', 'That sounds like a separate ticket.', .27),
    ('title', 'Harry', 'This one is called “Customers can’t pay.”', .44),
    ('close', 'Brain', 'Put “license renewed” in the resolution. Close it.', .23),
    ('owner', 'Harry', 'You own the ticket. Only you can close it.', .34),
    ('done', 'Brain', 'Done.', .61),
    ('reopen', 'Pinky', 'Can we reopen it? I’ve got the screenshot.', .24),
    ('ahead', 'Brain', 'Go ahead.', 1.03),
    ('grey_reopen', 'Pinky', 'Reopen is grey too.', .60),
    ('dashboard', 'Harry', 'Let me refresh the dashboard. | Zero open payment tickets.', .33),
    ('zero', 'Kumar', 'Zero successful customer payments.', .31),
    ('green', 'Brain', 'Can you put the zero in green?', .63),
    ('which_zero', 'Harry', 'Which zero?', .88),
]
