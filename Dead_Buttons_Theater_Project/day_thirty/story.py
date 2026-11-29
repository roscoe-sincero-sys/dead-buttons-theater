from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')

# Bars split captions. The last field is a pause after the line.
BEATS = [
    ('tracker', 'Brain', 'I installed the license tracker thirty days ago. | No more missed renewals.', .35),
    ('alerts', 'Pinky', 'Open Alerts is grey.', .39),
    ('under', 'Brain', 'Click Alerts under the calendar.', .66),
    ('expired', 'Pinky', 'I am. It says trial expired.', .41),
    ('trial', 'Kumar', 'The license tracker was on a trial?', .35),
    ('thirty', 'Brain', 'Thirty days.', .44),
    ('listed', 'Harry', 'I entered the tracker as one of the apps to watch.', .38),
    ('where', 'Brain', 'Then where’s the reminder?', .37),
    ('tomorrow', 'Pinky', 'Day thirty-one.', .44),
    ('stopped', 'Kumar', 'The tracker stopped on day thirty.', .39),
    ('move', 'Brain', 'Move the reminder back a day.', .66),
    ('edit', 'Pinky', 'Edit Reminder is grey, too.', .41),
    ('yesterday', 'Brain', 'What if it were still yesterday?', .41),
    ('still', 'Kumar', 'The reminder would still be on day thirty-one.', .39),
    ('paper', 'Harry', 'I’ll write the renewal on my calendar.', .71),
    ('howlong', 'Brain', 'How long is the trial on that?', .47),
    ('tag', 'Harry', 'It’s paper.', 1.15),
]
