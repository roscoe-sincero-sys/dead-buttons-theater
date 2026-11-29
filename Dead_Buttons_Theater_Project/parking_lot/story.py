from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')
VOICES = {
    'Brain': 'en-US-JennyNeural', 'Pinky': 'en-US-GuyNeural',
    'Harry': 'en-GB-RyanNeural', 'Kumar': 'en-IN-PrabhatNeural',
}
# The vertical bar splits caption cues. The final value is a pause after the line.
BEATS = [
    ('privacy', 'Brain', 'The payments site is down with privacy.', .31),
    ('phone', 'Pinky', 'I’ve got it open on my phone.', .25),
    ('address', 'Brain', 'Same address?', .27),
    ('mobile', 'Pinky', 'Same address. I’m on mobile data.', .28),
    ('office', 'Kumar', 'Try it on the office Wi-Fi.', .63),
    ('warning', 'Pinky', 'Now it says your connection is not private.', .34),
    ('refresh', 'Brain', 'Refresh it.', .56),
    ('refreshed', 'Pinky', 'I did. It refreshed the warning.', .40),
    ('issuer', 'Kumar', 'The office network shows a different certificate. | Pinky’s phone doesn’t trust it.', .33),
    ('tell', 'Harry', 'Should I tell customers?', .29),
    ('customers', 'Kumar', 'Customers can get in. We reproduced the warning on the office network.', .32),
    ('switch', 'Brain', 'Then switch off Wi-Fi.', .61),
    ('back', 'Pinky', 'Right. Same phone. The payments page is back.', .33),
    ('workaround', 'Brain', 'So we have a workaround.', .27),
    ('desks', 'Harry', 'For the phones. What do I tell people at their desks?', .33),
    ('lot', 'Brain', 'Test it from the parking lot.', .36),
    ('still', 'Pinky', 'I’m still at my desk. It worked as soon as I switched networks.', .33),
    ('remember', 'Brain', 'Can we make the workaround easier to remember?', .30),
    ('list', 'Harry', 'I’ll add parking lot to the list of supported environments.', .48),
    ('tag', 'Kumar', 'Production. Staging. | Parking lot.', .85),
]
