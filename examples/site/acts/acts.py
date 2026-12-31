"""The acts in their order. Each makes, for one shape, its stage and perhaps a second one that lives while nobody scrolls."""

import functools

import first


@functools.cache
def _silhouette(tall):
    return first.drafts(tall)


ACTS = {
    "first": lambda tall: (first.build(tall, _silhouette(tall)), first.build(tall, _silhouette(tall), idle=True)),
}
