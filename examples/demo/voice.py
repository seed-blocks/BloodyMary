"""Performance script for A Little More. Times are 30 fps picture frames."""

VOICE = dict(provider='vois', voice='narrators_ai_voices/morgan_vale', engine='omni', language='English',
             direction='An intimate cinematic English storyteller. Warm, low, clear female voice. Give each image room to appear. Playful precision, a hint of wonder. Never an ad read.')
CRITIC = dict(voice='expressive_specialty_ai_voices/victor_noir',
              direction='Low male voice, cultivated British accent, bone dry, world weary. Precise unhurried diction. Pause on the full stop, sound only faintly impressed.')
LINES = [
    dict(id='stop', start=49, text='Stop.', **CRITIC),
    dict(id='agent', start=100, text='An AI agent was asked to make a film.'),
    dict(id='line', start=217, text='It started with a line.'),
    dict(id='mary', start=278, text='Along came Mary.'),
    dict(id='town', start=342, text='A town, folded out of paper.'),
    dict(id='drop', start=466, text='And from a single drop of ink…'),
    dict(id='review', start=661, text='The horse was good.', **CRITIC),
    dict(id='ask', start=743, text='Could we have a little more?', **CRITIC),
    dict(id='one', start=805, text='One number.'),
    dict(id='json', start=844, text='In one JSON file.'),
    dict(id='less', start=1235, text='A little.', **CRITIC),
    dict(id='brand', start=1306, text='Bloody Mary.'),
    dict(id='job', start=1358, text='Animation for AI agents.'),
]
DURATION = 1500
