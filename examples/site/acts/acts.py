"""The acts in their order. Each makes, for one shape, its stage and perhaps a second one that lives while nobody scrolls."""

import functools

import agents
import audition
import blood
import critic
import film
import first
import look
import origin
import thanks
import xray


@functools.cache
def _silhouette(tall):
    return first.drafts(tall)


ACTS = {
    "first": lambda tall: (first.build(tall, _silhouette(tall)), first.build(tall, _silhouette(tall), idle=True)),
    **{m.__name__: lambda tall, m=m: (m.build(tall), None) for m in (film, blood, origin, xray, audition, look, critic, agents, thanks)},
}
