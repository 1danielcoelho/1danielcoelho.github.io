---
title: "Walking through a wormhole"
date: 2026-12-27
slug: "wormhole"
description: "Small demo where you can walk through a wormhole and get a feel for how it curves space and distorts light"
tags: ["app", "three.js", "graphics", "physics"]
ShowToc: false
---

The previous vibe-coded project was a **[black hole visualizer](https://1danielcoelho.github.io/blackhole/)**, so the natural follow-up is a wormhole visualizer, which you can try out **[here](https://1danielcoelho.github.io/Wormhole/)**. Here is what it looks like:

[![Base screenshot](screenshot.jpg)](screenshot.jpg)

I went for a "human scale" setup here to try and help make sense of what is going on, so there's a little bridge you can walk on to go through the wormhole.

Like the black hole visualizer, this is a ray tracer with 1-4 rays per pixel since objects may be visible multiple times on the screen due to the extreme light distortions. There's an interesting system that automatically drops down the resolution to meet a usable framerate, so if it looks low res to you that is probably why. On a more powerful system it shouldn't look lower res than the canvas size.

Also like **[Lightspeed](https://1danielcoelho.github.io/lightspeed/)** and **[Blackhole](https://1danielcoelho.github.io/blackhole/)**, this is completely vibe-coded with Opus 5.6 on high effort. I have no clue whether any of this is physically accurate to be honest, although it does seem to match what I could find on my references. Claude also wrote a separate version of the light path raytracer to compare against using a different set of equations, and it tells me the light directions are off by a lot less than one pixel at 1080p. I also used an adversarial context to review the approach later, which found a couple minor issues but otherwise seemed to be okay with it.

Here are some gifs of things I thought interesting, if you don't want to or can't open the app:

Walking into one mouth and coming out the other side. There is no hard edge, it's just "curved space" all the way through:
[![Walking through the wormhole](walk.gif)](walk.gif)

Another character walking in a loop through the wormhole:
[![Someone walking into one mouth and out of the other in a loop](loop.gif)](loop.gif)

Changing the length of the throat:
[![Changing the length of the throat](length.gif)](length.gif)

Looking to the side from the middle of the throat. Like it is said in The Overview Effekt's video, it kinda looks like space "unfolds into an infinite plane" on either end. I don't really understand this but Claude is telling me that if you go straight out the "side" of the throat, you just go around in a circle and end up back where you started, so that the thin flat color stripe between the two planes repeating off to infinity is the back of your own head:
[![Looking to the side inside the throat](sideways.gif)](sideways.gif)

Here is another view looking off the side of the throat. On the previous gif you don't see the planes repeating off to infinity because "your head is in the way". In here we turn off the player's own body, and you later see the NPC walking behind you on the bridge. There are several copies of the NPC's image, the first being the light rays after one lap around the throat, then two laps, etc. When they're right behind us all the copies bunch up. The NPC's image also ends up upside down, as the brown is its hair:
[![Looking to the side of a long throat while someone walks behind](behind.gif)](behind.gif)

Apparently gravity is weaker inside, since the pull from the ground has "to come in through the mouths". If you make the throat long enough and jump in the middle, you float up, flip over and land somewhere else on the bridge that "was above your head the whole time", and if you continue walking you come out on the opposite side of the mouth (???). I'm not sure I really grok this but I'm told it's actually correct. Claude added the automatic flipping though, but "in reality" we'd land on our heads:
[![Jumping inside the throat and landing on the bridge above](jump.gif)](jump.gif)

You can also turn off the curved space, and then it's pretty much just the portals from Portal:
[![Switching curved space on and off](flat.gif)](flat.gif)

Some references:
- The Overview Effekt's video [Wormhole Traversal Visualized](https://www.youtube.com/watch?v=Xo3u0zl7gMQ), which is awesome. By chance I ran into it the day after I published the black hole visualizer, which basically prompted this demo app;
- Scott Manley's [What Would Travelling Through A Wormhole Look Like?](https://www.youtube.com/watch?v=V7e-1bRpweo) and its [follow-up](https://www.youtube.com/watch?v=PVO8nvb1o2w) that I watched a long time ago and still remember;
- [Visualizing Interstellar's Wormhole](https://arxiv.org/abs/1502.03809), from the people who made the one for the movie. Claude says the shape of the wormhole here is based on that reference, with some changes so that space is completely flat a few meters away from it;
- [Morris and Thorne](https://doi.org/10.1119/1.15620), the 1988 paper about wormholes that you could actually travel through;

Some caveats:
- This is about the simplest wormhole you can have, and it doesn't do anything to time. This means there's no time dilation or color shifting like on the other two demo apps. I was planning on adding this later but I figured it's crazy enough as it is;
- The bridge and the people just bend along with the space, and are indestructible. "In reality" all this stuff would be ripped apart;
- The sunlight is somewhat simplified: Inside of the wormhole the sun just shines as if space was flat, and we're missing the light that should go into one mouth and come out of the other. So some parts should be brighter or darker, and there would probably be some caustics. The lighting is not exactly the point though;

It's open source and on GitHub [here](https://github.com/1danielcoelho/Wormhole).

Cheers!
