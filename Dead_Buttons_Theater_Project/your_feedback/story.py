from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')
VOICES = {
    'Brain': 'en-US-JennyNeural', 'Pinky': 'en-US-GuyNeural',
    'Harry': 'en-GB-RyanNeural', 'Kumar': 'en-IN-PrabhatNeural',
    'Menu': 'en-US-AriaNeural',
}
# The phone voice belongs to the system. There are four people in the meeting.
BEATS = [
    ('added', 'Brain', 'I added a survey to the payments line. | Now we’ll know how callers feel.', .28),
    ('waiting', 'Kumar', 'I’m still waiting for someone to take my payment.', .27),
    ('while', 'Brain', 'You can do the survey while you wait.', .33),
    ('menu', 'Menu', 'Did we solve your problem? | Press one for yes, or two for no.', .30),
    ('no', 'Kumar', 'Two.', .52),
    ('line', 'Menu', 'Please stay on the line.', .74),
    ('saved', 'Pinky', 'Did that save his answer?', .29),
    ('queue', 'Brain', 'No. It put him back in the support queue.', .30),
    ('what', 'Harry', 'What happens if he says yes?', .30),
    ('dial', 'Kumar', 'I’ll hang up and call back.', .55),
    ('yes', 'Kumar', 'Back at the survey. Pressing one.', .62),
    ('thanks', 'Menu', 'Thank you. Your response has been recorded.', .61),
    ('hung', 'Kumar', 'And it hung up.', .36),
    ('completed', 'Brain', 'See? That’s a completed call.', .31),
    ('just', 'Pinky', 'He said yes just to get off hold.', .30),
    ('field', 'Brain', 'There’s no field for that.', .38),
    ('report', 'Harry', 'The report says one hundred percent said yes.', .30),
    ('twice', 'Pinky', 'I heard him answer twice.', .29),
    ('counts', 'Brain', 'Yes. One of those counts.', .47),
    ('change', 'Kumar', 'Can I change my answer?', .32),
    ('callback', 'Brain', 'You’ll have to call back.', .48),
    ('tag', 'Menu', 'Your feedback matters. | Please stay on the line.', .90),
]
