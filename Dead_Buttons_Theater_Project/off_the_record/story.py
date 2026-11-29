from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')
VOICES = {
    'Brain': 'en-US-JennyNeural', 'Pinky': 'en-US-GuyNeural',
    'Harry': 'en-GB-RyanNeural', 'Kumar': 'en-IN-PrabhatNeural',
}
REPLAY_KEYS = {'play_one':'go', 'play_two':'again', 'play_three':'double'}
# The replay lines use the actual audio and screen share from the previous episode.
BEATS = [
    ('refunded', 'Brain', 'The three extra payments were refunded. | Let’s write up what happened.', .27),
    ('cause', 'Harry', 'Recording is on. What should I put for the cause?', .27),
    ('four', 'Brain', 'Pinky clicked Pay Now four times.', .28),
    ('yesterday', 'Pinky', 'I did. Play the instructions from yesterday.', .31),
    ('play', 'Harry', 'All right. Here’s the recording.', .32),
    ('play_one', 'Brain', 'Click it.', .39),
    ('play_two', 'Brain', 'It didn’t take. Click again.', .40),
    ('play_three', 'Brain', 'Give it a double-click. A firm one.', .65),
    ('pause', 'Brain', 'Can you pause there?', .40),
    ('three', 'Kumar', 'Three instructions. Four clicks.', .32),
    ('write', 'Harry', 'I’ve put “Pinky followed instructions.”', .37),
    ('off', 'Brain', 'Let’s go off the record. Where’s Stop Recording?', .30),
    ('above', 'Pinky', 'Right above your tile.', .22),
    ('grey', 'Brain', 'It’s grey.', .40),
    ('host', 'Harry', 'I’m the host. I can stop it.', .33),
    ('please', 'Brain', 'Please do.', .38),
    ('stopped', 'Harry', 'Okay. Recording is off.', .56),
    ('admit', 'Brain', 'So, off the record, I did say double-click.', .35),
    ('first_two', 'Pinky', 'And the first two?', .27),
    ('every', 'Brain', 'Do we have to count every click?', .26),
    ('charged', 'Kumar', 'Only the ones that charged him.', .44),
    ('minutes', 'Harry', 'Should I put that in the minutes?', .32),
    ('thought', 'Brain', 'I thought you stopped recording.', .35),
    ('pen', 'Harry', 'I did. I still have a pen.', .89),
]
