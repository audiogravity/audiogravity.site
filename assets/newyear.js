// New Year on the landing, from 1 to 7 January every year, by the visitor's own clock: above the
// phone the year that begins in fine gold, its 0 a mirror ball on a thread, and the wish under it;
// fireworks on either side, drawn as trails of light; notes of music in gold and silver falling
// beside the phone, mirror balls hung from the panel's top, gold dust in the corners and stars of
// light that come and go. The year again at the end of the buttons on a small screen and on the
// footer's edge, and fireworks in the tab's title. Gold, silver and light: no figure and no cartoon,
// a sober dress (the owner's choice, 2026-12-30). The digits, the balls and the notes are pictures
// rendered once, in assets/newyear/; the fireworks and the stars are drawn here.
//
// None of these files is fetched on another day, nor are the pictures. The theme script in
// index.html's <head> decides — the date, or ?newyear in the address to preview it — sets
// html.newyear, and opens the page dark unless the visitor chose a theme with the button. The
// loader at the end of <body> then asks for the sheets, and for the scripts once the sheets are in,
// so that nothing is ever drawn unstyled.
//
// Everything built here is decoration: hidden from assistive technology, deaf to the pointer, and
// laid over the page or behind the phone rather than into the text, so that the page reads and works
// as on any day. Three things are changed rather than built, the track in the strip, the title and
// the news in the announce bar, and those are read as they show. One thing is built to be used, a
// real button named and reached like any other: the strip's play button.
(function () {
    var PICTURES = 'assets/newyear/';

    var page = agDays.parts();
    if (!document.documentElement.classList.contains('newyear') || !page) return;

    /**
     * Lays a piece of the decoration at the end of an element of the page, hidden from assistive
     * technology (days.js, lay): lay(element, classes, inner).
     */
    var lay = agDays.lay.bind(null, 'ny');

    // The year that begins: in January this one, in any other month, for a preview, the next.
    var opened = new Date();
    var YEAR = String(opened.getFullYear() + (opened.getMonth() === 0 ? 0 : 1));

    // Its ten digits, 0.webp to 9.webp, all 208px tall: each one's width, so that the year keeps its
    // place while they load, and where light catches it when it comes last, in % of its picture.
    var DIGITS = [[208, 79, 21], [84, 77, 9], [148, 73, 16], [135, 72, 14], [147, 67, 9],
        [142, 81, 9], [143, 73, 9], [145, 87, 9], [131, 72, 14], [143, 76, 16]];

    /**
     * One of the day's pictures.
     *
     * @param {string} name - Its file name, without its extension.
     * @param {number} width - Its width in px, and
     * @param {number} height - its height: its shape is known before it is there.
     * @returns {string} The image's markup.
     */
    function picture(name, width, height) {
        return '<img src="' + PICTURES + name + '.webp" width="' + width + '" height="' + height + '" alt="" decoding="async">';
    }

    /**
     * A mirror ball, silver or gold.
     *
     * @param {string} metal - 'silver' or 'gold'.
     * @returns {string} The image's markup.
     */
    function ball(metal) {
        return picture('ball-' + metal, 217, 264);
    }

    /**
     * A star of light that comes and goes.
     *
     * @param {string} place - Where it shines (newyear.css).
     * @param {string} [style] - Where, when the script knows better than the sheet.
     * @returns {string} The star's markup.
     */
    function star(place, style) {
        return '<svg class="ny-star ' + place + '" viewBox="-20 -20 40 40"' + (style ? ' style="' + style + '"' : '')
            + '><use href="#ny-star" /></svg>';
    }

    /**
     * The year in gold. Its second digit, the 0 of this century, is a silver mirror ball on its
     * thread; any other digit there would be a digit like the rest.
     *
     * @param {string} place - Where it stands, and its size (newyear.css).
     * @returns {string} The year's markup.
     */
    function year(place) {
        return '<div class="ny-year ' + place + '">' + YEAR.split('').map(function (digit, i, all) {
            if (i === 1 && digit === '0') {
                return '<span class="ny-zero"><i class="ny-thread"></i>' + ball('silver') + star('ny-s-ball') + star('ny-s-edge') + '</span>';
            }
            var shape = DIGITS[digit];
            return '<span class="ny-digit">' + picture(digit, shape[0], 208)
                + (i === 0 ? star('ny-s-first') : '')
                + (i === all.length - 1 ? star('ny-s-last', 'left:' + shape[1] + '%;top:' + shape[2] + '%') : '') + '</span>';
        }).join('') + '</div>';
    }

    /**
     * Numbers between 0 and 1 that look drawn at random and are the same at every visit: the
     * fireworks a visitor sees are the ones that were looked at.
     *
     * @param {number} seed - Which sequence.
     * @returns {function(): number} What gives the next one.
     */
    function dice(seed) {
        return function () {
            seed = seed * 16807 % 2147483647;
            return (seed - 1) / 2147483646;
        };
    }

    /**
     * One shell of a firework, in a frame -50..50 around its heart: trails of light that start as
     * nothing, thicken to their tip and bend down as they fall, as long and as short as those of a
     * ball of sparks seen from the ground.
     *
     * @param {number} seed - Which one.
     * @param {number} count - How many trails.
     * @param {number} from - How far from the heart they start.
     * @param {number} to - How far the longest end.
     * @param {number} wide - How wide a tip is.
     * @param {number} fall - How far the longest have fallen.
     * @returns {{trails: string, tips: string}} The trails, and a point of light past most of their
     *     tips, each as one path's data.
     */
    function shell(seed, count, from, to, wide, fall) {
        var roll = dice(seed);
        var at = function (x, y) {
            return Math.round(x * 100) / 100 + ' ' + Math.round(y * 100) / 100;
        };
        var trails = '';
        var tips = '';
        for (var i = 0; i < count; i++) {
            var angle = (i + (roll() - .5) * .9) / count * 2 * Math.PI;
            var cos = Math.cos(angle);
            var sin = Math.sin(angle);
            var end = to * (.36 + .64 * Math.sqrt(1 - Math.pow(roll(), 1.7)));
            var start = from * (.7 + .6 * roll());
            var drop = fall * Math.pow(end / to, 2);
            var half = wide * (.6 + .4 * roll()) / 2;
            // Its start, the point it bends by, its tip; and a step across it at the tip.
            var x = cos * end;
            var y = sin * end + drop;
            var bendX = cos * (start + end) / 2;
            var bendY = sin * (start + end) / 2 + drop * .22;
            var length = Math.sqrt(Math.pow(x - bendX, 2) + Math.pow(y - bendY, 2));
            var acrossX = (bendY - y) / length * half;
            var acrossY = (x - bendX) / length * half;
            var foot = at(cos * start, sin * start);
            trails += 'M' + foot + 'Q' + at(bendX + acrossX / 2, bendY + acrossY / 2) + ' ' + at(x + acrossX, y + acrossY)
                + 'A' + at(half, half) + ' 0 0 0 ' + at(x - acrossX, y - acrossY)
                + 'Q' + at(bendX - acrossX / 2, bendY - acrossY / 2) + ' ' + foot + 'Z';
            if (roll() < .75) tips += 'M' + at(x * (1.02 + roll() * .12), y * (1.02 + roll() * .12) + 1) + 'h0';
        }
        return { trails: trails, tips: tips };
    }

    /**
     * A firework, defined once and drawn wherever it opens: its heart, a wide shell and a small one.
     *
     * @param {string} id - Its name.
     * @param {number} seed - Which one.
     * @param {string} metal - The wide shell's light, 'gold' or 'silver'.
     * @param {string} heart - The small one's.
     * @param {number} fall - How far its longest trails have fallen.
     * @returns {string} The firework's definition, in a frame -50..50.
     */
    function firework(id, seed, metal, heart, fall) {
        var wide = shell(seed, 80, 10, 47, .95, fall);
        var small = shell(seed + 7, 44, 5, 28, .7, fall * .4);
        return '<g id="' + id + '"><circle r="24" fill="url(#ny-heart)" />'
            + '<path d="' + wide.trails + '" fill="url(#ny-' + metal + ')" />'
            + '<path d="' + small.trails + '" fill="url(#ny-' + heart + ')" />'
            + '<path class="ny-tips" d="' + wide.tips + '" style="stroke:var(--ny-' + metal + '-tip)" /></g>';
    }

    /**
     * The light along a firework's trails: warm by its heart, then the metal's, brightest at the tips.
     *
     * @param {string} metal - 'gold' or 'silver': its colours are the sheet's, each theme its own.
     * @returns {string} The gradient's definition.
     */
    function light(metal) {
        return '<radialGradient id="ny-' + metal + '" gradientUnits="userSpaceOnUse" cx="0" cy="0" r="50">'
            + '<stop offset=".1" style="stop-color:var(--ny-warm);stop-opacity:.75" />'
            + '<stop offset=".34" style="stop-color:var(--ny-' + metal + ');stop-opacity:.6" />'
            + '<stop offset=".62" style="stop-color:var(--ny-' + metal + ');stop-opacity:.95" />'
            + '<stop offset="1" style="stop-color:var(--ny-' + metal + '-tip)" /></radialGradient>';
    }

    /**
     * A firework opening somewhere.
     *
     * @param {string} which - Its name, 'a', 'b' or 'c'.
     * @param {string} place - Where it opens, and when (newyear.css).
     * @returns {string} Its markup.
     */
    function burst(which, place) {
        return '<svg class="ny-burst ' + place + '" viewBox="-50 -50 100 100"><use href="#ny-fire-' + which + '" /></svg>';
    }

    /**
     * The fireworks of one side of the phone: six in all, one to the left then one to the right.
     *
     * @param {number} side - 0 for the left, 1 for the right.
     * @returns {string} Their markup.
     */
    function fireworks(side) {
        return '<div class="ny-side ' + (side ? 'ny-right' : 'ny-left') + '">' + ['a', 'b', 'c', 'a', 'b', 'c'].map(function (which, i) {
            return i % 2 === side ? burst(which, 'ny-b' + (i + 1)) : '';
        }).join('') + '</div>';
    }

    /**
     * A mirror ball on its thread, hung from the top of the box it is laid in.
     *
     * @param {string} metal - 'silver' or 'gold'.
     * @param {string} place - Where it hangs and how it swings (newyear.css).
     * @param {string} [style] - Its thread's length and its own delay, for those down the page.
     * @returns {string} The ball's markup.
     */
    function hang(metal, place, style) {
        return '<div class="ny-hang ' + place + '"' + (style ? ' style="' + style + '"' : '') + '><i class="ny-thread"></i>' + ball(metal) + '</div>';
    }

    /**
     * The notes that fall down one box: a tile the stylesheet repeats across it and moves down, two
     * of them where there is room for depth. Pieces that move by the plane, not one per note.
     *
     * @param {...string} planes - 'far', 'near', back to front.
     * @returns {string} The planes' markup.
     */
    function fall() {
        return [].map.call(arguments, function (plane) {
            return '<div class="ny-plane ny-' + plane + '"></div>';
        }).join('');
    }

    // Shapes drawn more than once, defined once (the same reasoning as the page's icon sprite).
    document.body.insertAdjacentHTML('beforeend', '<svg class="ny-decor" aria-hidden="true"'
        + ' style="position:absolute;width:0;height:0;overflow:hidden"><defs>' + light('gold') + light('silver')
        + '<radialGradient id="ny-heart"><stop offset="0" style="stop-color:var(--ny-core);stop-opacity:var(--ny-heart-core)" />'
        + '<stop offset=".1" style="stop-color:var(--ny-warm);stop-opacity:var(--ny-heart-near)" />'
        + '<stop offset=".34" style="stop-color:var(--ny-warm);stop-opacity:var(--ny-heart-far)" />'
        + '<stop offset="1" style="stop-color:var(--ny-warm);stop-opacity:0" /></radialGradient>'
        + firework('ny-fire-a', 11, 'gold', 'gold', 7) + firework('ny-fire-b', 71, 'gold', 'silver', 4) + firework('ny-fire-c', 131, 'silver', 'gold', 5)
        + '<g id="ny-star"><circle r="9" fill="url(#ny-heart)" /><g class="ny-rays"><path d="M0-19Q.7-.7 19 0Q.7.7 0 19Q-.7.7-19 0Q-.7-.7 0-19Z" />'
        + '<path transform="rotate(45) scale(.42)" d="M0-19Q1-1 19 0Q1 1 0 19Q-1 1-19 0Q-1-1 0-19Z" /></g></g></defs></svg>');

    // The first screen, behind the phone, which stays clear. Laid in the phone, so that they keep to
    // it whatever the panel's height: the fireworks on either side, the year and the wish above.
    lay(page.phone, 'ny-behind', fireworks(0) + fireworks(1)
        + '<div class="ny-above">' + year('ny-year-top') + '<div class="ny-words">Happy New Year</div></div>');
    // Laid in the panel: the notes in a strip on either side of the phone — behind it they would not
    // be seen, above it they would cross the year — and the balls; and the dust at its foot.
    lay(page.panel, 'ny-sky ny-sky-panel', '<div class="ny-fall ny-fall-l">' + fall('far', 'near') + '</div>'
        + '<div class="ny-fall ny-fall-r">' + fall('far', 'near') + '</div>'
        + hang('silver', 'ny-h3') + hang('gold', 'ny-h1') + hang('silver', 'ny-h2'));
    lay(page.panel, 'ny-floor', '<div class="ny-ground"><div class="ny-dust ny-dust-l"></div><div class="ny-dust ny-dust-r"></div>'
        + ['a', 'b', 'c', 'd', 'e', 'f'].map(function (at) { return star('ny-s-' + at); }).join('') + '</div>');
    lay(page.hero, 'ny-corner', '<div class="ny-dust"></div>' + star('ny-s-g') + star('ny-s-h'));
    // On a small screen the panel comes after the first one: the year stands by the buttons.
    lay(page.buttons, 'ny-patch', burst('a', 'ny-b-patch') + year('ny-year-patch'));

    // The tab says it too. Not the site's icon, which a browser may keep well past the day.
    document.title = String.fromCodePoint(0x1F386) + ' ' + document.title;

    // Down the page, every section but the figures that close "End the jitter" (one band with it, no
    // edge of their own): the notes falling in the margins beside its text, in one of them a mirror
    // ball hung from the section's top, gold then silver, and in the other, at its foot, dust and a
    // star; the other way round from one section to the next. A phone has no margins: its ball hangs
    // in the band above the section's label. Each starts its swing at its own point, so that no two
    // along the page move as one. The threads' lengths, in px, in turn.
    var THREADS = [70, 120, 90, 150, 60];
    page.sections.forEach(function (section, i) {
        var side = i % 2;
        var metal = side ? 'silver' : 'gold';
        var start = 'animation-delay:' + (-1.3 * (i + 1)).toFixed(1) + 's';
        var margins = [fall('near'), fall('near')];
        margins[side] += hang(metal, 'ny-mhang', '--ny-thread:' + THREADS[i % THREADS.length] + 'px;' + start);
        margins[1 - side] += '<div class="ny-dust ny-dust-m"></div>' + star('ny-s-m', start);
        lay(section, 'ny-sky ny-sky-margin ny-margin-l', margins[0]);
        lay(section, 'ny-sky ny-sky-margin ny-margin-r', margins[1]);
        lay(section, 'ny-sky ny-sky-band', hang(metal, 'ny-bhang ny-band-' + side, start));
    });

    // The year once more, standing on the footer's top edge in the room the last section leaves above
    // it, fireworks rising behind.
    if (page.footer) {
        lay(page.footer, 'ny-foot', '<div class="ny-horizon">' + burst('a', 'ny-b-foot') + burst('c', 'ny-b-foot2') + '</div>' + year('ny-year-foot'));
    }

    // Nothing moves in a part of the page scrolled out of sight: the hero, a section, the footer
    // (days.js, rest).
    agDays.rest('ny', page.all);

    // The strip that shows a track playing plays The Blue Danube those days, the waltz Vienna opens
    // the year with, and a button in it plays an excerpt of it (days.js, strip): Carlos Kleiber and
    // the Wiener Philharmoniker, at the New Year's Concert of 1989. 9:44 in all, the waltz's length:
    // 4:52 played, 4:52 left, the bar 50% full. Without its article, which took the title to a second
    // line on a 360px phone, where the usual title takes one (measured in Chromium, 2026-12-30). The
    // excerpt is Apple's 30 s preview of the waltz (ffprobe on its file: AAC, 44,100 Hz, 269,690 b/s,
    // 30.0 s).
    agDays.strip({
        cover: 'assets/pics/cover-blue-danube.webp',
        alt: 'Cover of the New Year\'s Concert 1989, with the Blue Danube, by Carlos Kleiber',
        title: 'Blue Danube',
        artist: 'J. Strauss — C. Kleiber',
        played: '4:52',
        left: '4:52',
        fill: '50%',
        excerpt: 'assets/audio/blue-danube.m4a',
        heard: ['AAC', '44.1kHz', '270kbps', 'AAC']
    });

    // The wish, in the announce bar, in turn with the release's sentence (index.html): a press leads
    // to the strip, which has the waltz to play.
    var playing = document.querySelector('.np-strip');
    if (playing && window.agAnnounce) {
        playing.id = 'now-playing';
        window.agAnnounce({
            badge: YEAR,
            sentence: 'Happy New Year! Vienna opens it with The Blue Danube: press play',
            short: 'Happy New Year! Press play',
            href: '#now-playing'
        });
    }
})();
