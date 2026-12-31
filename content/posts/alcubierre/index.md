---
title: "Riding an Alcubierre warp drive down the street"
date: 2026-12-31
slug: "alcubierre"
description: "Small three.js interactive demo that shows the distortions caused by moving close to light speed, and provides a faster-than-light Alcubierre drive you can drive and watch it leave/pass you/arrive"
tags: ["app", "three.js", "graphics", "physics"]
ShowToc: false
---

One extension I wanted to do to the previous **[Lightspeed](https://1danielcoelho.github.io/lightspeed/)** demo (where you can walk at speeds close to the speed of light) was to let you ride an [Alcubierre drive](https://en.wikipedia.org/wiki/Alcubierre_drive) ship through it. It didn't fit that app very well though, as it wasn't built to handle warping of space, which is needed for that demo.

So with this blog post I'm showing another dedicated app I vibe-coded for the Alcubierre warp drive demo alone, which you can try out **[here](https://1danielcoelho.github.io/Alcubierre/)**. It overall looks like this:

[![Base screenshot](screenshot.jpg)](screenshot.jpg)

The main idea of the Alcubierre drive is that instead of trying to move the ship through space faster than light (which is not allowed), it instead moves a bubble of space faster than light (which is okay), carrying the ship along with it.

In the app we have a long track with two ends ("A" and "B"), and you can send a ship along the track back and forth, which engages the warp drive every trip. There's a menu on the top left that lets you teleport to either end, the middle, or into the ship. You can also move and jump around and get on/off the ship at any time. The app uses ray tracing to try to show what this all would actually look like.

One minor thing I really liked about this one is the little diagram on the top left, that shows you where you and the ship "currently" are.

## Cool gifs

I encourage you to check the app and walk around, but if you don't want to, here are some gifs of the more interesting parts, in my opinion:

Basic ride in the ship at 2.0 c (twice the speed of light), looking around. Everything ahead gets blueshifted and brighter, and everything behind goes black since no light can catch up to the bubble:
[![Riding the ship at 2c](ride.gif)](ride.gif)

Likely the weirdest result of all: Here we're sitting still in the middle of the track, and the ship is going at 2c from the left to the right. You see absolutely nothing (after all, it's going faster than its own light) until it pops up right next to you. At that point you see it twice: One image flies away towards the right (the light that the ship is emitting towards you as it flies right arrives at your location normally), but also you see a black bubble going _backwards_ to the left: That is the light that the bubble was emitting on its journey before arriving at your location (technically light that was stuck in the rear wall of the bubble). The light from when the ship was further away took longer to arrive than the light from when the ship was closer, so you see the closer light first, then the slightly further away light next, etc., effectively seeing the bubble "moving backwards":
[![Ship going past at 2c](pass.gif)](pass.gif)

Watching the ship move towards B at 2c. The image you see is moving way slower than the ship actually is, as the ship is moving faster than the light can make its way back. If you waited, the ship would make the trip in 15 seconds, but you'd see it take 40 seconds to arrive after it left:
[![The ship leaving](leave.gif)](leave.gif)

Now sitting at B watching the ship arrive after traveling at 2c. You see nothing, and then it just shows up, as it moves faster than its own light. Then you see its past light arrive, just like in the case where we're sitting in the middle. On some of the other gifs you can see a white arched light gliding over the buildings, but it's very clear here. It's effectively a shockwave: As the bubble moves forward the light in front of it is piling up, and what you're seeing is those surfaces being lit by that pileup as it scans past them. There's also a flash when the bubble arrives, which is the front part of that shockwave hitting our eyes. In reality this would fry everything in front of it, but for the demo it just looks like a barely noticeable flash. You can see the shockwave on the black bubble moving backwards as well.
[![The ship arriving](arrive.gif)](arrive.gif)

If the ship moves at 0.6c the distortions are not that crazy and it just looks like a weird lens. No shockwave either:
[![The ship going past slower than light](slow.gif)](slow.gif)

Stepping off the ship mid-flight, at 2c. This was a bit disappointing: I expected you to be flung out carrying the momentum, but since you're actually static inside the bubble, you don't really have any momentum, and you just fall down. If you sprint off slightly towards the front it throws you to the side a little bit. In reality I think any matter crossing the warp bubble would be torn apart and smeared over a long area, as space itself is moving away in one part and static in the other?
[![Stepping off the ship during the trip](off.gif)](off.gif)

If you stand in the way of the ship the warp bubble drags you along for a while. Like the above result the "real life" outcome would likely not be pretty.
[![Standing in the way of the ship](swept.gif)](swept.gif)

## Implementation details

Like all the other demo apps "I've" made recently, this is completely vibe-coded with Opus 5.6 on high effort. Claude wrote a separate light tracer using a different set of equations to compare against and other than some very rare edge cases the two results agree to better than 0.1% on the output light rays. I also used a clean adversarial context to review the approach and math, which wrote another tracer to compare. It found a few small issues which are now fixed, but overall it seemed to agree.

Note that this is actually a full raytracer, using a few rays per pixel at most, given that the materials are pretty simple. It has a mechanism where it will bring down the resolution to match a usable framerate so if you're seeing it a bit blurry that is probably why. On a more powerful machine it matches the full resolution of the canvas.

Some references:
- [The warp drive: hyper-fast travel within general relativity](https://arxiv.org/abs/gr-qc/0009013), Alcubierre's original paper from 1994;
- [Null geodesics in the Alcubierre warp drive spacetime: the view from the bridge](https://arxiv.org/abs/gr-qc/9907019), about what you'd see from the ship. The color shifts straight ahead and behind are checked against this one;
- [Detailed study of null and time-like geodesics in the Alcubierre Warp spacetime](https://arxiv.org/abs/1107.5650), about how light and objects move through the bubble;
- [The Alcubierre Warp Drive: On the Matter of Matter](https://arxiv.org/abs/1202.5708), about all the stuff that piles up at the front of the bubble;
- [Warp Drive With Zero Expansion](https://arxiv.org/abs/gr-qc/0110086), which also describes the Mach cone and the infinite blueshift there;

Some caveats:
- The bubble's wall is somewhat simplified, and space is considered completely flat on the ship and outside of the bubble;
- The lighting is simplified as well: The ship is always lit as if it were parked and has a normal shadow. In reality there would be a lot of bending there and likely some caustics;

It's open source and on GitHub [here](https://github.com/1danielcoelho/Alcubierre).

Cheers!
