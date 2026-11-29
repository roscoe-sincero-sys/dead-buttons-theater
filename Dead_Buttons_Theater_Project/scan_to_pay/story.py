from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')
VOICES = {
    'Brain': 'en-US-JennyNeural', 'Pinky': 'en-US-GuyNeural',
    'Harry': 'en-GB-RyanNeural', 'Kumar': 'en-IN-PrabhatNeural',
}
# Capture and scan sounds land in the gaps set by the final field.
BEATS = [
    ('code', 'Brain', 'I’ve added a way to pay without calling. | Scan the code.', .30),
    ('phone', 'Pinky', 'I’m on my phone. I can see the code.', .28),
    ('scan', 'Brain', 'Good. Scan it with your phone.', .28),
    ('same', 'Pinky', 'The same one I’m looking at?', .35),
    ('share', 'Brain', 'Share your screen.', .26),
    ('sharing', 'Pinky', 'I’m sharing the phone.', .32),
    ('screenshot', 'Kumar', 'Take a screenshot and open the link from the picture.', .71),
    ('opened', 'Pinky', 'It opened. I’m back on the same page.', .38),
    ('changed', 'Harry', 'What changed?', .32),
    ('bigger', 'Pinky', 'The code’s bigger.', .37),
    ('works', 'Brain', 'So the code works.', .32),
    ('links', 'Kumar', 'It links right back to itself.', .36),
    ('print', 'Brain', 'Print it. Scan it from paper.', .37),
    ('brochure', 'Harry', 'The brochure says paperless payments.', .32),
    ('test', 'Brain', 'The printout is just for the test.', .30),
    ('coming', 'Pinky', 'The print button works. It’s coming out now.', .76),
    ('paper', 'Pinky', 'I scanned the paper. Same page.', .40),
    ('through', 'Brain', 'Did anything go through?', .32),
    ('paid', 'Pinky', 'Yes. The printer charged me ten cents.', .51),
    ('note', 'Harry', 'I’ll put that under payments received.', .84),
]
