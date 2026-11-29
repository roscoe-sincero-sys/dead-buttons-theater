from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')

# Bars split captions. The last field is a pause after the line.
BEATS = [
    ('active', 'Brain', 'The new license is active. Pinky, try a customer payment.', .34),
    ('zero', 'Pinky', 'Sign In is grey. It says zero seats available.', .40),
    ('click', 'Brain', 'Click the button under the notice.', .68),
    ('same', 'Pinky', 'I’m on it. Zero seats.', .42),
    ('using', 'Kumar', 'The license lets one person in at a time. | Brain’s using the seat.', .42),
    ('out', 'Harry', 'Can you sign out for a minute?', .36),
    ('watch', 'Brain', 'I need to watch the test.', .36),
    ('sharing', 'Pinky', 'You can watch it here. I’m sharing my screen.', .39),
    ('inside', 'Brain', 'I need to see it from inside the app.', .35),
    ('needs', 'Kumar', 'Pinky needs the seat to get inside the app.', .40),
    ('when', 'Harry', 'When should I mark the seat available?', .37),
    ('condition', 'Brain', 'I’ll sign out as soon as I see him sign in.', .51),
    ('verify', 'Harry', 'So the seat’s available after verification.', .62),
    ('what', 'Pinky', 'Verification of what?', .47),
    ('tag', 'Harry', 'Availability.', 1.12),
]
