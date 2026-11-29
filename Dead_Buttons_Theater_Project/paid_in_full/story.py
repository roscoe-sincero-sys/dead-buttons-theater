from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')

# The last field is a pause after the line, in seconds.
BEATS = [
    ('paid', 'Brain', 'I bought the renewal. I’ve got a receipt.', .35),
    ('expired', 'Pinky', 'The app still says expired.', .39),
    ('activate', 'Brain', 'Click Activate under the key field.', .66),
    ('grey', 'Pinky', 'I’m on the button. It’s grey. What’s the key?', .39),
    ('email', 'Kumar', 'The vendor emails the key to the billing contact.', .38),
    ('old', 'Harry', 'That’s the old finance inbox.', .41),
    ('switch', 'Brain', 'Change it to my address.', .40),
    ('verify', 'Pinky', 'Change Email is grey. It says verify the old address.', .40),
    ('click', 'Brain', 'You’re clicking the label. Click the address.', .66),
    ('archive', 'Pinky', 'I did. That mailbox closed last year.', .44),
    ('transfer', 'Kumar', 'The vendor has to change the contact.', .37),
    ('days', 'Brain', 'That’ll take days.', .42),
    ('status', 'Harry', 'What do I put in today’s status update?', .35),
    ('proof', 'Brain', 'The payment went through. We’ve got proof.', .36),
    ('app', 'Kumar', 'The app is still expired.', .34),
    ('record', 'Harry', 'Vendor payment successful.', .64),
    ('tag', 'Pinky', 'At least somebody’s Pay Now button works.', 1.12),
]
