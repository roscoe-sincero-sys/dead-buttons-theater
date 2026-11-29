from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')

# Bars split caption cues. The final field is a pause in seconds.
BEATS = [
    ('start', 'Brain', 'Pay Now works for staff. | Give the customer a staff account.', .32),
    ('open', 'Pinky', 'I’m on New Staff Account.', .31),
    ('grey', 'Pinky', 'Create Account is grey, too.', .40),
    ('field', 'Brain', 'You’re clicking the label, Pinky. Click the button.', .66),
    ('employee', 'Pinky', 'I’m on the button. It wants an employee number.', .37),
    ('directory', 'Kumar', 'Staff accounts come from the employee directory.', .35),
    ('hire', 'Brain', 'Fine. Hire the customer until the payment clears.', .44),
    ('department', 'Harry', 'Which department?', .34),
    ('pay', 'Brain', 'Payments.', .47),
    ('first', 'Harry', 'First assignment?', .31),
    ('bill', 'Brain', 'Pay their own bill.', .43),
    ('rate', 'Pinky', 'Now it wants an hourly rate.', .30),
    ('minute', 'Brain', 'Put fifteen. They’ll be here a minute.', .52),
    ('orientation', 'Kumar', 'New hire orientation takes an hour.', .52),
    ('math', 'Harry', 'One dollar in. | Fifteen dollars out.', .56),
    ('total', 'Brain', 'What’s the bottom line?', .45),
    ('tag', 'Pinky', 'We owe the customer fourteen dollars.', 1.1),
]
