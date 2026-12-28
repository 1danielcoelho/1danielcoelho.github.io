---
title: "Walking around at nearly the speed of light"
date: 2026-12-24
slug: "lightspeed"
description: "Small demo where you can see the visual distortions caused by moving around near the speed of light, such as color shifting, length contraction and beaming"
tags: ["app", "three.js", "graphics", "physics"]
ShowToc: false
---

I recently vibe-coded a small three.js app where you can walk around, set different values for the speed of light, and see the different visual distortions you'd get when your walk speed approaches it. You can play with it **[here](https://1danielcoelho.github.io/Lightspeed/)**, and it looks like this:

[![Base screenshot](screenshot.png)](screenshot.png)

There are a bunch of rotating and moving objects in the scene to help visualize the effects, and some more options on the top left.

This is completely vibe-coded with Opus 5.6 on high effort. The only assurance of accuracy I can provide is that I've had Claude produce a reference renderer to compare against (in every test, less than 1% of the pixels are off by more than one pixel, even if moving at 0.995c), and used an adversarial context to review the approach later.

The distortions we can see here do overall match the effects I see in other apps like this (which I took as a reference), like:
- [A Slower Speed of Light](https://gamelab.mit.edu/games/a-slower-speed-of-light/) by the MIT Game Lab, the main inspiration, and its engine [OpenRelativity](https://github.com/MITGameLab/OpenRelativity)
- [Relativistic Spaceship](https://dmytry.github.io/space/), where you fly a ship through space
- [Relativity Park](https://rivendell.dmitrybrant.com/relativity/), a walk through a park where light moves at 5 km/h, very similar to this

Other references for some aspects of the app:
- Measured material colors from the [USGS Spectral Library](https://doi.org/10.5066/F7RR1WDJ), and the ASTM G173 sunlight spectrum
- Two classic results from 1959: a moving sphere always has a circular outline ([Penrose](https://doi.org/10.1017/S0305004100033776)), and a passing object looks rotated ([Terrell](https://doi.org/10.1103/PhysRev.116.1041))

Yes like the ones listed above there are many many apps like this, but I wanted it to feel somewhat more grounded and to see a specific set of objects like the clocks, rotating cube and ball, so "I" made my own.

Plus there are some other cool features such as spectral rendering (where the materials have full spectra into the ultraviolet / infrared so we can show something reasonable when doing color shifting), or how the sound for the trams is also Doppler shifted acordingly.

Here are some gifs of areas I thought interesting, if you don't want to open the app:

A beachball bouncing up and down at low c seems to turn inside out, as after the bounce we first see the part closest to us (the top) bounce back before the part farthest away (the bottom):
[![Beach ball bouncing](ball.gif)](ball.gif)

A carousel going around at very low c starts showing beaming effects in addition to heavy distortions due to light travel delay:
[![Carousel with beaming](carousel.gif)](carousel.gif)

Here is probably the main feature, moving forward and backwards approaching c:
[![Moving forward and backward](running.gif)](running.gif)

Some trams moving past us:
[![Trams passing](trams.gif)](trams.gif)

Looking up at a windmill at low c (with the clock going crazy on the right of the frame as well):
[![Windmill](windmill.gif)](windmill.gif)

Some caveats:
- In order to gauge the passage of time better there are clocks everywhere, but I made it so that (without any distortions) the "seconds" hand goes around in 1 real life second, and the minute hand goes around in 12 real life seconds;
- Even if you are standing still (and so in the same frame of reference as the clocks), at low enough c the clock "seconds" hand will take longer than 1 second to do a full turn. This is because at low enough c, the tips of rotating objects would start to want to move faster than c. Physics would likely respond to that with stuff breaking and ripping itself apart, but for this I chose to consider "indestructible materials". Likely what would happen in that case is that the e.g. clock motor would just fail to rotate the clock hands fast enough to sustain a full rotation in 1 second (as it would require infinite energy) and the clock would just fail to be a good clock, taking longer per turn, which is what we simulated with the app.
- There are some sound effects for atmosphere, but sound "propagates at the speed of light". This can be interesting though as there is a bouncing ball there that emits a sound every bounce, and you can use its sound to get a feel for the passage of time once the distortions get strong enough. The same above caveats apply though: The ball can't move faster than c either so it will move slower at low enough c, even if you are standing still;
- Shadows are somewhat simplified, in that we ignore the time it takes the light to go from the object to the ground;
- Rotating objects are length-contracted too. The disks (including the whole of the carousel) tend to shrink as the outer parts want to shrink more than the inner parts (this is known as the [Ehrenfest paradox](https://en.wikipedia.org/wiki/Ehrenfest_paradox)). We're simulating an infinitely rigid material here so that leads to the whole thing shrinking. In "reality", these objects would just fly apart instead, but this at least helps visualize the effect of length contraction.

It's open source and on GitHub [here](https://github.com/1danielcoelho/Lightspeed).

Cheers!
