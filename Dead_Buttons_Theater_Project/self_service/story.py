from pathlib import Path

ROOT = Path(__file__).resolve().parent
CAST = ('Brain', 'Pinky', 'Harry', 'Kumar')
VOICES = {
    'Brain': 'en-US-JennyNeural', 'Pinky': 'en-US-GuyNeural',
    'Harry': 'en-GB-RyanNeural', 'Kumar': 'en-IN-PrabhatNeural',
}
# The bar splits captions. The final value leaves room for a reaction or a screen event.
BEATS = [
    ('option', 'Brain', 'Pay Now is still down. I’ve added a self-service option.', .29),
    ('see', 'Pinky', 'I see it. Request a payment.', .27),
    ('click', 'Brain', 'Go ahead. This one works.', .70),
    ('submitted', 'Pinky', 'It says request submitted.', .39),
    ('mail', 'Pinky', 'Why did I just get an email?', .29),
    ('assigned', 'Kumar', 'Who’s the request assigned to?', .30),
    ('me', 'Pinky', 'Me.', .65),
    ('know', 'Brain', 'You know how to take a payment.', .30),
    ('customer', 'Harry', 'What does the customer do?', .31),
    ('wait', 'Brain', 'They wait for Pinky to call them.', .27),
    ('button', 'Pinky', 'So I’m the Pay Now button.', .40),
    ('easy', 'Brain', 'See? It’s easy.', .34),
    ('lunch', 'Pinky', 'I take lunch at noon.', .30),
    ('portal', 'Brain', 'The portal’s available twenty-four hours a day.', .32),
    ('write', 'Harry', 'Portal open twenty-four hours. | Pinky takes lunch at noon.', .42),
    ('complete', 'Kumar', 'Here’s the request. It’s marked complete.', .35),
    ('nobody', 'Pinky', 'I haven’t called anyone yet.', .32),
    ('through', 'Brain', 'The request went through. That’s what’s complete.', .31),
    ('question', 'Pinky', 'Would it say complete if I went to lunch?', .34),
    ('of_course', 'Brain', 'Of course. It’s self-service.', .48),
    ('tag', 'Harry', 'I’ll leave that out of the brochure.', .81),
]
