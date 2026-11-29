from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')
VOICES = {
    'Brain': 'en-US-JennyNeural', 'Pinky': 'en-US-GuyNeural',
    'Harry': 'en-GB-RyanNeural', 'Kumar': 'en-IN-PrabhatNeural',
}
# A vertical bar is a caption break. The last field is the pause before the next line.
BEATS = [
    ('one_button', 'Brain', 'The payments app is still down. | I’ve built a one-button recovery plan.', .32),
    ('laptop', 'Pinky', 'My laptop still won’t let me change the date. Both buttons are grey.', .23),
    ('credentials', 'Brain', 'I’ll drive. I’m a full-stack developer. | I deployed that app myself.', .25),
    ('present', 'Pinky', 'Okay. Share your screen.', .58),
    ('rollback', 'Brain', 'Here. One click to roll the server clock back a day.', .24),
    ('risks', 'Kumar', 'What about logins? SSL certificates? | The jobs that already ran overnight?', .20),
    ('watch', 'Brain', 'Watch the button, Kumar.', .70),
    ('restored', 'Brain', 'There. Service restored.', .37),
    ('still', 'Pinky', 'My browser still says the license expired.', .19),
    ('refresh', 'Brain', 'Refresh it.', .22),
    ('i_did', 'Pinky', 'I did. Did you?', .49),
    ('white_space', 'Harry', 'Brain, click the empty space next to the title.', .23),
    ('why', 'Brain', 'Why would I click there?', .22),
    ('humor', 'Harry', 'Humor me.', 1.58),
    ('deck', 'Kumar', 'At least the slide deck is back online.', .30),
    ('proof', 'Brain', 'It’s a proof of concept.', .24),
    ('owner', 'Pinky', 'Can you open the real renewal page? You’re still the account owner.', .39),
    ('grey', 'Brain', 'It wants me to sign in. The Renew button is grey.', .31),
    ('sign_in', 'Pinky', 'Right. Sign in first.', .28),
    ('for_me', 'Brain', 'Can you just click it for me?', .30),
    ('circle', 'Pinky', 'I can draw you a circle.', .55),
    ('minutes', 'Harry', 'I’ll put “sign in” under phase two.', .80),
]
