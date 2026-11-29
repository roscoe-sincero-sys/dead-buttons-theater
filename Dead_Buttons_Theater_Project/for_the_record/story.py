from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')
VOICES = {'Brain':'en-US-JennyNeural', 'Pinky':'en-US-GuyNeural', 'Harry':'en-GB-RyanNeural', 'Kumar':'en-IN-PrabhatNeural'}
# A vertical bar marks a natural caption break in a long line.
# The last value leaves silence for the response, the click or the reaction shot.
BEATS = [
    ('minutes', 'Harry', "What should I put in the minutes under “proposed fix”?", .24),
    ('expired', 'Brain', 'The web app license expired this morning. | Pinky, turn your clock back a month.', .22),
    ('laptop', 'Pinky', 'My laptop? The app runs on a server.', .26),
    ('shareware', 'Brain', 'Worked on thirty-day shareware. Share your screen.', .17),
    ('dentist', 'Pinky', 'I am. Unless you also have a root canal at two.', .44),
    ('button', 'Brain', 'Click “Change date and time.”', .36),
    ('disabled', 'Pinky', 'Both buttons are grey. I don’t have permission.', .23),
    ('expert', 'Brain', 'Pinky, I’m a full-stack developer. | I deployed that app to production myself.', .22),
    ('middle', 'Brain', 'You’re clicking it wrong. In the middle. Let me hear it.', .28),
    ('mic', 'Pinky', 'Hang on. I’ll move the mouse closer to the microphone.', 1.15),
    ('heard', 'Harry', 'For the record, I heard a click.', .25),
    ('change', 'Kumar', 'Any change on the screen?', .27),
    ('finger', 'Pinky', 'One new fingerprint.', .49),
    ('server', 'Brain', 'Fine. We’ll change the server clock.', .18),
    ('risks', 'Kumar', 'What about logins? SSL certificates? | Last night’s scheduled jobs?', .32),
    ('mouseissue', 'Brain', 'Harry, just put down “mouse issue.”', .32),
    ('link', 'Harry', 'Pinky, try the link I put in chat.', .42),
    ('form', 'Pinky', 'It opened. License renewal. | The owner has to sign.', .28),
    ('owner', 'Kumar', 'Who’s the owner?', .34),
    ('brainowner', 'Pinky', 'You are, Brain.', .76),
    ('where', 'Brain', 'Where do I click?', .40),
    ('share', 'Pinky', 'Share your screen.', .7),
]
