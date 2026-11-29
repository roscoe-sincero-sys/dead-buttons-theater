from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')
VOICES = {
    'Brain': 'en-US-JennyNeural', 'Pinky': 'en-US-GuyNeural',
    'Harry': 'en-GB-RyanNeural', 'Kumar': 'en-IN-PrabhatNeural',
}
# The vertical bar splits caption cues. The final value is a pause after the line.
BEATS = [
    ('friday', 'Brain', 'I’ll be out Friday. | I wrote a handoff for the maintenance window.', .28),
    ('access', 'Pinky', 'The document wants me to request access.', .27),
    ('blue', 'Brain', 'Click the blue button.', .55),
    ('done', 'Pinky', 'Done. That button works.', .39),
    ('approved', 'Brain', 'I got it. Approved.', .43),
    ('step_one', 'Pinky', 'Step one. Open the admin console.', .34),
    ('console', 'Pinky', 'The button’s grey. It says only the owner can open it.', .38),
    ('backup', 'Kumar', 'Can you make Pinky the backup before Friday?', .28),
    ('add', 'Brain', 'Open the access panel. Click Add Backup.', .66),
    ('also', 'Pinky', 'Also grey.', .37),
    ('owner', 'Brain', 'Right. Only the owner can add a backup.', .30),
    ('you', 'Harry', 'That’s you.', .39),
    ('leave', 'Brain', 'Let’s leave it with me. In case something goes wrong.', .32),
    ('wrong', 'Kumar', 'What if something goes wrong on Friday?', .27),
    ('in_handoff', 'Brain', 'That’s in the handoff.', .35),
    ('step_two', 'Pinky', 'Step two. Contact the owner.', .49),
    ('email', 'Brain', 'I won’t be checking email.', .41),
    ('cancel', 'Harry', 'I can cancel Friday’s maintenance.', .50),
    ('cant_cancel', 'Pinky', 'Only the owner can cancel it.', .36),
    ('monday', 'Harry', 'I’ll cancel Friday on Monday.', .87),
]
