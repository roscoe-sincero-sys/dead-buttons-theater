from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')
VOICES = {
    'Brain': 'en-US-JennyNeural', 'Pinky': 'en-US-GuyNeural',
    'Harry': 'en-GB-RyanNeural', 'Kumar': 'en-IN-PrabhatNeural',
    'Support': 'en-US-AriaNeural',
}
# A vertical bar separates caption cues. The last field controls the reaction pause.
BEATS = [
    ('why', 'Brain', 'The license is still expired. | I’m asking support why they didn’t warn us.', .31),
    ('renew', 'Pinky', 'We could also ask how to renew it.', .21),
    ('process', 'Brain', 'First we find out where the process broke down.', .42),
    ('count', 'Support', 'We sent renewal reminders thirty days, fourteen days, | and one day before expiration.', .45),
    ('whom', 'Brain', 'To whom?', .30),
    ('reply', 'Support', 'The account owner. We also received your reply.', .40),
    ('read', 'Brain', 'Read it.', .37),
    ('quote', 'Support', 'Please stop emailing me. | Kumar put it on my calendar.', 1.12),
    ('calendar', 'Kumar', 'I set it to remind you every day for three weeks.', .35),
    ('separate', 'Brain', 'That’s a separate issue.', .28),
    ('column', 'Harry', 'Separate column. Same deadline.', .35),
    ('yesterday', 'Brain', 'Ask if they can renew it as of yesterday.', .32),
    ('invoice', 'Support', 'We can renew it today. | The invoice is in the email you replied to.', .39),
    ('click', 'Brain', 'Pinky, click the link.', .37),
    ('share', 'Pinky', 'I can see it. You’re the one sharing.', .22),
    ('blue', 'Brain', 'Just click the blue button.', .57),
    ('grey', 'Pinky', 'Yours is blue. Mine says “view only.”', .31),
    ('email', 'Brain', 'Then send me the email.', .35),
    ('already', 'Kumar', 'The one you already replied to?', .43),
    ('reminder', 'Brain', 'Yes. And could you set a reminder?', .63),
    ('ending', 'Harry', 'I’ll put it on your calendar.', .88),
]
