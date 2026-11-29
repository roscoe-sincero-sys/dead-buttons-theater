from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')
VOICES = {
    'Brain': 'en-US-JennyNeural', 'Pinky': 'en-US-GuyNeural',
    'Harry': 'en-GB-RyanNeural', 'Kumar': 'en-IN-PrabhatNeural',
}
# The bar separates caption cues. The final field is a pause in seconds.
BEATS = [
    ('pass', 'Brain', 'I fixed the duplicate payments. All tests passed.', .30),
    ('customer', 'Pinky', 'I’ll try one payment with the customer account.', .28),
    ('already', 'Brain', 'We tested that already.', .26),
    ('when', 'Kumar', 'Before or after the last change?', .32),
    ('before', 'Brain', 'Right before. The last change was just the button.', .39),
    ('grey', 'Pinky', 'The button’s grey, and I haven’t clicked it.', .42),
    ('method', 'Harry', 'Let me read the test. Click Pay Now twice. | Expect fewer than two payments.', .31),
    ('zero', 'Brain', 'It passed. We got zero.', .33),
    ('less', 'Kumar', 'Zero is fewer than two.', .24),
    ('exactly', 'Brain', 'Exactly.', .36),
    ('one', 'Pinky', 'It’s also fewer than one.', .48),
    ('test_one', 'Harry', 'Was there a test for one successful payment?', .30),
    ('ticket', 'Brain', 'There wasn’t a ticket for that.', .35),
    ('run', 'Kumar', 'I’ve added the test. Let’s run it.', .66),
    ('still_grey', 'Pinky', 'Still grey.', .45),
    ('failed', 'Kumar', 'Expected one. Got zero.', .39),
    ('known', 'Brain', 'We’ll make that a known issue. | The duplicate payment fix can ship.', .36),
    ('notes', 'Harry', 'Should I put “cannot make a payment” in the release notes?', .34),
    ('limitations', 'Brain', 'Put it under Limitations.', .31),
    ('plural', 'Pinky', 'Plural?', .57),
    ('payments', 'Harry', 'Just one. | Payments.', .85),
]
