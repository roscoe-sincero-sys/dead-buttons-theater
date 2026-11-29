from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')
VOICES = {
    'Brain': 'en-US-JennyNeural', 'Pinky': 'en-US-GuyNeural',
    'Harry': 'en-GB-RyanNeural', 'Kumar': 'en-IN-PrabhatNeural',
}
# The bar separates caption cues. The last field controls the pause after the line.
BEATS = [
    ('back', 'Brain', 'The status page is back. | Let’s log how long payments were down.', .28),
    ('down', 'Pinky', 'Payments went down at nine. They came back at ten.', .27),
    ('six', 'Brain', 'My dashboard says six minutes.', .29),
    ('up', 'Kumar', 'That’s six minutes of uptime. | The clock started when service came back.', .33),
    ('planned', 'Brain', 'Fine. Harry, put the missing hour down as planned maintenance.', .32),
    ('was', 'Harry', 'Was it planned?', .30),
    ('now', 'Brain', 'I’m planning it now.', .39),
    ('past', 'Kumar', 'The calendar won’t schedule a window in the past.', .27),
    ('time', 'Brain', 'Pinky, click the start time.', .31),
    ('save', 'Pinky', 'It already says nine. Save is grey.', .55),
    ('back_hour', 'Brain', 'Then turn your clock back an hour.', .33),
    ('first', 'Pinky', 'We tried that at the first meeting.', .38),
    ('share', 'Brain', 'Share your screen.', .30),
    ('grey', 'Pinky', 'Both buttons are still grey.', .52),
    ('tomorrow', 'Brain', 'Put it on tomorrow’s calendar, then.', .33),
    ('today', 'Harry', 'For the outage that happened today?', .26),
    ('covered', 'Brain', 'So the next one’s covered.', .28),
    ('works', 'Pinky', 'What if the site works tomorrow?', .27),
    ('wont', 'Brain', 'It won’t. We’ll be doing maintenance.', .46),
    ('recurring', 'Harry', 'I’ll make that recurring.', .84),
]
