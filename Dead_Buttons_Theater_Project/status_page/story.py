from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')
VOICES = {
    'Brain': 'en-US-JennyNeural', 'Pinky': 'en-US-GuyNeural',
    'Harry': 'en-GB-RyanNeural', 'Kumar': 'en-IN-PrabhatNeural',
}
# The bar splits caption cues. The final value leaves room for the UI or a reaction.
BEATS = [
    ('start', 'Brain', 'The payments page is timing out. | I built a status page so customers don’t have to call.', .29),
    ('where', 'Pinky', 'Where’s the link?', .27),
    ('on', 'Brain', 'On the payments page.', .31),
    ('one', 'Pinky', 'The one that’s timing out?', .37),
    ('paste', 'Brain', 'I’ll paste it in chat.', .59),
    ('server', 'Kumar', 'Both pages are on the same server.', .30),
    ('checking', 'Pinky', 'It says checking status.', .33),
    ('what', 'Harry', 'What’s it checking?', .26),
    ('load', 'Pinky', 'If the page will load.', .38),
    ('green', 'Brain', 'Mine’s green. All systems operational.', .31),
    ('laptop', 'Kumar', 'That’s the preview on your laptop.', .27),
    ('same', 'Brain', 'It’s the same page.', .31),
    ('response', 'Pinky', 'The live one says no response.', .53),
    ('email', 'Harry', 'Should we send the outage email?', .32),
    ('once', 'Brain', 'We’ll send it once the status page confirms the outage.', .30),
    ('confirm', 'Pinky', 'I can confirm an outage.', .26),
    ('you', 'Brain', 'You’re not the status page.', .41),
    ('grey', 'Harry', 'The Send button’s grey.', .53),
    ('unlocks', 'Brain', 'It unlocks when the status check comes back.', .29),
    ('status', 'Pinky', 'What’s the status of that?', .31),
    ('tag', 'Harry', 'Checking.', .89),
]
