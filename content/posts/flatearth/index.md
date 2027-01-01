---
title: "What a flat Earth would look like"
date: 2027-01-01
slug: "flatearth"
description: "Small three.js demo that shows what New York, Toronto and the mountains near Seattle would look like if the Earth were tiny, flat, or curved up around you"
tags: ["app", "three.js", "graphics", "physics"]
ShowToc: false
---

I always wanted to visualize what difference it would actually make on the horizon level if the Earth were flat. I knew it wouldn't be that drastic a difference especially if you were standing at sea level, but I still wanted to see it.

With LLMs now all that took was a few prompts to produce a complete app, which I called **[FlatEarth](https://1danielcoelho.github.io/FlatEarth/)**.

In there you can see three different locations (New York, Toronto and the mountains near Seattle) and can configure the Earth's radius to anything between a tiny moon and an actually inverted moon (so the terrain curves upward), which turned out to be one of the most interesting aspects of the app I think.

Here is New York on the inside of a ball with a radius of 10km:

[![New York inverted](screenshot.jpg)](screenshot.jpg)

I was really impressed by the geometry, texture and rendering quality that Claude could come up with so quickly. It even added a Time of Day slider there because why not.

The three different locations are because I wanted to visualize the effect at three different height levels:
- In New York you're a few hundred meters up on top of the Rockefeller Center;
- In the Toronto scenario you are standing on the shore of Lake Ontario, and you can see Toronto just barely poking out from behind the Earth's curvature;
- In the Seattle scenario you're 11km up, standing on top of an airliner.

I think those make a lot of difference, as you'll see.

## Cool gifs

As always here are some gifs of the more interesting parts, if you don't want to or can't open the app right now:

The goal of the app: Looking at the difference in the horizon level between a real and flat Earth, in New York. As you can see, it's actually very subtle! The second time around is without the haze in the distance, so that it's a bit easier to see (although most of that shift is actually from the air bending the light, more on that below):
[![The horizon in New York going from the real Earth to a flat one and back](horizon.gif)](horizon.gif)

If you want something cooler though, here is the New York scenario with the radius going from real Earth to 2km, then back to inverted with a radius of 8km:
[![New York while the radius of the Earth changes](sweep.gif)](sweep.gif)

Toronto scenario going from real Earth to flat Earth and back. You can clearly see Toronto moving behind the horizon line:
[![Toronto's skyline rising out of the lake as the Earth becomes flat](lake.gif)](lake.gif)

I think it was expected that the effect was more pronounced the higher you were. Here is the Seattle scenario looping between Earth radius, flat Earth, back to Earth radius, and then Moon radius:
[![Mount Rainier from an airplane on the real Earth, a flat one, and one the size of the Moon](seattle.gif)](seattle.gif)

Here is a sunrise to sunset gif in New York. I never asked Claude to do this but it turned out pretty cool:
[![A whole day in New York, from sunrise to sunset](day.gif)](day.gif)

## Implementation details

If you've been reading these posts for some reason you can guess that like all the others, this was completely vibe-coded with Opus 5.6 on high effort. Unlike the others this is not a ray tracer though, it's a simple rasterizer and all the bending happens in the vertex shader.

Claude got the terrain and geometry from public data: Real 3D models, footprints, heights and aerial photos. In the New York scene there are almost 400k buildings, although most of the far away ones are just boxes.

As you can see Claude cooked up some nice atmospheric scattering effects, and even factored in how the light bends down a little due to the air getting thinner with height, which lets you see slightly further than you otherwise would. Apparently on a flat Earth the horizon ends up slightly _above_ eye level by about 1.3 degrees because of it (or 0.7 degrees from the airplane), although the haze usually hides it.

As for accuracy, Claude wrote a separate path tracer to compare the brightness of the sky against, and they mostly agree to about 10-20%. The exception is the sky near the horizon around sunrise and sunset, where ours can be a third or more too dark. We also ran an adversarial review at the end that found a few issues, most of which were fixed.

Some references:
- [A Scalable and Production Ready Sky and Atmosphere Rendering Technique](https://sebh.github.io/publications/egsr2020.pdf), which the air is based on;
- [Advanced Earth Curvature Calculator](https://walter.bislins.ch/bloge/index.asp?page=advanced+earth+curvature+calculator) by Walter Bislin, if you want to play with the actual numbers;
- [A Metabunk thread](https://www.metabunk.org/threads/views-of-toronto-from-hamilton-and-fort-niagara-illustrate-earths-curvature.8149/) about this same view of Toronto, including a video that supposedly shows more of it than the curvature should allow. Apparently on some days there are mirages that let you see a lot more of the city than you should;
- The data comes from the cities of New York and Toronto, [OpenStreetMap](https://www.openstreetmap.org/copyright), [Overture Maps](https://overturemaps.org), Microsoft, USGS, Mapzen, [Sentinel-2 cloudless](https://s2maps.eu) and NASA. There's a full list [here](https://github.com/1danielcoelho/FlatEarth#credits);

Some caveats:
- There's no "correct" way of doing the inside-out Earth, especially when we start shrinking the radius. I didn't want the city itself to shrink proportionally and become real tiny either. So what we do is keep the geometry near you at its real size and bend it, letting it get smaller further up the walls, and the "remainder of the earth" we pretend is water, with a made up coastline straight up. Having water directly up is good as otherwise the point where everything else meets would make an ugly singularity;
- Of course in the inverted cases the light shining on the ground is made up as everything would have been enclosed... We could have made some kind of inner sun in the middle but I figured that wasn't really the point of the app anyway;
- The shapes of the buildings are real but the windows and materials are all made up.

It's open source and on GitHub [here](https://github.com/1danielcoelho/FlatEarth).

Cheers!
