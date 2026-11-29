from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')

# Bars split captions. The final value is the pause after the line.
BEATS = [
    ('restore', 'Brain', 'Pay Now worked on Monday. Restore Monday.', .34),
    ('grey', 'Pinky', 'I’ve selected Monday. Restore is grey.', .39),
    ('calendar', 'Brain', 'Click the button under the calendar.', .65),
    ('approval', 'Pinky', 'I am. It wants an approval.', .40),
    ('full', 'Kumar', 'This backup covers the app and the database.', .34),
    ('tuesday', 'Harry', 'What happens to Tuesday’s payments?', .31),
    ('ledger', 'Kumar', 'They’d disappear from our ledger. | The charges would stay on their cards.', .40),
    ('money', 'Brain', 'So the money would still be there.', .33),
    ('proof', 'Pinky', 'And the customers would have to prove they paid.', .41),
    ('button', 'Brain', 'Can we restore just the button?', .36),
    ('server', 'Kumar', 'That restore button brings back the whole server.', .38),
    ('picture', 'Harry', 'I have a screenshot of Monday’s button.', .37),
    ('blue', 'Brain', 'Is it blue?', .44),
    ('very', 'Harry', 'Very blue.', .45),
    ('take', 'Brain', 'Take a screenshot for today’s report.', .69),
    ('again', 'Pinky', 'A screenshot of the screenshot?', .55),
    ('today', 'Brain', 'This one’s from today.', 1.09),
]
