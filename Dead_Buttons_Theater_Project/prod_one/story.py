from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')

# Bars split captions. The last value is a pause after the line.
BEATS = [
    ('ready', 'Brain', 'I’ve fixed Pay Now. Deploy it to prod one.', .35),
    ('which', 'Pinky', 'Which prod one? I see three that look like that.', .37),
    ('mine', 'Brain', 'The one I deployed to.', .33),
    ('grey', 'Pinky', 'Deploy is grey until I pick a server.', .39),
    ('name', 'Brain', 'Click the server name first, Pinky.', .57),
    ('ask', 'Pinky', 'That’s why I’m asking which one.', .39),
    ('spell', 'Kumar', 'First one ends in a digit. | Second ends in a lowercase L. | Third ends in a capital I.', .43),
    ('created', 'Harry', 'All three say created by Brain.', .41),
    ('public', 'Brain', 'Find the one that serves the public site.', .35),
    ('history', 'Kumar', 'The deployment history points to the one with the lowercase L.', .47),
    ('selected', 'Pinky', 'Selected. Deploy is blue.', .51),
    ('friendly', 'Brain', 'Wait. Give it a friendly name first.', .42),
    ('rename', 'Harry', 'I’ll call it Production One.', .61),
    ('duplicate', 'Pinky', 'There’s already a Production One.', .44),
    ('add', 'Brain', 'Then add a one at the end.', .58),
    ('tag', 'Pinky', 'A digit this time?', 1.08),
]
