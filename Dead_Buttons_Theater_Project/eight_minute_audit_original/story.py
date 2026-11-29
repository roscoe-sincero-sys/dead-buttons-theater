from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')

# A bar marks a fresh caption. The fourth field is the pause after the line.
BEATS = [
    ('audit', 'Brain', 'From 2:26 to 2:34, every login passed. | That’s a clean audit.', .34),
    ('locked', 'Pinky', 'I was locked out that whole time.', .30),
    ('code', 'Brain', 'Did you wait for the code?', .27),
    ('waiting', 'Pinky', 'Eight minutes. I’m still waiting.', .48),
    ('include', 'Brain', 'I wrote this report. Click Include Failed Attempts.', .59),
    ('grey', 'Pinky', 'It’s greyed out.', .38),
    ('middle', 'Brain', 'Click in the middle this time.', .68),
    ('still', 'Pinky', 'It’s grey in the middle, too.', .52),
    ('filter', 'Kumar', 'This report only lists completed sign-ins.', .34),
    ('mine', 'Pinky', 'So where does mine go?', .31),
    ('none', 'Kumar', 'The code never arrived. | Your sign-in never made it onto the report.', .40),
    ('findings', 'Harry', 'What should I put under findings?', .31),
    ('clean', 'Brain', 'No failures observed.', .46),
    ('here', 'Pinky', 'I’m right here.', .49),
    ('observer', 'Brain', 'Fine. Add Pinky as an observer.', .44),
    ('observe', 'Harry', 'What did he observe?', .64),
    ('boxes', 'Pinky', 'Six empty boxes. | For eight minutes.', 1.06),
]
