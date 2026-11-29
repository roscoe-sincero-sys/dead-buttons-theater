from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')

# A bar splits captions. The last field is the pause after each line.
BEATS = [
    ('total', 'Brain', 'We need one number. How much did we collect on Tuesday?', .35),
    ('open', 'Pinky', 'I opened the payments export. It’s eight hundred columns.', .36),
    ('hide', 'Brain', 'Hide the columns you don’t need.', .37),
    ('grey', 'Pinky', 'Hide Columns is grey.', .35),
    ('select', 'Brain', 'Select the column first. Then click Hide.', .68),
    ('locked', 'Pinky', 'Still grey. The report is read-only.', .42),
    ('first', 'Harry', 'What are the first few columns?', .33),
    ('headers', 'Pinky', 'Exported By. Exported At. | Time Zone of Exported At.', .44),
    ('search', 'Kumar', 'Search for Amount.', .68),
    ('result', 'Pinky', 'One result. Column eight hundred.', .42),
    ('amount', 'Brain', 'Great. What’s the amount?', .35),
    ('notes', 'Pinky', 'The column is Notes. It says, amount not included.', .44),
    ('ask', 'Brain', 'Does anyone have the total?', .33),
    ('totals', 'Harry', 'I found Payment Totals. It’s one column.', .36),
    ('small', 'Pinky', 'And it has the number.', .43),
    ('send', 'Brain', 'Send the wide one. | They need to see how much work went into this.', 1.03),
]
