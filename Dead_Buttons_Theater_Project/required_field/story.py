from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')
VOICES = {
    'Brain': 'en-US-JennyNeural', 'Pinky': 'en-US-GuyNeural',
    'Harry': 'en-GB-RyanNeural', 'Kumar': 'en-IN-PrabhatNeural',
}
# The final field leaves room for the other character's reaction or an on-screen action.
BEATS = [
    ('portal', 'Brain', 'If customers still can’t pay, file a bug through the portal.', .29),
    ('screenshot', 'Pinky', 'I uploaded a screenshot. Submit is grey.', .28),
    ('required', 'Brain', 'You missed a required field.', .25),
    ('receipt', 'Pinky', 'Just one. Receipt number.', .28),
    ('email', 'Brain', 'It’s in the payment confirmation email.', .23),
    ('no_email', 'Pinky', 'There is no email. I couldn’t pay.', .37),
    ('paradox', 'Kumar', 'So you have to pay to report that you can’t pay.', .37),
    ('ridiculous', 'Brain', 'You’re making it sound ridiculous.', .31),
    ('slower', 'Harry', 'I can read it slower.', .48),
    ('staff', 'Brain', 'Use my receipt. The one from my staff test.', .25),
    ('blue', 'Pinky', 'That did it. Submit is blue.', .74),
    ('no_ticket', 'Pinky', 'Oh. | Payment successful. No ticket created.', .57),
    ('works', 'Brain', 'Good. The form works.', .30),
    ('form', 'Kumar', 'Can you report a problem with the form?', .24),
    ('link', 'Pinky', 'There’s a link for that.', .53),
    ('ticket', 'Pinky', 'It wants a ticket number.', .39),
    ('original', 'Brain', 'Use the number from the original report.', .23),
    ('wont', 'Pinky', 'The one it wouldn’t let me submit?', .42),
    ('share', 'Brain', 'Share your screen.', .35),
    ('whole', 'Pinky', 'I have been the whole time.', .48),
    ('minutes', 'Harry', 'Do the meeting minutes need a receipt?', .36),
    ('unable', 'Brain', 'Just put down “unable to reproduce.”', .47),
    ('which', 'Harry', 'The bug or the report?', .81),
]
