"""A Little More: the studio cut. Dialogue cues are frames at 30 fps."""
from voice import VOICE, CRITIC, LINES as ORIGINAL

DURATION = 2844
OFFSET = DURATION - 1500
TOMATO = dict(**CRITIC, actor='critic')
CALL = dict(TOMATO, direction='Dry British male casting director, brisk and precise. A single short sharp cue for an actor. No flourish. No breath.')
MARY = dict(voice='expressive_specialty_ai_voices/kira_spark', actor='speaker',
            direction='A bright young woman, close mic, a little out of breath after a performance. Ask the director with a mischievous smile, not a complaint.')
NARRATOR = dict(direction='A warm, intimate female storyteller. Quick conversational English, crisp and playful, no pauses between words. No commercial voice.')


def say(id, start, text, who=NARRATOR):
    return dict(id=id, start=start, text=text, **who)


def reprise(id, shift=0):
    take = next(t for t in ORIGINAL if t['id'] == id)
    return dict(take, start=take['start']+shift, **(dict(actor='critic') if 'voice' in take else {}))


LINES = [reprise(key) for key in ('stop', 'agent', 'line', 'mary', 'town')] + [
    say('blood', 460, 'And from a single drop of Blood…', {}),
    say('drama', 558, 'Dramatic.', TOMATO),
    say('language', 594, 'It’s a programming language.'),
    say('ofcourse', 646, 'Of course it is.', TOMATO),
    say('origin', 697, 'Somebody wanted to try it.'),
    say('todo', 749, 'Most people write a to-do list.'),
    say('studio', 820, 'This one got out of hand.'),
    say('joints', 887, 'One picture. Mark the joints.'),
    say('spring', 959, 'Pin the feet. A spring in her step.'),
    say('hair', 1036, 'That’s her hair.', TOMATO),
    say('skeleton', 1105, 'She has a skeleton.'),
    say('none', 1160, 'I don’t.', TOMATO),
    say('punch', 1200, 'Punch.', CALL),
    say('hero', 1231, 'Hero.', CALL),
    say('sneak', 1262, 'Sneak.', dict(TOMATO, direction='A precise, dry English male voice giving an actor a short, clear instruction. Say it firmly at a normal volume.', volume=1.25)),
    say('cry', 1526, 'Cry.', CALL),
    say('sadder', 1557, 'Sadder.', CALL),
    say('enough', 1591, 'Too sad.', TOMATO),
    say('speak', 1640, 'Do I get a line?', MARY),
    say('here', 1680, 'Here.', TOMATO),
    say('word', 1722, 'Change one word.'),
    say('light', 1777, 'Same scene. Different light.'),
    say('wrong', 1852, 'It tells the agent what’s wrong before you do.'),
    say('hurt', 1942, 'That’s my job.', dict(TOMATO, direction='A dry English male theatre critic suddenly wounded. Quiet disbelief. Stress MY.')),
    say('soundtrack', 1993, 'One program, voice and sound included.'),
] + [reprise(key, OFFSET) for key in ('ask', 'one', 'json', 'less', 'brand', 'job')] + [
    say('built', 2800, 'Written in Blood.'),
]

if __name__ == '__main__':
    import json
    from pathlib import Path
    # Give the actors room to audition before fitting the dialogue to picture.
    source = dict(bm=1, canvas=dict(width=1920, height=1080, fps=30), duration=6000, voice=VOICE,
                  lines=[{**{k:v for k,v in line.items() if k != 'actor'}, 'start':i*135}
                         for i,line in enumerate(LINES)])
    Path(__file__).with_name('record.json').write_text(json.dumps(source, ensure_ascii=False))
