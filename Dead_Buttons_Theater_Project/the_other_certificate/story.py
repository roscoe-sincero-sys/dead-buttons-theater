from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')

# Bars split captions. The last field is a pause after the line.
BEATS = [
    ('installed', 'Brain', 'I installed the new certificate on the web server. Refresh.', .35),
    ('warning', 'Pinky', 'Same privacy warning.', .37),
    ('refresh', 'Brain', 'Click the round arrow at the top.', .66),
    ('did', 'Pinky', 'Same warning. New timestamp.', .41),
    ('proxy', 'Kumar', 'The browser gets its certificate from the proxy.', .36),
    ('which', 'Harry', 'Which one did we renew?', .37),
    ('wrong', 'Kumar', 'The web server has the new one. | The proxy is still serving the expired one.', .43),
    ('replace', 'Brain', 'Then replace the one on the proxy.', .37),
    ('grey', 'Pinky', 'Replace is grey. It says request access.', .40),
    ('request', 'Brain', 'Fine. Click Request Access.', .69),
    ('site', 'Pinky', 'That opens the public site.', .36),
    ('same', 'Harry', 'The one with the expired certificate?', .39),
    ('yes', 'Pinky', 'Same warning. Again.', .46),
    ('call', 'Brain', 'Can we call the proxy team?', .42),
    ('number', 'Harry', 'Their number is on the access page.', 1.17),
]
