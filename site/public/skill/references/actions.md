# Actions: moving, jumping, fighting

Read this when a character walks, runs, jumps, climbs, picks something up or fights, or when something else has to happen at the moment of a step or a blow.

Contents: [Where to start](#where-to-start) · [Actions](#actions)

## Where to start

- **Going somewhere:** `move`. Leave out `duration`: the natural pace is for a walk about 0.64 of the figure's height a second, so someone of 500 px needs 3 s for 1000 px. Too far for the time? Start with `ahead` or nearer, or take `run`; a long `duration` makes slow motion, a short one skating legs.
- **Never the clips `walk` and `run` on an actor that also moves by keys:** the feet slide unless both speeds agree. `foot_slide` tells.
- **A fight:** `fight` with a list of blows first. It places the two, times the answers, stops them and frames it. Write actions by hand only for what it cannot do.
- **Between a wait and a blow:** wait 1 to 2 s, two quick blows, wait, the last one. Even trading looks like a dance (*our preference*). At least one `dodge` or `block`; one `down`, at the end, `strength` 1.5.
- **Hit-stop:** `stop` 2 to 3 for a jab, 5 to 6 for the last blow, with `stops` naming the other one.
- **After the last blow** hold for 1.5 to 2 s.

### Choreograph a blow by hand

1. **Distance.** At the height that `cast` gives, from the hips a fist reaches about 0.43 and a foot 0.46 of the figure's `size`; a sword adds its own length. Closer than a third of the `size` the bodies run into each other. Measure: `python3 scripts/moment.py scene.json jab.contact ash/hand_l bo/chest` prints the tick and the gap. Then look at a still of that tick: a gap shows most in the frozen frame.
2. **One clock.** Give the blow an `id`. The other one reacts at its contact: `{"type": "hit", "start": "jab.contact"}`; a `block` starts 6 ticks before it.
3. **Where a blade is at the contact:** `across` and `thrust` have it in the chest; `down` has already passed to the hip; `up` stands over the head. `across` with `heavy` is the one to finish with.
4. **Weight.** The shot `impact` on whoever is hit, or `camera.motion` `impact` and one effect of `size` 0.4 to 0.7 at the point of contact. A burst over both figures hides the very blow it should sell.
5. **Shots.** Eyes or blade before the exchange and before the finish. Purely from the side "like a platform game" cost five votes.
6. A `jump` with `flip` needs clear air: go over the other one with `height`, never through.

### Limits of actions

- **`push`, `pull` and `carry` move only the figure's body.** Move the thing by keys of its own over the same ticks, and hold the hands to it by `contacts` with a `target` on it, 0.3 of the figure's `size` above the ground or higher.
- **`hang` and `climb` are for an edge that stands still.** Nothing swings on a rope by itself: pin the hand by `contacts` to the rope's bone, key the actor's `x`, `y` and `rotation` as a pendulum, and leave the legs to a pose such as `@fall`.
- **From walking by actions to flying by keys: take two actors.** Later `x` and `y` keys also bend the way before them, back to the key before, and the feet stay planted below. Give a second actor the same `cast` with the same `seed`, let it wait at the take-off with `"visible": false`, and at that tick switch the `visible` of both. Hung-on things do not vanish with their actor: switch theirs too.
  With one actor it goes nearly as well when the walk is short: `x` keys with `"ease": "inout"` at the first tick and at the **last tick of the `move`**, a `y` key with `hold` at the first, and `ik` of both feet with `mix` 1 there and 0 four ticks later. The feet then miss by a few pixels.
- **A key for an arm holds through one action.** The next action takes the arm back: write the key again at its first tick.
- **`jump`:** `height` is how far the hips rise above where they were. To land on something, `to_y` is its top, and `height` at least its height plus a third of the figure's `size`.
- **The clock:** after a `freeze`, `contacts`, keys and actions of that actor come later by its length; so do `ahead` ticks earlier. Names (`grab.contact`) count both, numbers do not. `slow` stretches only the action that it names, not the others in the picture.
- **Single steps have no names.** To let something happen when a foot lands, take the `step` lines of `bm render scene.json -o mix.wav`, or `bm pose --frames A:B --actor ID` and look where the foot's tip stops.
- An animal's `pounce` has only `start` and `end`, and `end` is when it stands again: the paws come down after about two thirds of it (tick 36 of 53 for a dog over 600 px). Look at that tick in a strip before you set the victim's fall on it.

## Actions

An action asks for acting in one line, and the engine writes the keys.

<!-- try {"canvas":{"width":1920,"height":1080},"duration":260,"use":["lib:humanoid"],"layers":[{"id":"main"}],"actors":[{"id":"hero","rig":"humanoid","layer":"main","keys":[{"t":0,"x":300,"y":600}]},{"id":"foe","rig":"humanoid","layer":"main","keys":[{"t":0,"x":1760,"y":600,"flip_x":true}]},{"id":"a","rig":"humanoid","layer":"main","keys":[{"t":0,"x":300,"y":600}],@}]} -->
<!-- clip: A figure walks, runs and strikes; the other one stands in its way. -->
```json
{
  "actions": [
    {"type": "move", "start": 0, "to": 900},
    {"type": "move", "to": 1600, "style": "run"},
    {"type": "slash", "id": "cut", "stop": 4, "stops": ["foe"]}
  ]
}
```

The rig needs `roles`. `bm new humanoid` has them; any other rig gets them like this:

<!-- try {"canvas":{"width":1920,"height":1080},"duration":400,"use":["lib:humanoid"],"layers":[{"id":"main"}],"rigs":[{"id":"v","extends":"humanoid",@}],"actors":[{"id":"a","rig":"v","layer":"main","keys":[{"t":0}],"actions":[{"type":"wave"}]}]} -->
```json
{
  "roles": {"hip": "hip", "spine": "spine", "chest": "chest", "neck": "neck", "head": "head",
            "hand_f": "hand_l", "hand_b": "hand_r", "foot_f": "foot_l", "foot_b": "foot_r", "sole": 10}
}
```

Hands and feet are names of **IK chains**, `f` for the near or leading side and `b` for the other. `neck`, `weapon` (a bone in the front hand) and `sole` (pixels from the ankle down to the ground) are optional. The rig faces right and stands upright at rest. All sizes come from the length of its legs.

- `start` counts in ticks. Without it, an action begins when the one before it in the list ends. List actions by `start`.
- `move` goes to `to` in x, from where the actor is or from `from`. `style` is `walk`, `run`, `sneak`, `march` or `sprint`, and `speed` 1 is the natural pace of that style. `duration` sets the time instead. `lean` adds degrees, and `energy` 0 to 2 the size of the swing.
- Feet are planted on the canvas, so they do not slide. A move that follows another the same way takes over its pace. The figure turns to the way it goes; `"face": "right"` makes it walk backwards to the left.
- The body has weight: the trunk, the head and hanging arms follow a start, a stop and an arm that is held out, and swing out after it. Who waits shifts from leg to leg. `"weight": 0` in the `roles` of a rig turns that off, for a machine or a puppet. `stoop`, 0 to 1, rounds the back in all that it does, and `pace` 0.2 to 3 multiplies its natural speed.
- `"path": [{"x": 0, "y": 300}, {"x": 400, "y": 260}]` gives the height of the ground.
- `dash {to}`, `jump {to_x, to_y, height, air: tuck|arch|reach|flip}` and `land` travel and come down. `crouch`, `fall` and `get_up` change the stance, and the next action starts from there. `"thrown": 260` on a `fall` carries the figure that many pixels back through the air first.
- `hang {at, slip}` leaps to an edge, catches it with both hands and hangs there; `at` is the corner of the edge, and `slip` lets one hand slide off and catch again. `climb` then pulls up over it. Their `contact` is the catch, and the first foot on top. Start `hang` at `"run.settle"` of the run before it to leap at full speed.
- `reach {at, hand, busy, take, give}` brings a hand to a place and keeps it there: a handle, a lamp, someone's hair. The body leans, steps or bends its knees as far as that needs. `busy` keeps the hand at work there. `take` with `"at": {"actor": "bottle"}` picks up that thing, which then hangs in the hand as the actor `bottle_held`. `"give": "boy"` hands over what the actor `holds`, and the boy reaches for it by himself; both need a `cast`. The hand arrives at `contact`. A place farther off than an arm, a lean and a step is not reached.
- A `take` or `give` needs at least two ticks. Leave both actors free to reach. The thing changes hands at the giver's `contact` tick, even after a freeze. Give a thing you picked up with the same hand that took it. From the front the nearer hand takes it unless you name `hand`. The thing keeps its world size. When the clocks differ or the prop cannot use `attach.transfer`, it changes hands under the closing fingers without the short settling move.
- `read` holds the thing in the front hand up with both hands and follows the lines. `stare` stops and looks at the viewer: use it for the moment after a surprise.
- `draw`, `slash {direction: down|up|across, hand, heavy}`, `thrust {hand}`, `block` and `sheathe` handle a weapon. After `draw` the figure stands ready until `sheathe`. `punch {hand}`, `kick {foot}`, `slam` and `hit {from: front|back, force}` do without. `hand` and `foot` are `f` or `b`.
- All of these take `intensity` 0 to 2, and a `duration` that stretches every phase. A dash, a jump or a slam needs about two seconds, and one more third of a second from the knee; less than that can jolt, most of all at 12 or 15 frames a second. `idle` breathes and shifts weight. When no action runs, a figure that has acted breathes where it is, unless the actor says `"settle": false`.
- A blow, a block or a draw during a `move` uses the upper body, and the legs go on. A jump, a kick or a fall ends the move.
- An action with an `id` names its **moments**, and any tick in the scene can stand on them: `"start": "cut.contact"` for an effect or a shake, `"duration": "cut.end-cut.start"`. The table below lists them. They count the ticks that freezes add. Actions can stand on each other in chains of any length, and only one that waits for itself is refused. Animals have only `start` and `end`.
- `stop` on `slash`, `thrust`, `punch`, `kick`, `slam` and `land` holds the actor for that many ticks as the blow lands, and `stops` names other actors to hold with it. A blow that another action cuts off before it lands stops nobody. Use it for hit-stop, not a `freeze`: one that starts in full swing jolts the limb, and gives a warning.
- `freeze` stops the actor for `duration` ticks, with its keys and clips, and everything after it comes that much later. Write every other `start` as if there were no freeze.
- Your own keys win over an action. The action takes a property back when it starts after your last key for it. Keys for `x` and `y` at the tick an action starts place the actor for it.
- A stated `start` is never moved. One that comes before the action ahead of it in the list, when that has no `start` of its own, is refused with the tick it could have. After a `fall` the figure gets up by itself in the time there is. If that is less than about a second, the next action starts from the ground, and a warning says when the figure would have been up.
- The acting budget is 60,000 ticks per actor and 240,000 per scene. Each pose generated for a gesture also counts as a tick. Long busy reaches and trembling use more of the budget than holding still. Actions that others cut off count too.
- Let a trip end before something else takes the legs: another trip, a fall, a kick, sitting down. About one cut in a hundred still jolts a knee or slides a foot; `bm critique` finds it, and moving the cut by a tick or two helps. A jump goes over from a trip almost anywhere.

Ticks from the start of each action to its moments, at 24 frames a second, without `duration`. A dash changes with its distance and a jump with its height.

| Action | `wind` | `contact` | `settle` | `end` |
|---|---|---|---|---|
| `slash` | 11 | 18 | 20 | 36 |
| `slash`, `heavy` | 18 | 24 | 27 | 49 |
| `thrust` | 10 | 14 | 17 | 32 |
| `punch` | 6 | 10 | 14 | 26 |
| `kick` | 6 | 10 | 15 | 29 |
| `slam` | 24 | 31 | 37 | 58 |
| `draw` | 11 | 17 | 19 | 34 |
| `sheathe` | 6 | 21 | 21 | 35 |
| `fall` | 4 | 13 | 18 | 27 |
| `dash` (4 legs far) | 10 | 16 | 19 | 32 |
| `jump` | 7 | 27 | 38 | 48 |
| `block` | | 6 | 22 | 35 |
| `crouch` | | 6 | 6 | 16 |
| `land` | | 2 | 11 | 21 |
| `hit` | | 2 | 10 | 27 |
| `get_up` | | 22 | 30 | 46 |

Every action also has `start`. Gestures have `start`, `settle` and `end`, and take a little longer or shorter from one actor to the next. `jump` has `takeoff` (9), `apex` (18) and `land` (27), `dash` has `takeoff` and `land`, `idle` only `start` and `end`, and `move` has `settle`, `arrive` and `end`.
