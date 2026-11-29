from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')
VOICES = {
    'Brain': 'en-US-JennyNeural', 'Pinky': 'en-US-GuyNeural',
    'Harry': 'en-GB-RyanNeural', 'Kumar': 'en-IN-PrabhatNeural',
}
# The vertical bar is a caption break. The final field leaves room for the reaction.
BEATS = [
    ('nine', 'Harry', 'It’s Friday at nine. The maintenance window is open.', .26),
    ('out', 'Kumar', 'Brain’s out. Who’s authorized to start it?', .32),
    ('grey', 'Pinky', 'Only Brain. Our Start Maintenance button is grey.', .40),
    ('leave', 'Harry', 'Then leave it. Can a customer pay right now?', .34),
    ('invoice', 'Pinky', 'I can open a test invoice.', .31),
    ('once', 'Kumar', 'Click once. Then wait.', .52),
    ('processing', 'Pinky', 'I clicked once. It says processing.', 1.41),
    ('receipt', 'Pinky', 'One dollar. One receipt.', .55),
    ('six', 'Harry', 'We’re six minutes into the maintenance window.', .31),
    ('up', 'Kumar', 'And the payment page still hasn’t gone down.', .42),
    ('join', 'Brain', 'I’ve got a minute. How did the maintenance go?', .32),
    ('tested', 'Harry', 'We didn’t start it. | We ran a payment test. It went through.', .33),
    ('change', 'Brain', 'What did you change?', .35),
    ('nothing', 'Pinky', 'Nothing. The controls are still grey.', .37),
    ('again', 'Brain', 'Then do the same thing next Friday.', .31),
    ('off', 'Kumar', 'Can you take next Friday off too?', .66),
    ('why', 'Brain', 'Why?', .51),
    ('tag', 'Harry', 'It’s the only thing we changed.', .87),
]
