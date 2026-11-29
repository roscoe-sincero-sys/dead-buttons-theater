from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')

# Bars split caption cues. The last field is the pause after the line.
BEATS = [
    ('stop', 'Brain', 'The payment page is still broken. Cancel the overdue notices.', .32),
    ('grey', 'Pinky', 'Cancel Run is grey.', .36),
    ('time', 'Brain', 'Click the one right by the run time.', .64),
    ('sent', 'Pinky', 'I am. See where it says Sent?', .43),
    ('job', 'Kumar', 'The job ran at two. | It checks which bills are unpaid.', .35),
    ('correction', 'Harry', 'I’ll send a correction. | Please disregard the previous reminder.', .36),
    ('official', 'Brain', 'Use the official template.', .44),
    ('added', 'Harry', 'It added a Pay Now button.', .34),
    ('remove', 'Brain', 'Take it out.', .62),
    ('locked', 'Pinky', 'Remove Footer is grey, too.', .35),
    ('template', 'Kumar', 'The template locks the footer.', .36),
    ('ignore', 'Brain', 'Fine. Write, please ignore the Pay Now button below.', .44),
    ('delivered', 'Harry', 'Okay. Sent.', .65),
    ('tomorrow', 'Kumar', 'The original reminder runs again tomorrow.', .39),
    ('schedule', 'Brain', 'Schedule the correction for one minute after it.', .43),
    ('slots', 'Harry', 'Two o’clock, pay now. | Two oh one, please disregard.', .56),
    ('pause', 'Pinky', 'We could just pause the reminders.', .42),
    ('tag', 'Brain', 'And waste the correction?', 1.08),
]
