from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')
VOICES = {'Brain': 'en-US-JennyNeural', 'Pinky': 'en-US-GuyNeural', 'Harry': 'en-GB-RyanNeural', 'Kumar': 'en-IN-PrabhatNeural'}
# Phrases separated by a bar become individually timed captions.
BEATS = [
    ('monday', 'Brain', 'The web app license expired on Tuesday. | Pinky, make it Monday.', .27),
    ('laptop', 'Pinky', 'On my laptop? The app lives on a server.', .21),
    ('trial', 'Brain', 'Worked on thirty-day shareware. | Click “Change date and time.”', .38),
    ('grey', 'Pinky', 'It’s grey. So’s the button underneath.', .27),
    ('expert', 'Brain', 'I’m a full-stack developer. I deployed this app myself. | You’re clicking it wrong.', .16),
    ('end', 'Brain', 'Click the other end.', .40),
    ('rights', 'Pinky', 'That end wants an administrator too.', .43),
    ('poll', 'Brain', 'Fine. We’ll change the server clock. | Let’s put it to a vote.', .34),
    ('risks', 'Kumar', 'Before we do, what about logins? SSL certificates? | The jobs that already ran on Monday?', .18),
    ('two', 'Brain', 'Kumar, it’s a two-button poll.', .35),
    ('choices', 'Harry', 'What are the choices?', .19),
    ('proposal', 'Brain', 'Roll back the clock, or renew the license.', .31),
    ('harry', 'Harry', 'Renew. I’ve already worked one Monday this week.', .23),
    ('kumar', 'Kumar', 'So has payroll. Renew.', .33),
    ('waiting', 'Brain', 'Pinky? We’re waiting on you.', .30),
    ('pinky', 'Pinky', 'There you go.', .44),
    ('tally', 'Harry', 'Three for renewal. One for time travel.', .39),
    ('wrong', 'Brain', 'Pinky! You clicked the wrong one!', .22),
    ('first', 'Pinky', 'On the first try, too.', .42),
    ('change', 'Brain', 'Change your vote.', .21),
    ('closed', 'Pinky', 'How? You closed the poll.', .27),
    ('obvious', 'Brain', 'Well, obviously you can’t click it now. | See how the button’s grey?', 1.15),
    ('tag', 'Pinky', 'While I’ve got you, I have a Windows question.', .85),
]
