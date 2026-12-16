# Selvática Residences: interactive tower walkthrough

A single-page, no-build website (plain HTML, CSS and JavaScript) for **Selvática Residences** by **Privé Real Estate**.
Nothing is rendered in 3D. The page only plays and scrubs short video clips and fades between still renders.

Open `site/index.html` through any static web server (videos and `units.json` do not load from `file://`).

```bash
cd site && python3 -m http.server 8765
```

## Loading (cold page / refresh)

Only `stage1.mp4` is fetched at once. The two flight clips (`stage30_k15`, `stage20_k15`) come next, then the walkthrough files of the level on show (they wait for the flight clips), then the rooftop, terrace and pool clips. Anything the visitor asks for earlier is fetched immediately, and a flight, the rooftop move or the terrace/pool move never starts before its clip is fully buffered (a small "Loading" pill shows if that takes more than half a second), so a fresh page cannot stutter halfway through a move. In the tour a "Loading" pill also shows if the visitor scrolls ahead of the clips that have arrived. The way back from the level 20 unit plays 1.45 times faster than the way in (`BACK20`). `tools/apply_glitch.py` is the patch that added this to the template.

The virtual tour bar has a hint pill above it (`#tbHint`): "Select an area or scroll to explore". It shows and hides together with the bar, on both levels.

Front screen: the menu box under the filters has three tabs (Rooftop, Social Area, Wellness; the Availability tab is gone) and is 20 % narrower than the filter box. The level card's map shows the north arrow, City View and Sea View bigger. On the rooftop, terrace and pool screens every pill and button (Pool / Gym / Terrace labels, Explore Main / Upper Level, Back, Show top view) uses the Request Information blue (`--blue` in the page's CSS). `tools/apply_blue.py` is the patch.

Update: the Availability tab is back in the lower left menu box; the Availability filter group (Available / Reserved / Sold) is gone from the filter box. Both left boxes are 20 % narrower (426 px at the panel scale), type and controls are bigger, and the pair still fills the level card's height. All olive green in the interface (buttons, headings, form, Purchase Command Center, pop-ups, plan and tour screens) is now blue; only the status colours (green = Available, yellow = Reserved, grey = Sold on the unit map, table and pills) stay. `tools/apply_v2.py` is the patch.

## What the visitor can do

| Step | What happens |
| --- | --- |
| Front screen | Left glass box: the filters, centred on the level card (availability, price, bedrooms, layout by total area, floor selector, orientation) with a **View Options (n)** button that shows the matching units on the building, one block per unit in the status colours (it turns into **Hide Options (n)** while on). Right glass box: the level card (plan, unit table, selected residence). Hover any level, or use the floor selector, to change the level. **Front / Left / Rear / Right** is a toggle only for now. **Rooftop** and **Amenities** pills sit to the right of Request Information on the front screen (Rooftop flies to the rooftop like clicking the top of the tower; Amenities is not connected yet; both are hidden on phones). **Request Information** (bottom left; stacked above Back to Building on the rooftop view; top right on phones) opens the contact form (it does not send anything yet). Unit data is placeholder data in `units.json`. Status colours are used everywhere: **green = Available, yellow = Reserved, red = Sold** (plan map, legend, table, residence badge, Availability filter chips, plan screen). The colours are the `--st-*` variables at the top of the stylesheet. The level name (*Level N*, *Podium Level* or *Rooftop Amenities*) is shown above the level card, outside the box, and changes as the visitor moves through the building. |
| **Explore Residence** (levels 30 and 20 only) | Flight into the unit, then the **plan screen**: the plan video moves left on white, title block (Residence number, Available pill, Level and View tags) and a details box on the right (price, price per m², bedrooms, area, rows, Enter Virtual Tour). Scrolling is locked here. **Back to Building** reverses the flight. |
| **Purchase Command Center** (button at the top right of the white details box on the plan screen, levels 30 and 20) | Full-screen page in the green of the request form: Prime logo and **Request Information** in the top bar. Left: the unit's 2D plan, price, price per m² and features (bedrooms, bathrooms, area, level, view) with **Back to Residence**. Middle: the payment plan (reservation USD 5,000, 10% down payment less the reservation, 20% during construction, 70% at handover) and the purchase options. **Mortgage**: equity contribution slider (20-80%), interest rate slider (3-9%), loan term (15 / 20 / 25 / 30 years), own capital and estimated monthly payment (standard annuity). **Cash Purchase**: developer payment plan or pay in full (placeholder 3% discount, `CASH_DISC` in the code). Right: rental potential (monthly and annual rent, gross yield), the living room picture, and **Submit an Offer** / **Get Personalized Proposal** (buttons only for now). Esc or Back to Residence returns to the plan. |
| **Enter Virtual Tour** | On level 30 the plan flies straight into the living room by itself (on level 20 it zooms to the front door and then the living room), then scrolling walks through the apartment. A bar at the bottom shows the rooms (Living Room, Dining Room, Kitchen, Master Bedroom, Bedroom 2); the current room is highlighted and a click glides to it. **Back to Residence ... Overview** (under the logo) stays visible and returns to the plan screen. |
| Rooftop corner view | Pool and Terrace labels (with leader lines) open a photo pop-up; the Gym label is shown but not clickable (no image yet). **Explore Main Level** / **Explore Upper Level** open the top view on that level. **Back to Building** is bottom left. |
| Click the **rooftop** (top level) | Clip 1 pushes in to the top of the tower, clip 2 swings to the corner view of the rooftop amenities. **Back** (or Esc) plays it in reverse. |
| **Show top view** (on the corner view) | Clip 3 tips the view straight down onto the plan. The **Top floor** plan shows first, with a **Main floor / Top floor** switch (cross-fade). Hover an area to see its name. **Back to corner view** reverses it (from the main floor it settles on the top floor first). |
| **Terrace** / **Pool** pills (rooftop corner view) | Terrace: the camera glides down to the terrace and spiral staircase (clip 7) and stops there; scrolling does nothing on this view for now. Pool: the same move runs half way, then the picture dissolves into the pool view (the last picture of `stage14`, pool on the left, loungers on the right); Back dissolves to the half-way picture and the camera rises to the corner view. The Gym pill is not clickable. |
| Hover **level 30**, then click **unit 8** in the card's map | Clip 1 pushes in from the whole tower to the top of the tower, then one joined clip (`stage30_k15`, 1080p, two of every three frames kept) comes down the facade onto a window (a new bridge clip), passes through the glass into the living room and lifts out to the unit 8 plan on white (the new, big floor plan). The whole flight plays in about 3.9 s and stops on the plan. **Back** reverses it. |
| **Scroll** on the plan (level 30) | Walks through the apartment with the new 1080p clips, see the line above and the section on the level 30 flight. Scroll back to go back. The **Back** button disappears as soon as scrolling starts and returns at the start, or when the walkthrough has finished on the plan (Back then reverses the flight; Esc follows the same rule). Wheel, touch drag and arrow keys work; Space / Page Down glides to the next clip. |
| Hover **level 20**, then click **unit 5** in the card's map | One joined clip (`stage20_k15`, 1080p from the Topaz upscales, the 17 s flight with two of every three frames kept, so it plays in about 3.3 s) pushes in from the whole tower to the middle of the facade, passes through the glass into the living room and lifts out to the unit 5 plan on white. **Scroll** on the plan plays the unit 5 walkthrough (`walk20_1`, `walk20_2`, `walk20_3`, about 136 s): plan > front door > entrance hall > living room > dining and hallway > kitchen > back to the hallway > master bedroom > turn to the two doors > closet > back to the two doors > bathroom > back to the two doors > all the way back to the hallway > secondary bedroom (door on the left of the hallway) > back to the hallway > back through the living room to the entrance > zooms back out to the unit 5 plan, where the walk ends. The **Back** button disappears as soon as scrolling starts (as on level 30) and returns at the start or when the walk has finished on the plan. The "closer to the bed" clip (`L20_12`) is kept in the folder but left out of the scroll. The secondary bathroom (right-hand door by the end door) is not done yet: the generator kept choosing the end door. Scrolling back plays it in reverse. **Back** eases back to the plan, then reverses the flight. |

## Files

```
site/
  index.html          the whole page (HTML + CSS + JS in one file)
  plan20.webp (level 20), plan20n.webp (level 30, the big floor plan), plan30.webp (old level 30 plan, no longer used)  2D plans shown in the Purchase Command Center
  units.json          placeholder unit data: types (beds, areas, view), prices, reserved / sold units per level, and per-unit overrides (edit by hand)
  residence.webp (default living room, levels without a walkthrough), res30.webp (level 30 living room), res20.webp (level 20 living room), tb*.webp, area_*.webp, modal_bld.webp   images of the Explore Residence box, the plan screen, the tour bar, the rooftop pop-ups and the request form
  building.webp       the front elevation of the tower (hover layer and hub picture)
  logo_prive.png      Privé Real Estate logo (top left)
  logo_selvatica.png  Selvática Residences logo (headline block)
  plan_main.webp      top-view render, main amenity floor
  plan_top.webp       top-view render, top amenity floor
  stage1.mp4          clip 1: full tower to the top of the tower        (1080p, 3 s)
  stage2.mp4          clip 2: top of the tower to the rooftop corner view (1080p, 3 s)
  stage3.mp4          clip 3: corner view to the straight-down top view   (1080p, 4 s)
  stage7.mp4          clip 7: rooftop corner view to the terrace / staircase (1080p, 5 s)
  stage14.mp4         terrace > pool edge > turn to the sea, scrubbed by scrolling (1080p, 18 s: the old pool clip, the pool-edge clip and the sea turn joined; the page plays it forwards, then backwards)
  stage12.mp4         OLD unit 8 flight (no longer used by the page; level 30 now uses stage30_k15.mp4)
  walk1.mp4 ..3       the OLD level 30 walkthrough, 720p (no longer used by the page, kept for reference); see below
  walk1r.mp4 ..3r     the same three files played backwards
  stage20_k15.mp4    unit 5 on level 20 flight: push-in from the whole tower, through the glass, lift to the plan on white (720p; the 17 s flight at 1.5x, 11.3 s of footage, plays in about 3.3 s)
  stage30_k15.mp4     unit 8 on level 30 flight, after clip 1: top of the tower > facade (new bridge) > through the glass > lift to the big plan on white (1080p; two of every three frames kept, 273 frames)
  walk20_1.mp4, walk20_1r.mp4  level 20 unit 5 walkthrough so far: plan > entrance > living room > dining > kitchen (1080p, 30 s, all four clips Topaz upscales) and the same played backwards
  walk20b_1.mp4, walk20b_1r.mp4  LEVEL 30 unit 8 walkthrough (new), part 1: plan > living room > dining > kitchen > pan left > pan right to the hallway (1080p, 34 s, Topaz upscales) and the same played backwards
  walk20_2.mp4, walk20_2r.mp4  level 20 unit 5 walkthrough, part 2: hallway > master bedroom, the turn to the two doors, closet, bathroom, closer to the bed (33 s, 720p enlarged to 1080p, not upscaled yet) and the same played backwards
  walk20b_2.mp4, walk20b_2r.mp4  LEVEL 30 unit 8 walkthrough (new), part 2: hallway > master bedroom (new clip), the turn to the two doors, closet, bathroom (35 s, 1080p) and the same played backwards
  walk20_3.mp4, walk20_3r.mp4  level 20 unit 5 walkthrough, part 3: hallway > secondary bedroom (8 s, Topaz 1080p) and the same played backwards (`tools/build_walk20_part3.py`)
  walk20b_3.mp4, walk20b_3r.mp4  LEVEL 30 unit 8 walkthrough (new), part 3: hallway > secondary bedroom (8 s, Topaz 1080p) and the same played backwards (`tools/build_walk20d.py`)
tools/                helper scripts used while making the clips (see below)
.github/workflows/pages.yml   GitHub Pages deployment
walkthrough_720p/     the walkthrough as delivered: selected clips, assembled master, generation report
```

Clips are encoded for scrubbing: H.264, no audio, keyframe every 6 frames, `-movflags +faststart`.

## Editing without touching images

**Unit data.** Open `site/units.json`: `types` (bedrooms, interior and exterior m², view, bay) for units 1 to 9, `price` (base USD per m² and the step per level), `reserved` and `sold` (unit numbers per level) and `override` (replaces the type of one unit on one level: level 30 unit 8 is 110 m², level 20 unit 5 is 80 m², both 2 bedrooms). Any unit not listed as reserved or sold is available. All values are **placeholders**. Levels 1 to 5 (the podium) use the same plan, unit types and numbers (101 to 509) as levels 6 to 32.

**Settings at the top of the script in `index.html`:**

| Name | What it does |
| --- | --- |
| `RATE` | Playback speed of the rooftop flight (3.2 = about 2 s). |
| `RATE3` | Speed of the top-view clip. |
| `FLY1`, `R_PUSH`, `R_GLASS`, `R_LIFT` | Speed of clip 1 on the unit 8 journey, and of the three parts of the joined clip (the push-in, the pass through the glass, the lift to the plan). `T1`, `T2`, `WHITE_AT` and `PLAIN_AT` say where those parts start inside `stage12.mp4`. |
| `WALK_PX`, `W_RMAX` | Scroll distance per second of walkthrough footage (110; the whole walkthrough is about 95 s), and the fastest the footage plays while catching up with the scroll (4). |
| `RATE6` | Speed of the terrace glide (4.2 = about 1.2 s). |
| `SCROLL_PX` | Wheel distance for the whole pool clip (1500). |
| `SPOT` | Centre and size of the fire pit hover spot, as fractions of the rooftop picture. |
| `DEFAULT_LEVEL` | Level the card shows before anything is hovered (7). |
| `FLOOR_LEVEL`, `FLOOR_UNIT`, `FLOOR2_LEVEL`, `FLOOR2_UNIT` | The levels and units whose click opens the plan and the walkthrough (30 / 8 and 20 / 5). |
| `FLIGHT_R`, `F20_R` | Playback speed of every frame of the unit 8 flight (clip 1 then `stage30_k15`) and of the level 20 flight (`stage20`). Measured from how fast the picture really moves (`tools/motion_profile.py`, `tools/rate_table.py`) so the flights do not pause where clips join. |
| `COUNT`, `TOP`, `PITCH`, `X0`, `X1` | The hover grid laid over `building.webp`. Add `?grid` to the URL to see every band. |
| `TIERS` | Names, copy, sizes and bedrooms shown on the card for levels 6 to 32. |
| `REGIONS` | Hover areas and their names for the two top-view plans (plan pixels, 1670 x 942). |

**Test hooks (URL):** `?grid` shows the level bands, `?view=top` opens straight on the top view, `?at=0.5` freezes the rooftop flight at that point.

## Placeholders still to replace

- Headline copy under the Selvática logo, the card copy (`TIERS`), elevation, sizes, bedrooms and prices.
- The three figures bottom left: 37 levels, 432 units, 47 amenities. The card counts to /33, because the render shows 33 levels including the roof. These need to agree.
- `units.json` values (prices, areas, statuses, rental yield, layout type letters).
- Gym and Wellness Center have no photo yet (the Gym label is not clickable; the Wellness Center label was removed).
- Top-view area names come from the labelled amenity plans; their outlines were drawn by eye and may need nudging.
- Floor plan: level 30 unit 8 (new flight, big floor plan and full walkthrough with the rooms in the tour bar) and level 20 unit 5 (flight and walkthrough as before) open a plan; levels 1 to 5 share the same placeholder plan and units as the other levels.
- Floor plans, Available units and booking actions are not built yet (the side menu was removed). In the Purchase Command Center, **Submit an Offer** and **Get Personalized Proposal** do nothing yet, and the payment percentages, reservation amount, cash discount and mortgage defaults are placeholders.
- Clip 8 is 720p enlarged to 1920x1080; upscale it to 1080p for full sharpness. The walkthrough is deliberately 720p.
- The pool view (end of the scroll) is the last stop so far; more clips are to follow.

## View availability

On the front view, the **View Options (n)** button in the filter box lays a faint blueprint overlay over the unchanged photo and shows three blocks per floor: the three units on the city-view side of the plan (1208, 1207 and 1206 of a floor, left to right, as seen from that side), each in its own status colour (green available, yellow reserved, pink-red sold) and hidden when the unit does not match the filters. Hovering a block names the unit and its status. A **click on a floor holds it for one second** (front view and View Options view), so the pointer can cross other floors on its way to the side boxes. The count in the button still counts every matching unit, sea side included.

## The unit 8 flight (old version, no longer used)

`stage12.mp4` is four pieces joined end to end at 1.1x: the push to the facade close-up (A3), a push-in on one window, the pass through the glass into a living room (ending on the supplied interior image) and the lift out of that room to the furnished plan (`01`). A single facade-to-plan clip always came out as a fade, so each step has a real start and end frame. Known defect: in the push-in a hanging planter in front of the middle window slides about 250 px to the right in the first 1.5 s; fixing it needs a new push-in aimed at a window with no planter in front. The pieces and their job ids are in `walkthrough_720p/generation-report.txt`; the joined clip is `walkthrough_720p/Flight/Facade_to_plan_720p.mp4`.

## The level 20 flight (unit 5) and the level 30 flight (unit 8)

`stage20_k15.mp4` is the joined flight (built from four clips at 24 fps, 720p) with two of every three frames kept: the approved close-up (whole tower to the middle of the facade, 6 s), the pass through the glass into the living room (from the close-up's last frame to the same living-room image as unit 8, 6 s), and the lift to the unit 5 plan on white (5 s). The page plays it with a per-frame speed table (`F20_R`, resampled for the faster file; effect times in the code are in seconds of the original 17 s and are multiplied by `F20K`, 1.5). The flight and the way back each take about 3.3 s. The flight clips and the plan-to-entrance clip are Topaz 1080p upscales (`tools/build_stage20_hd.py`, `tools/build_walk20_e01hd.py`). The four source clips are in `walkthrough_720p/Level20_unit5/` (the joined file is `site/stage20.mp4`). Part 2 of the walkthrough (`walk20_2.mp4`, 33 s, built by `tools/build_walk20_part2.py`) holds the master bedroom clips `L20_8_...` to `L20_12_...`; three of its steps (kitchen back to the hallway, closet back to the two doors, bathroom back to the two doors) are the earlier clip played backwards, so they cost no extra video. These clips are 720p enlarged and not upscaled. The walkthrough (`walk20_1.mp4`, 30 s) joins `L20_4_...` (plan to the entrance hall, 720p enlarged to 1080p, idle first frames trimmed) with the Topaz 1080p upscales of `L20_5_...` (entrance to living room), `L20_6_...` (living room to dining and hallway) and `L20_7_...` (dining to kitchen); the first frame of each later clip is dropped (`tools/build_walk20.py`). The folder holds the 720p originals of those three. The walkthrough engine is shared with unit 8; each level has its own clip list and files.

**Level 30 (unit 8, 1080p).** The flight is clip 1 (`stage1.mp4`, whole tower to the top of the tower) followed by `stage30_k15.mp4`, built by `tools/build_flight30.py`: a bridge clip made for this (the top of the tower to a mid-height facade, start and end frames taken from clip 1 and from the glass pass), the glass pass (facade to the living room) and the lift to the big plan, all Topaz 1080p; the first frame of the glass pass and of the lift is dropped, the last 4 frames of the bridge are blended toward the glass pass, and two of every three frames are kept. The speed table (`FLIGHT_R`, clip 1 + 273 frames, about 3.9 s) is measured by the same script; the lift starts at 8.04 s in the file (`T2`), the background is white from 10.2 s (`WHITE_AT`) and plain from 10.4 s (`PLAIN_AT`). The Topaz upscales of some clips carry thin black padding (2 px left, 4 px right): the builders cut it off (this was the black line beside the details box on the plan screen) and decode with ffmpeg, not cv2, with an exact BT.709 conversion, because cv2 gave the white background a green tint. The walkthrough is `walk20b_1..3` (see above), built by `tools/build_walk20d.py`. The page keeps one config per level for the level 20 joined flight (`FC` in the page); `tools/apply_swap2.py` builds the page from `tools/page_template.html` (older `tools/apply_swap.py` is the first, superseded version).

## The apartment walkthrough (720p)

Made from the approved stills (`01`..`15`) with Higgsfield `cinematic_studio_video_v2`, 1280 x 720, start and end image per clip, no upscaling. Image `12` is the corrected bathroom frame. The flow on the page is

```text
01 > 02 > 03 > 04 > 05 > 06 > 07 > 08 > 09 > 10 > 11 > 10 > 12 > 10 > 13 > 02 > 01
```

Sixteen clips were generated (C01 to C10, C12, C14, C15, C17, C19, C20). The returns C11 and C13 are the outbound clips C10 and C12 played backwards (checked: it backs out along the same path and the endpoints are exact). The second bedroom and the shared bathroom (C15 to C18) are generated and kept in `walkthrough_720p/Selected clips`, but they are **left out of the flow for now**: to add them back, list them in `UNIQUE` and `TIMELINE` in `tools/build_walk.py` and rebuild. The page does not seek the video on every scroll tick (that stutters and jumps when you scroll fast). The scroll sets a target position and the footage plays towards it at a speed that follows the distance, never faster than `W_RMAX` (4x) and gentler at the very start; going back plays the `r` files. The files are fetched one after another into memory when the visitor looks at level 30, so playback never waits on the network. On the page, the clips sit one after another inside `walk1.mp4` to `walk3.mp4`, and the list of ranges (the `WALK` object near the top of the script) says where each clip starts and ends and which ones play backwards. `tools/build_walk.py` rebuilds those files and that list from the selected clips. `walkthrough_720p/generation-report.txt` lists every clip's endpoints, attempts, the attempt chosen and any open defects.

## Regenerating a clip

Clips were made with Higgsfield (`cinematic_studio_video_v2`, `std`, `sound off`, `speedramp linear`, 16:9, `cfg_scale` 0.85), always with a start frame **and** an end frame, chained from the real last frame of the previous clip. Previews at 720p; the approved clip is upscaled to 1080p (Topaz). Re-encode with:

```bash
ffmpeg -i in.mp4 -vf scale=1920:1080:flags=lanczos -an -c:v libx264 -preset slow -crf 22 \
  -g 6 -keyint_min 6 -sc_threshold 0 -pix_fmt yuv420p -movflags +faststart out.mp4
```

`tools/audit_clip.py CLIP START_STILL END_STILL OUT_PREFIX` checks start/end match, jumps and sharpness and writes a contact sheet; `tools/walk.py CLIP...` scores camera steadiness (lower is steadier); `tools/trace_plan.py` traced the unit outlines; `tools/edge_ratio.py` measures dark edges in a screen recording.

## Working together

**Always `git pull` before editing `index.html`.** It is one large file, and publishing from an old copy silently replaces newer work.
Do not force-push. If the remote has newer commits, fetch and merge.

## Deployment (GitHub Pages)

`.github/workflows/pages.yml` publishes the `site/` folder on every push to `main` (or by hand from the Actions tab). One-time setup in the repository: **Settings, Pages, Source: GitHub Actions**. A 25 second wait between upload and deploy avoids a known "artifact not found" failure.


## Tour, rooftop and card changes (latest)

- **Enter Virtual Tour:** on level 30 the plan flies into the living room (first clip, 1080p) and the tour stops there, matching the picture in the box; level 20 plays its front door clip and carries on into the living room.
- **Tour bar:** a click on a room takes the quickest route (`ROUTES` in the page: target, range from which the footage simply runs there, and a place to fade to otherwise); only scrolling plays the whole walk. In the master bedroom the bar offers **Complete View** (back to the main rooms), **Closet** and **Washroom** (`tb30_closet`, `tb30_wash`, `tb20_closet`, `tb20_wash` are frames from the walkthrough). **Back to Residence overview** fades to the first picture of the apartment, then the flight back to the plan runs.
- **Top view of the rooftop:** the back and floor toggle are green; a click on a floor option (Pool, Terrace, Gym, ...) opens a blurred slider with the option name as plain text and transparent arrows. All options use `area_pool.webp` / `area_terrace.webp` for now, three copies each, until the real pictures arrive (`AREA_IMG` and `slN` in the page).
- **Level card:** heading centred over the box, north arrow on the left, no legend, larger plan and +1 px texts, centred bigger Explore label at the bottom of the picture. Request Information, Rooftop and Amenities and the Purchase Command Center buttons are blue glass; sold is a muted pink-red; the Front / Left / Rear / Right switch is hidden. The Purchase Command Center page has no top bar, and its Back button is blue.
- `tools/patch_blue.py`, `patch_tour.py`, `patch_card.py`, `patch_pcc2.py`, `patch_roof.py` are the edit scripts for these changes (the page source is `tools/page_template.html`).

Rooftop: Terrace and Pool now scroll. The terrace click plays the camera down to the terrace, then scrolling (wheel, touch, arrow keys) walks forwards through the long clip (`stage14`) up to 7.0 s, just before the run in to the pool; scrolling back reverses. The pool click lowers half way, dissolves to the pool view (the last picture, facing the sea) and scrolling walks backwards through the clip up to 9.0 s (the run in close to the pool); scrolling the other way returns. Back eases the scroll to the start, then reverses the click's transition to the corner view. A "Scroll to explore" pill (`#spHint`) shows at the bottom centre on both. The stop points are `SPOT_END` in the page's script, the scroll speed `SPOT_PX`. `tools/apply_spot.py` is the patch.

Level 30 flight (unit 8): from the building view the camera pushes in to the top of the tower (clip 1, unchanged), keeps pushing straight in until the five floors just below the roof fill the frame (new bridge), goes through the window with the hanging planter into the living room (new glass pass starting from that close-up), then zooms out to the 3D plan. These three pieces plus the lift are joined in `site/stage30_k15.mp4` (`tools/build_flight30c.py <bridge> <glass>` builds it and its speed table; `tools/apply_flight2.py` patches the speed table, `FLIGHT_R`, into the page). The earlier version went down the facade after the top of the tower; that no longer happens.

Level 20 tour: pressing the virtual tour button no longer plays the front-door clips; the plan fades straight into the living room (the place those clips used to end). Back to overview fades straight from wherever the visitor is back to the plan, without stopping at the front door. If the walkthrough footage has not arrived yet the tour falls back to playing the clips as before. Level 30 is unchanged. `tools/apply_l20direct.py` is the patch.

The level 30 flight file is now `site/stage30_v2.mp4` (same content as the previous `stage30_k15.mp4` of the last update; the new name stops browsers and the Pages cache serving the old flight). `stage30_k15.mp4` in the folder is no longer used.

Level 20 kitchen, second view: the Kitchen button opens a bar with "Kitchen" and "Island View" (like the master bedroom's Closet and Washroom). Island View turns the camera 180 degrees at the kitchen island to look back over the living and dining area (`walk20_4.mp4`, clips K1 and K2 in `tools/manifest20.json`, built by `tools/build_walk20_kitchen.py`); scrolling on plays the turn backwards to the kitchen view and the walk continues. `tools/apply_kitchen2.py` is the page patch.

Room buttons in the tour (all rooms, both levels): the footage no longer creeps to a stop (it holds speed until it arrives), the fast-forward speed depends on the distance (6.5x for a short hop, up to 9x for a long one) and the page no longer forces a seek when a slow frame lets the picture drift a little. `tools/apply_dining.py` is the patch.

The project / company name and logo are no longer shown on the page: the logo over the popup's building picture and the "Selvatica Residences" lines above the popup form and above the plan title are gone, the site title is "Prime PropTech AI" and its description names no company. The Prime PropTech AI logo stays. `tools/apply_nologo.py` is the patch.

**Update (Residence 2005 tour start, room-click glide).** Enter Virtual Tour for Residence 2005 (20th floor, unit 5) plays `site/plan_living20.mp4` again: the plan flies into the living room (the building flight's lift, played backwards, built from `stage20_k15.mp4`), then the walkthrough carries on from the same picture. A room clicked while it plays is visited as soon as it ends. Room buttons no longer fast-forward faster than 3.5x (the decoder skipped frames above that, which showed as a short glitch): they start gently, speed up, and a way longer than 8 s of footage is covered by a short fade to a place 6 s before the room. Patch scripts: `tools/apply_intro20.py`, `apply_intro20b.py`, `apply_dining2.py`.

**Update (Submit an Offer).** The Submit an Offer button in the Purchase Command Center opens a popup in the same style as the Request Information form (blue theme, same building picture without a logo): the residence summary with its floor plan and asking price, the offer amount (starts at the asking price), Cash / Mortgage (starts on the option chosen in the command center), optional conditions, contact details and Submit Purchase Offer. Sending is not connected yet, as with the other form. Patch script: `tools/apply_offer.py`.

**Update (Residence 2005 tour in and out).** The plan → living room flight into the tour now plays about 1.5 s (it was 5 s; clip trimmed and played at 3x, `site/plan_living20.mp4`), and Back to the Residence overview flies out the same way, living room → plan (`site/living_plan20.mp4`, the same footage forwards), after a short fade to the living room if the visitor is elsewhere in the apartment. Patch script: `tools/apply_outro20.py`.

**Update (faster 2005 flight).** The flight into and out of the Residence 2005 tour now plays at 3x (W_INTRO_RATE in the page): about 1.5 s each way.

**Update (Residence 2005, new hallway frame).** The three Residence 2005 clips that start in the hallway were regenerated from the new hallway-facing frame (no pendant light or plant), so the hallway no longer changes when the kitchen, master bedroom or secondary bedroom clip starts: dining → kitchen (E04, in `walk20_1.mp4`), hallway → master bedroom (E06, first 6 s of `walk20_2.mp4`), hallway → secondary bedroom (E16, `walk20_3.mp4`). Same lengths and frame counts as before, so `tools/manifest20.json` is unchanged. Built by `tools/build_walk20e.py` (the join with the dining clip is blended over 5 frames). `tools/test_full_tour.js` is the smoothness check used before publishing (every room button in order, dropped frames, page errors; both levels).

**Update (pool icon clip, Social Area, level 30 lift).** Rooftop **Pool**: one clip, `site/pool_flight.mp4` (8 s from the corner view down to the pool side view, Topaz 1080p), plays at `RATE_PCLIP` (4x, about 2 s), then the scroll clip (`stage14`) takes over from its last picture; **Back** plays the same clip in reverse (`tools/apply_poolclip.py`). **Social Area** (menu box): `site/social.mp4` zooms in to the podium and over the garden onto the social terrace (`RATE_SOC` 1.8x, about 4 s); **Back to Building** plays `site/social_r.mp4` (the same clip reversed). A click on a unit in the card's floor plan now also starts its flight like Explore Residence. Level 30 lift without the box now uses `site/stage30_v3.mp4` (`stage30_v2.mp4` is kept but unused). The Social Area and Level 30 changes came from the second Claude session and were merged in by `tools/apply_social.py` and `tools/apply_social2.py`. `CLAUDE.md` holds the publishing lock between the two sessions. Analysis tools: `tools/test134.js` (per-frame log of a room click in the 3008 tour) and `tools/test136.js` (records what is painted while a room is clicked).

**Update (3008 tour, Living Room → Dining Room stop).** The end of a room-to-room glide used to drop from 3.5x to 1.3x within about a quarter of a second, hold 1.3x and then stop dead on the target frame, while the hidden reverse file was re-seeked at the same moment. The rate now eases out with a smoothstep from the cruise speed down to `W_FMIN` (0.7x) over the last `W_EASE` (1.7) seconds of video, and the hidden file is only parked `W_PARK_DELAY` (450 ms) after the picture has been still. Applies to every room click (`tools/apply_ease.py`). Could not be confirmed on a real GPU or Safari; the headless smoothness test (`tools/test_full_tour.js`, both levels) shows no long frames.

**Update (rooftop pool zoom-in, end glitch).** When the pool clip finished, the pool view faded in beneath it over 0.25 s (the page's own opacity transition on `#v8` applies when the inline one is empty) while the clip's last picture was already fading out over 0.5 s, so for about 0.3 s neither was opaque and the corner view showed through. The pool view now comes on at once (`transition: none`), two frames are given to paint it, and only then does the clip fade away (`tools/apply_poolfade.py`). Checked by comparing every painted frame with the corner view and the end frame (`test139`): the dip towards the corner view is gone.

**Update (demo login screen).** A full-screen sign-in overlay sits in front of the page: a looping muted video on the left (the YouTube video set in `LOGIN_YT`; `pool_flight.mp4` shows until YouTube is playing and stays if YouTube is blocked), the Prime Proptech AI sign-in panel on the right (stacked on phones). It is a demo only: no account is looked up; only the format is checked (a valid email address and a password of at least 8 characters), so empty or invalid entries show an inline message and do not open the page. `?nologin` skips it. Added by `tools/apply_login.py` (re-running it replaces the block; it is also in `tools/page_template.html`, so `make_standalone.py` keeps it). Real accounts (Supabase) are still to come.

**Update (first screen: level card on hover).** After the login the first screen shows only the wide building, the logo, the filter box and the menu box with Request Information. The level card on the right (and the level heading with its arrows above it) stays hidden until the visitor first hovers over the building, or picks a floor with the arrows or the Availability tab; after that it stays (`tools/apply_card_reveal.py`, class `nocard` on `#ui`).

**Update (new Social Area frame).** The Social Area clip (`site/social.mp4`, and `site/social_r.mp4` for Back) now ends on the new social-terrace frame (yellow climbing frames, rope dome, splash fountains, mosaic pools, red-slatted bench). The first half (whole tower zooming to the podium) is the unchanged Higgsfield clip A; the second half (podium, over the palms, onto the terrace) is a new Higgsfield `cinematic_studio_video_v2` clip B (start: podium close-up, end: the new frame), Topaz `prob-4` upscaled to 1080p, joined to clip A and retimed so the speed rises smoothly from the zoom into the flight (4.6 s, 111 frames, about 1.5 MB each; page code unchanged, `RATE_SOC` 1.8).

**Update (Social Area labels).** The Social Area end screen now has five labels with leader lines, same look as the rooftop labels: Relaxation Area, Pickleball Court, BBQ Area, Children's Playground, Children's Pool (waves icon). Positions come from the supplied mock-up (fractions of the picture: pill centre, leader start, dot) and are in `SLAB` in the page (`tools/apply_social_labels.py` is the patch). They fade in when the clip has finished and out on Back. They do nothing on click yet: the planned zoom into each area (a moderate digital zoom, then a fade into a still of that area) comes when the area pictures arrive.

**Update (Social Area: zoom into each area).** Clicking a Social Area label now digitally zooms the terrace in toward that spot (1.8x, the spot moves to the middle of the window, about 1.2 s), and part way through the area's own picture dissolves in over it (`site/soc_pool.webp`, `soc_play.webp`, `soc_bbq.webp`, `soc_pickle.webp`, `soc_relax.webp`, 1920x1080, loaded when the clip finishes). The Back button then reads "Back to Social Area" (Escape works too): the picture dissolves out and the terrace zooms back out, with the labels returning. `SOC_K` in the page is the zoom factor (kept moderate so the 1080p clip does not pixelate). `tools/apply_social_areas.py` is the patch (after `tools/apply_social_labels.py`).

**Update (personalized proposal pop-ups).** In the Purchase Command Center, **Get Personalized Proposal** now opens the proposal sheet (`#prmodal`): the Prime and Selvática logos over the building picture with "Your Personalized Proposal", then the residence name, Proposal ID (`SEL-<number>`), purchase price and price per m², floor plan, six features (bedrooms, bathrooms, interior area, terrace, level, view), what is included in the price, the four-step payment plan from the command centre's figures, and one centred **Download My Proposal** button. That button opens the small **Personalize Your Proposal** form (`#pdmodal`): full name, email, phone (all required, same checks style as the login) and an optional advisor name. Both are in the site's blue theme; Escape closes the form first, then the sheet. Generating the actual proposal file is still to come (a valid form shows a placeholder line). `tools/apply_proposal.py` is the patch.

**Update (top view: blue buttons instead of hover).** On the top view (Main floor / Top floor plans) the hover highlight and name tag are gone. Each area now has a blue button with an icon, a leader line and a dot, the same look as the rooftop corner view and the Social Area. Main floor: Pool, Terrace, Pilates Room, Gym, Yoga Rooms, Beauty Room, Wellness Center. Top floor: BBQ Area, Firepit, Pool, Solarium. They switch with the Main floor / Top floor switch. The buttons are clickable but do nothing yet (the old click-to-open photo slider for an area is disconnected until the action is decided). Positions are fractions of the plan picture in `XLAB` in the page; `tools/apply_plan_labels.py` is the patch.

**Update (top floor: zoom into Solarium, Pool and Firepit).** On the Top floor plan, the Solarium, Pool and Firepit buttons now do the same digital zoom as the Social Area: the plan zooms in toward the button's dot (`TOP_K` = 1.6x), then the area picture dissolves in (`site/top_solarium.webp`, `top_pool.webp`, `top_firepit.webp`, 1920x1080). The Back button (bottom left, "Back to Top Floor") or Escape dissolves the picture out and zooms back; the buttons, the Main floor / Top floor switch and "Back to Corner View" fade back in. The BBQ Area button and all Main floor buttons still do nothing (no pictures yet). The Solarium button now points at the spot marked on the plan (the top of the curved steps). `tools/apply_top_areas.py` is the patch (after `apply_plan_labels.py` and `apply_plan_labels2.py`).

**Update (rooftop animations faster).** The building to corner view flight now plays at `RATE = 3.8` (was 3.2, about 2.0 s to about 1.6 s), and the corner view to top view clip (and back) at `RATE3 = 3.6` (was `RATE * 0.75` = 2.4, about 2.4 s to about 1.6 s). `tools/apply_rooftop_speed.py` is the patch.

**Update (Right view / Left view).** Two small blue buttons sit at the bottom of the building view. Right view plays `site/right.mp4`: the camera moves round the building from the front to the right side (Higgsfield `cinematic_studio_video_v2`, 4 s, start image the front view, end image the supplied right view, Topaz 1080p, played at `RATE_VIEW` 1.15, about 3.5 s). The filter box, the level card, the menu box and the buttons fade out for the move and come back when it ends. Left view (only available on the right view) plays `site/right_r.mp4`, the same clip backwards, back to the front; it is greyed out on the front because there is no left view yet. On the right view the hover bands are off, Escape goes back to the front, and Availability, Rooftop, Social Area and Match first go back to the front and then do their job (`tools/apply_right_view.py`).

**Update (right view faster, Left view button).** The Right view / Left view move now plays at `RATE_VIEW` 1.6 (about 2.5 s, was 1.15 = about 3.5 s). Left view looks exactly like Right view on the front (not greyed out); it just does nothing until there is a left view clip (`tools/apply_right_view2.py`).

## Price list (units for sale)

`tools/apply_pricelist.py` rewrites `site/units.json` from the price list of 1 Dec 2026 and patches the page. The 37 listed units (levels 7 to 25; levels 33 and 34 are ignored for now) are the only units for sale: their total area and list price (area x USD per m2) come from the list, with the interior/exterior split in the ratio of the unit type. Every other unit of levels 1 to 32 is sold and shows no price; 18 placeholder units are reserved (shown with an estimated price). The two walkthrough units (2005, 3008) are sold but still open their tour; the command centre keeps indicative figures for its calculators. "View Options (n)" counts only units for sale that match the filters; the building overlay shows them in green (reserved in yellow, sold hidden).

`tools/apply_pricelist2.py` (run after the first): the two walkthrough units (2005 at 81 m2 / USD 4,900 per m2, 3008 at 110 m2 / USD 5,000 per m2) are for sale (green, with a price) although they are not on the list, so "View Options" is now 36. In the level card, a sold unit shows a starting price ("From USD ...", its area x the level rate) and the yield row, so the card keeps one height on every floor and the filter box beside it no longer resizes on fully sold floors; the unit table still shows no price for sold units.

`tools/apply_unit_columns.py`: the unit table of the level card now has the columns Unit, Level, Total Area, Price, Price per m² and Status (it was Unit, Beds, Interior, Exterior, Total Area, Price, Status). Sold units show "–" for both prices. The data is unchanged.

## Intro animation after the login

`tools/apply_intro.py` adds the intro made with session 2 for the public site (`site/intro.mp4`, about 4 s, 1916x1080): right after the visitor signs in, the clip starts close on the tower at dusk and pulls back while light runs up it into daylight, ending on exactly the first screen; the Selvatica logo shows over its first dark second. Then the filter box, the menu box, the PRIME logo and the Left / Right view buttons glide in; the level card on the right still appears only when the building is hovered. The clip is fetched while the login screen is up. Skip it with a click, Escape, Enter, Space or the mouse wheel. `?nologin` skips the intro too (for testing; `?nologin&intro=1` plays it), `?nointro` skips it, and reduced-motion settings skip it.

**Brochure** (`tools/apply_brochure.py`): the menu box's Wellness button is now Brochure. It opens a pop-up card (centred over the
page, which is only blurred a little behind it, not darkened) that previews the
project brochure (40 pages, rendered from BrochureSelvática.pdf to `site/brochure/p01.webp` … `p40.webp`, 960 × 1280, about
3.4 MB in all, loaded page by page): the cover alone, then the spreads 2–3 … 38–39, then the back cover; single pages on a
portrait window. Arrows, the arrow keys, a click on a page or a swipe turn the pages; Escape, the X or a click outside closes it.
The Download PDF button is shown and clickable but does nothing yet (the PDF itself is not published).
`window.openBrochure()` opens it; the public page's Download Brochure button uses that.
