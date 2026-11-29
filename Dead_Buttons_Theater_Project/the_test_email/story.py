from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')

# Bars split captions. The final field is a pause after each line.
BEATS = [
    ('fixed', 'Brain', 'I fixed the missing sign-in emails. The test came through.', .34),
    ('inbox', 'Pinky', 'To which inbox?', .34),
    ('mine', 'Brain', 'Mine.', .43),
    ('inside', 'Kumar', 'That test stayed inside the office.', .36),
    ('customer', 'Harry', 'Try the customer test address.', .37),
    ('grey', 'Pinky', 'Send Test is grey.', .40),
    ('click', 'Brain', 'You’re on the address field. Click Send Test.', .67),
    ('staff', 'Pinky', 'I am. It says staff addresses only.', .41),
    ('forward', 'Brain', 'Send it to me. I’ll forward it.', .61),
    ('tests', 'Kumar', 'Then the test tells us whether you can forward an email.', .40),
    ('outside', 'Brain', 'Will it get outside?', .60),
    ('arrived', 'Harry', 'It’s in the customer test inbox. | Forwarded by Brain.', .43),
    ('mark', 'Brain', 'Good. Mark external delivery working.', .39),
    ('vacation', 'Pinky', 'Who forwards them when you’re on vacation?', .44),
    ('tag', 'Harry', 'I’ll add your vacation days to the uptime report.', 1.13),
]
