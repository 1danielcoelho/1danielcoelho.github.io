---
title: "Dropping clocks into a black hole"
date: 2026-12-26
slug: "blackhole"
description: "Small demo where you can look around a spinning black hole with an accretion disk, and drop things into it to see the effects of light bending, redshift and time dilation"
tags: ["app", "three.js", "graphics", "physics"]
ShowToc: false
---

I vibe-coded another slopper, this time yet another black hole render/visualizer, but this one is "mine". It's a three.js app where you can orbit around a stationary or rotating black hole, see objects float around and into it, and turn on a bunch of grids and orbit lines to try and make sense of what is going on. You can play with it **[here](https://1danielcoelho.github.io/Blackhole/)**, and it looks like this:

[![Base screenshot](screenshot.jpg)](screenshot.jpg)

Because of the extreme light distortions around a black hole, an object may be visible multiple times on the screen. This means you can't do this stuff (easily) with a simple rasterizer, and this is a raytracer instead. It's only one sample per pixel, and each ray also keeps track of time, so you can see everything as it was when its light left its origin point. Even the orbit lines get distorted, as they are actual tubes in space.

The resolution should automatically decrease to match a decent framerate, so if you're seeing it a bit low-res/blurry that is probably why.

Here are some gifs of things I thought interesting, if you don't / can't open the app:

A planet getting stretched into a full ring when it passes exactly behind the black hole (an [Einstein ring](https://en.wikipedia.org/wiki/Einstein_ring)):
[![A planet passing behind the black hole and turning into a ring](ring.gif)](ring.gif)

A clock and a ball falling into it, getting redder, darker and slowing down as they fall in. As I understand it, theoretically we never see them actually cross the event horizon, they just fade out:
[![A clock and a checkered ball falling into the black hole](fall.gif)](fall.gif)

If you have a rotating black hole and turn off the color shifting and beaming, you can see the ball "freeze" at the event horizon, and then get smeared around as it spins:
[![A checkered ball frozen at the event horizon of a rotating black hole](frozen.gif)](frozen.gif)

Going from stationary to maximum spin. As I understand it the frame dragging around it means the disk can get a lot closer and hotter, and the actual black hole shadow (the literal "black hole") gets a bit distorted and stops looking like a perfect circle:
[![Increasing the spin of the black hole](spin.gif)](spin.gif)

Just looking at the disk from different angles:
[![Moving the camera around the disk](orbit.gif)](orbit.gif)

We're having the accretion disk glow at some temperatures where we can actually see things, but if you raise the temperature to something more realistic (~1 000 000K) it looks like this:
[![Raising the temperature of the disk until everything is white](hot.gif)](hot.gif)

Like **[Lightspeed](https://1danielcoelho.github.io/lightspeed/)**, this is completely vibe-coded with Opus 5.6 on high effort. The only assurance of accuracy I can provide is that I've had Claude write a separate reference tracer to compare against, which uses a different set of equations. In those comparisons, the black hole shadow edges and light directions are off by at most one pixel at 1080p, even at maximum spin.

Some references for different aspects of the app:
- [Gravitational lensing by spinning black holes in astrophysics, and in the movie Interstellar](https://doi.org/10.1088/0264-9381/32/6/065001), from the people who made the one for the movie
- The heat of the disk follows [Page and Thorne](https://doi.org/10.1086/152990), and the maximum spin of 0.998 comes from [Thorne](https://doi.org/10.1086/152991), both from 1974
- The background is from NASA's [Deep Star Maps 2020](https://svs.gsfc.nasa.gov/4851/)

Some caveats:
- The clouds on the accretion disk are just some noise and not an actual fluid simulation. I'm told that how fast it moves and how the heat is spread out follow the real behaviors, more or less;
- The planets are real size, but the clocks and balls are very large (~half the radius of Jupiter) so that we can easily see the distortions. It goes without saying they'd be ripped apart very quickly in "reality", but are indestructible here;

Edit: We recently tweaked this to look a bit cooler, and also to add a dropdown so you can pick between Neutron Stars, Pulsars and Magnetars. I think these look very cool as well, and spin extremely fast. Here is a gif of the Crab Pulsar going from real time to something we can see:
[![The Crab Pulsar in real time, and then slowed down until you can see it turn](crab.gif)](crab.gif)

Claude decided to use Manhattan as a prop around the Neutron star to provide a visual scale. The Neutron star also bends light quite heavily, so here it is with Manhattan going behind it:
[![Manhattan orbiting a Neutron star](manhattan.gif)](manhattan.gif)

It's open source and on GitHub [here](https://github.com/1danielcoelho/Blackhole).

Cheers!
