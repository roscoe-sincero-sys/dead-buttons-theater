from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')
VOICES = {
    'Brain': 'en-US-JennyNeural', 'Pinky': 'en-US-GuyNeural',
    'Harry': 'en-GB-RyanNeural', 'Kumar': 'en-IN-PrabhatNeural',
}
# A bar marks a caption break. The last item leaves time for a click or a reaction.
BEATS = [
    ('fixed', 'Brain', 'I fixed Pay Now. Pinky, try it from the customer account.', .31),
    ('test', 'Pinky', 'One test invoice. One dollar. The button’s blue.', .29),
    ('go', 'Brain', 'Click it.', .45),
    ('processing', 'Pinky', 'It says payment is processing.', .53),
    ('wait', 'Kumar', 'Let it finish.', .53),
    ('again', 'Brain', 'It didn’t take. Click again.', .55),
    ('twice', 'Pinky', 'That’s twice.', .52),
    ('double', 'Brain', 'Give it a double-click. A firm one.', .69),
    ('instructions', 'Harry', 'Is that one instruction or two clicks?', .45),
    ('receipts', 'Pinky', 'One receipt. | Two. | Three. | Four.', .83),
    ('same', 'Kumar', 'Four payments. Same one-dollar invoice.', .33),
    ('why', 'Brain', 'Why did you pay four times?', .40),
    ('rewind', 'Pinky', 'Would you like me to replay the meeting?', .92),
    ('refund', 'Brain', 'Just refund the extra three.', .35),
    ('grey', 'Pinky', 'Refund is grey. That feels familiar.', .43),
    ('owner', 'Kumar', 'Only the account owner can issue a refund. | That’s you, Brain.', .43),
    ('try', 'Brain', 'Fine. I clicked it. It’s processing.', .48),
    ('move', 'Pinky', 'Now take your hand off the mouse.', .50),
    ('fingers', 'Brain', 'It’s still processing.', .63),
    ('hands', 'Pinky', 'Both hands where I can see them.', .72),
    ('notes', 'Harry', 'I’ll put that in the runbook.', .82),
]
