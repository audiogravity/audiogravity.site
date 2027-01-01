# Audiogravi<sup>ty</sup> — Test Report

Generated: **2027-01-01 17:56 UTC**

## Summary

| | Tests | Passed | Failed | Skipped | Duration |
|---|---:|---:|---:|---:|---:|
| **core** PASS | 13025 | 13025 | 0 | 0 | 713.2s |
| **ui** PASS | 6140 | 6140 | 0 | 0 | 64.8s |
| **Total** PASS | **19165** | **19165** | **0** | **0** | **778.0s** |

## Detail

### core

Counted in the summary, not listed test by test: this repository is private.

### ui

**js/anti-zoom.test.js**

  - [+] mobile anti-zoom contract > sets no font-size inline on a text field anywhere in js/ (0.02s)
  - [+] mobile anti-zoom contract > gates the anti-zoom rule on the pointer, not on a width breakpoint
  - [+] mobile anti-zoom contract > keeps the anti-zoom selector specific enough to win against component overrides
  - [+] mobile anti-zoom contract > gives text areas the weight of text fields
  - [+] field size tracks its label on touch > draws the field at the label step rather than leaving it at 16px
  - [+] field size tracks its label on touch > declares one ratio, for the one label step there is
  - [+] field size tracks its label on touch > leaves dropdowns out of the anti-zoom rule entirely
  - [+] field size tracks its label on touch > never lets the drawn size reach the 16px the declaration claims
  - [+] the sign-in page keeps its own field ratio > draws its field at its own label step, not at the app’s
  - [+] the sign-in page keeps its own field ratio > keeps the selector specific enough to beat the one in base.css
  - [+] the sign-in page keeps its own field ratio > gates it on the pointer, like the rule it overrides

**js/api-docs.test.js**

  - [+] apiDocsUrl > offers nothing when the core does not serve the reference
  - [+] apiDocsUrl > points at the path the core reports, under this core's base
  - [+] apiDocsUrl > asks the entry point, not the reference itself, and does not retry
  - [+] apiDocsUrl > costs one request however many callers ask
  - [+] apiDocsUrl > reports no reference when the core cannot be reached
  - [+] apiDocsUrl > does not remember a failure
  - [+] docsUrlFrom > reads the reference out of an answer already in hand
  - [+] docsUrlFrom > answers null for a core that serves none
  - [+] docsUrlFrom > answers null rather than throwing on nothing at all
  - [+] openApiDocs > does nothing without a URL
  - [+] openApiDocs > uses the application modal when the page has one
  - [+] openApiDocs > falls back to a tab when it does not

**js/api-licence-refusal.test.js**

  - [+] a refusal for want of Pro > asks for the licence again: Full license required. Activate your trial or purchase a license. (0.02s)
  - [+] a refusal for want of Pro > asks for the licence again: This license ended on 2026-10-01. Renew it to use this feature.
  - [+] a refusal for want of Pro > asks for the licence again: This license has ended. Renew it to use this feature.
  - [+] a refusal for want of Pro > leaves the licence alone for a 403 "Guests are not allowed to modify this resource"
  - [+] a refusal for want of Pro > leaves the licence alone for a 403 "Administrator access required"
  - [+] a refusal for want of Pro > leaves the licence alone for a 503 "License service not initialised."
  - [+] a refusal for want of Pro > leaves it alone when the core answers

**js/api-session.test.js**

  - [+] requests carrying the session > apiCall goes through the session
  - [+] requests carrying the session > apiUpload goes through the session

**js/appearance.test.js**

  - [+] the setting of a device > is Automatic on a device that never chose
  - [+] the setting of a device > is the stored choice
  - [+] the setting of a device > is, before any new choice, the position of the old switch
  - [+] the setting of a device > is the new choice over the old switch
  - [+] the setting of a device > ignores a value it does not know
  - [+] the setting of a device > is read through MemoryCache when the application provides one
  - [+] the palette of a setting > is the device's under Automatic
  - [+] the palette of a setting > holds under Light and Dark, whatever the device does
  - [+] the palette of a setting > is light where the browser cannot tell the device's
  - [+] setAppearance > stores the choice the way theme-boot.js reads it back
  - [+] setAppearance > applies the device's palette under Automatic
  - [+] setAppearance > takes anything it does not know for Automatic
  - [+] setAppearance > announces the palette to a control that shows it
  - [+] setDarkMode > stamps both elements, since the tokens and the theme rules read different ones
  - [+] setDarkMode > is a choice of Light or Dark, which leaves Automatic
  - [+] setDarkMode > goes through MemoryCache when the application provides one
  - [+] setDarkMode > leaves the chrome to the application when the application is there
  - [+] setDarkMode > paints it through theme-boot when nothing else can, with the theme in force
  - [+] setDarkMode > switches even with neither the event nor the hook
  - [+] setDarkMode > returns what it applied, so a caller can hold its own state
  - [+] the start of a page > puts the appearance on both elements, then follows the device
  - [+] the start of a page > takes off a palette the page was stamped with, when the setting says otherwise
  - [+] the start of a page > is how both pages start — the application and the sign-in page
  - [+] following the device > repaints when the device changes, under Automatic
  - [+] following the device > holds a palette that was chosen
  - [+] following the device > listens once, however often it is asked
  - [+] following the device > does nothing where the browser cannot report the device's appearance

**js/auth-init.test.js**

  - [+] initAuth — corrupted localStorage (JSON.parse regression) > returns false without throwing when jwt_user is malformed JSON (0.02s)
  - [+] initAuth — corrupted localStorage (JSON.parse regression) > clears auth state when jwt_user is invalid JSON
  - [+] initAuth — corrupted localStorage (JSON.parse regression) > returns true for a valid unexpired token
  - [+] initAuth — corrupted localStorage (JSON.parse regression) > does not authenticate with an expired token
  - [+] clearAuth > removes all auth keys from localStorage
  - [+] replaceToken > swaps the token in the storage that holds the session, and keeps the rest
  - [+] endSession > clears the session the core no longer accepts
  - [+] endSession — only for the token this device still keeps > keeps the session when the refused token was replaced meanwhile
  - [+] endSession — only for the token this device still keeps > takes up the token another tab put in place, and says so
  - [+] endSession — only for the token this device still keeps > ends it when the refused token is the one kept
  - [+] replaceToken — announced > tells the streams to reconnect with the new token
  - [+] fetchInSession > ends the session the core refused
  - [+] fetchInSession > keeps it when the refused token had been replaced
  - [+] fetchInSession > keeps it on a 401 that is not about the session
  - [+] checkSessionAfterStreamFailure > asks the core once, with the session, and ends a session it refuses
  - [+] checkSessionAfterStreamFailure > keeps a session the core still accepts
  - [+] checkSessionAfterStreamFailure > keeps it, and does not throw, when the box is out of reach
  - [+] checkSessionAfterStreamFailure > ends a session past its expiry at once, without asking
  - [+] checkSessionAfterStreamFailure > asks nothing without a session
  - [+] checkSessionAfterStreamFailure > asks once for every stream that fails together, then not again for 30 s once accepted
  - [+] checkSessionAfterStreamFailure > a check the core did not answer holds nothing off: the next failure asks, and ends a refused session
  - [+] two accounts in one browser > a guest tab whose session ended does not take up the admin signed in since
  - [+] two accounts in one browser > a persistent tab does not take up another account signed in since in the shared storage
  - [+] two accounts in one browser > a replaced token is written only where this tab keeps its session
  - [+] two accounts in one browser > and not over another account signed in since in the shared storage
  - [+] two accounts in one browser > the same account signed in again elsewhere is taken up with its new role

**js/auth.test.js**

  - [+] Auth state checkers > isAuthenticated > returns false when not authenticated
  - [+] Auth state checkers > isAuthenticated > returns true when authenticated with valid token
  - [+] Auth state checkers > isAuthenticated > returns false when token is expired (0.01s)
  - [+] Auth state checkers > isAuthenticated > returns false when no token
  - [+] Auth state checkers > getCurrentUser > returns null when not authenticated
  - [+] Auth state checkers > getCurrentUser > returns user when authenticated
  - [+] Auth state checkers > isAdmin > returns false when not authenticated
  - [+] Auth state checkers > isAdmin > returns true for admin role
  - [+] Auth state checkers > isAdmin > returns false for user role
  - [+] Auth state checkers > isGuest > returns false when not authenticated
  - [+] Auth state checkers > isGuest > returns true for guest role
  - [+] Auth state checkers > isGuest > returns false for admin role
  - [+] Auth state checkers > getAuthToken > returns null when not authenticated
  - [+] Auth state checkers > getAuthToken > returns token when authenticated
  - [+] login() — the shape of a failure, which every sign-in message depends on > refused password: 401 with the core's detail
  - [+] login() — the shape of a failure, which every sign-in message depends on > core stopped behind server.py: 502 with an HTML body, detail null
  - [+] login() — the shape of a failure, which every sign-in message depends on > core crashed: Starlette's plain-text 500, detail null, not a network error
  - [+] login() — the shape of a failure, which every sign-in message depends on > a field the core refused: 422 array joined into one line, kept raw underneath
  - [+] login() — the shape of a failure, which every sign-in message depends on > nothing answered: tagged, no status
  - [+] back where the session was lost, once signed in > goes to /#systemd → /#systemd
  - [+] back where the session was lost, once signed in > goes to / → /
  - [+] back where the session was lost, once signed in > goes to /index.html#services → /#services
  - [+] back where the session was lost, once signed in > goes to /index.html → /
  - [+] back where the session was lost, once signed in > goes to /login.html → /
  - [+] back where the session was lost, once signed in > goes to /login.html#x → /
  - [+] back where the session was lost, once signed in > goes to /?a=1#config → /?a=1#config
  - [+] back where the session was lost, once signed in > follows nothing outside this box: another host
  - [+] back where the session was lost, once signed in > follows nothing outside this box: another host, backslashed
  - [+] back where the session was lost, once signed in > follows nothing outside this box: another host, behind a tab the parser drops
  - [+] back where the session was lost, once signed in > follows nothing outside this box: another host, behind a line break the parser drops
  - [+] back where the session was lost, once signed in > follows nothing outside this box: a scheme
  - [+] back where the session was lost, once signed in > follows nothing outside this box: a relative path
  - [+] back where the session was lost, once signed in > follows nothing outside this box: nothing saved
  - [+] back where the session was lost, once signed in > follows nothing outside this box: not a string
  - [+] back where the session was lost, once signed in > reads it where it is written, and forgets it
  - [+] back where the session was lost, once signed in > survives a session that expired — dropped by initAuth() on the sign-in page
  - [+] back where the session was lost, once signed in > is forgotten by a sign-out, which leaves on purpose
  - [+] back where the session was lost, once signed in > is taken by a sign-in page that finds the reader signed in already
  - [+] the tab an address may open > admin for a admin: true
  - [+] the tab an address may open > admin for a guest: false
  - [+] the tab an address may open > systemd for a guest: true
  - [+] the tab an address may open > systemd for a admin: true
  - [+] the tab an address may open > nowhere for a admin: false
  - [+] the tab an address may open > sends a reader who lost the admin role off the Admin tab

**js/badge-frame.test.js**

  - [+] a badge that is not a button > has no frame
  - [+] a badge that is not a button > takes the tint of its variant, the neutral one without
  - [+] a badge you can press > is a <button> or carries .clickable, so it keeps its frame (0.04s)
  - [+] a tag of any family > draws no frame, whatever rule draws it (1.02s)
  - [+] a tag of any family > keeps a box of its own where its frame used to draw one
  - [+] a tag of any family > draws the network test's verdict as a state tag: a tint, and the word in its colour
  - [+] a tag of any family > keeps one only when it is pressed — read in the templates (0.07s)
  - [+] a badge in a tab title > takes the look of its kind: the title gives it a shape, no colour
  - [+] a badge that can be pressed > keeps the frame of its variant — Set pwd and Restart required are buttons
  - [+] a pulse > fades no word of a badge: a tag's tint breathes, or a button's frame
  - [+] a pulse > stops on a filled badge, whose frame is the colour of its fill
  - [+] a pulse > moves no opacity on a badge or a tag, in any family (0.06s)

**js/button-sizes.test.js**

  - [+] the compact buttons > take their one height from a single token of the theme
  - [+] the compact buttons > share one box, declared once in components/compact-box.css: height, padding, 11px type at 600, letter spacing, line height, corners
  - [+] the compact buttons > keep their label on one line: the height is fixed, a second line ran out of the frame at 320 and 360px
  - [+] the compact buttons > leave the pressable badges out of a title's tag shape, which would undo their box
  - [+] the compact buttons > leave no place its own box for a pressable badge — the list by place missed four
  - [+] the compact buttons > — the tiles' buttons — are in that rule, and restate none of it
  - [+] the compact buttons > — the panels' compact buttons — are in that rule, and restate none of it
  - [+] the compact buttons > — the .action-btn compact buttons — are in that rule, and restate none of it
  - [+] the compact buttons > — the filters — are in that rule, and restate none of it
  - [+] the compact buttons > — a badge that can be pressed, wherever it sits — REFRESH, CONFIG, NEW USER, Set pwd, Restart required, ENABLED, a user card's Enabled — are in that rule, and restate none of it
  - [+] the compact buttons > — Library › Browse's pills — are in that rule, and restate none of it
  - [+] the compact buttons > — Library › Search's sources — are in that rule, and restate none of it
  - [+] the compact buttons > — Library › Radio's views, and its form's Cancel and Save — are in that rule, and restate none of it
  - [+] the compact buttons > — Library › Radio's + Add custom station — are in that rule, and restate none of it
  - [+] the compact buttons > — the queue's Refresh and Clear — are in that rule, and restate none of it
  - [+] the compact buttons > — System's RUNNING / STOPPED of the events — are in that rule, and restate none of it
  - [+] the compact buttons > — the log's refresh and Live — are in that rule, and restate none of it
  - [+] the chosen one of a row of selectors > is filled with the text colour, in one rule for every row — the filters showed it in light grey
  - [+] the chosen one of a row of selectors > keeps its label light under the mouse: a family's :hover would darken it into the fill
  - [+] the chosen one of a row of selectors > — .filter-btn.active — is in that rule, at rest and under the mouse, and no rule of its family paints it again
  - [+] the chosen one of a row of selectors > — .lib-pill.on — is in that rule, at rest and under the mouse, and no rule of its family paints it again
  - [+] the chosen one of a row of selectors > — .lib-src-badge.active — is in that rule, at rest and under the mouse, and no rule of its family paints it again
  - [+] the chosen one of a row of selectors > — .lib-radio-tab.on — is in that rule, at rest and under the mouse, and no rule of its family paints it again
  - [+] what the clean-up took out stays out > the tiles' alias has no copy of its own of the base, hover and disabled rules: it shares .btn-action's
  - [+] what the clean-up took out stays out > .clear-btn is gone: Clear is an .action-btn, whose look it copied (0.03s)
  - [+] what the clean-up took out stays out > no variant that no button wears: --error, .info, .ghost
  - [+] what the clean-up took out stays out > the footer of a dialog is drawn once, in modal.css
  - [+] what the clean-up took out stays out > no rule for the tab bar's stats button, which no screen renders
  - [+] the manual's copy button > is 28px, as on a computer
  - [+] the manual's copy button > stays so on a phone: the touch rule's 44px is undone (user's cap)
  - [+] the manual's copy button > no longer grows a code block on a phone
  - [+] a dialog's buttons > take their one height from a single token of the theme: 29px
  - [+] a dialog's buttons > share one box, both systems: height, padding, 12px type at 600, letter spacing, corners
  - [+] a dialog's buttons > stay at 29px on a phone: the touch rule's 44px is undone (user's cap)
  - [+] a dialog's buttons > are framed, as the confirmation's: the grey system is for tiles and panels (0.02s)
  - [+] a dialog's buttons > look and act unavailable when announced unavailable, as the grey ones do
  - [+] a dialog's buttons > leave an unavailable one alone under the mouse, in every stylesheet (0.02s)
  - [+] a dialog's buttons > declare the filled one once, in components/button.css (0.02s)
  - [+] a radio station's Edit and Remove > keep the compact padding: no rule of the Radio view widens it again
  - [+] Library › Manage's Scan renderers and Scan network > keep the width of their label: their column stretched them across the card, 327px on a phone
  - [+] Library › Manage's Scan renderers and Scan network > — Scan network — is the first child of that column, which the rule reaches
  - [+] Library › Manage's Scan renderers and Scan network > — Scan renderers — opens that column with the shared scan button
  - [+] Library › Manage's Scan renderers and Scan network > — Scan Cast speakers — opens that column with the shared scan button
  - [+] Library › Manage's Scan renderers and Scan network > — Scan AirPlay speakers — opens that column with the shared scan button
  - [+] Library › Manage's Scan renderers and Scan network > the shared scan button is the first tag of its template, a compact action button
  - [+] the queue's Refresh and Clear > are framed as the source filters below them: they were words in a line of text
  - [+] the queue's Refresh and Clear > stand beside the track count with no dot between them
  - [+] the selectors that act as filters > — the log's levels — are squares as tall as a compact button, in its type
  - [+] the selectors that act as filters > — the pipeline diagram's icon buttons — are squares as tall as a compact button, in its type
  - [+] the selectors that act as filters > the pipeline diagram's buttons > take the compact box from its one file, adopted in the shadow root the page's sheets do not reach
  - [+] the selectors that act as filters > the pipeline diagram's buttons > restate none of the box but their corners, the diagram's own
  - [+] the selectors that act as filters > the pipeline diagram's buttons > name the app's face: in a shadow root a button gets the browser's (Arial, measured)
  - [+] the selectors that act as filters > the pipeline diagram's buttons > carry no type of their own in the template: a style attribute beats the rule
  - [+] the selectors that act as filters > the pipeline diagram's buttons > lay RESET, LEGEND, MINIMAP and NETWORK on a grid: as wrapped flex items they widened the panel to 272px
  - [+] the selectors that act as filters > the pipeline diagram's buttons > fold away with the panel: no group sets its display in a style attribute, which outranks the collapsed rule
  - [+] the selectors that act as filters > the pipeline diagram's buttons > rule their sections in the theme's border colour — white at 10 % did not show in a light theme
  - [+] what sits beside a compact button > keeps its height: the Config tile's download icon, square
  - [+] what sits beside a compact button > keeps its box: the network test's service state, beside its START button
  - [+] what sits beside a compact button > lends that box to the test's verdict: one rule, so the two tags cannot drift apart

**js/christmas.test.js**

  - [+] the figures > tree: one drawing, in its frame, painted by the stylesheet
  - [+] the figures > lights-warm: one drawing, in its frame, painted by the stylesheet
  - [+] the figures > lights-cool: one drawing, in its frame, painted by the stylesheet
  - [+] the figures > gift-red: one drawing, in its frame, painted by the stylesheet
  - [+] the figures > gift-green: one drawing, in its frame, painted by the stylesheet
  - [+] the figures > sleigh: one drawing, in its frame, painted by the stylesheet
  - [+] the figures > snow-far: one drawing, in its frame, painted by the stylesheet
  - [+] the figures > snow-near: one drawing, in its frame, painted by the stylesheet
  - [+] the figures > frames each one as its drawing is framed
  - [+] the figures > hangs the tree's bulbs in two strings that share none
  - [+] the splash screen > index.html carries the snow, the sleigh, the tree, the gifts and the day's line
  - [+] the splash screen > login.html carries the snow, the sleigh, the tree, the gifts and the day's line
  - [+] the splash screen > shows them on those days only, and the everyday line every other day
  - [+] the splash screen > draws and fetches nothing another day: every rule behind the day's class
  - [+] the splash screen > flies the sleigh above the tree's star at every height, a phone held sideways included
  - [+] the splash screen > lets the screen clip what crosses its edges, once for every day: no day's stylesheet says it again
  - [+] the colours > the waves red, then gold — the theme's, declared once — and as strong as Halloween's orange
  - [+] the colours > writes no colour as a value, but in the snow's mask, which reads only how opaque it is
  - [+] motion > .ag-xm-far names its timing for the screen's exemption from the app's Animations setting
  - [+] motion > .ag-xm-near names its timing for the screen's exemption from the app's Animations setting
  - [+] motion > .splash-sleigh names its timing for the screen's exemption from the app's Animations setting
  - [+] motion > .splash-sleigh::before names its timing for the screen's exemption from the app's Animations setting
  - [+] motion > .ag-xm-lights names its timing for the screen's exemption from the app's Animations setting
  - [+] motion > .splash-gift names its timing for the screen's exemption from the app's Animations setting
  - [+] motion > repeats only what loops — the sleigh's bob, the bulbs — and says so for the exemption
  - [+] motion > moves nothing for a viewer who asks for less motion: the snow, the bulbs and the gifts still, no sleigh
  - [+] motion > moves whole elements only: no SVG group, no shadow, no size animated
  - [+] motion > lets no pointer land on a piece
  - [+] nothing else wears it > dresses the splash screen's pieces and line only
  - [+] nothing else wears it > is read by no script of the app: the stylesheet draws all of it (0.03s)

**js/colors.test.js**

  - [+] colours — every text token clears the floor (règle 8) > minimal light
  - [+] colours — every text token clears the floor (règle 8) > minimal dark
  - [+] colours — every text token clears the floor (règle 8) > slate light
  - [+] colours — every text token clears the floor (règle 8) > slate dark
  - [+] colours — every text token clears the floor (règle 8) > gravity light
  - [+] colours — every text token clears the floor (règle 8) > gravity dark
  - [+] colours — every text token clears the floor (règle 8) > gives every semantic role a text-safe variant in every theme
  - [+] colours — text on its own tint, as a tag sits on a card (règle 8) > minimal light
  - [+] colours — text on its own tint, as a tag sits on a card (règle 8) > minimal dark
  - [+] colours — text on its own tint, as a tag sits on a card (règle 8) > slate light
  - [+] colours — text on its own tint, as a tag sits on a card (règle 8) > slate dark
  - [+] colours — text on its own tint, as a tag sits on a card (règle 8) > gravity light
  - [+] colours — text on its own tint, as a tag sits on a card (règle 8) > gravity dark
  - [+] colours — a grey tag shows its box and reads, on every ground (règle 8) > minimal light
  - [+] colours — a grey tag shows its box and reads, on every ground (règle 8) > minimal dark
  - [+] colours — a grey tag shows its box and reads, on every ground (règle 8) > slate light
  - [+] colours — a grey tag shows its box and reads, on every ground (règle 8) > slate dark
  - [+] colours — a grey tag shows its box and reads, on every ground (règle 8) > gravity light
  - [+] colours — a grey tag shows its box and reads, on every ground (règle 8) > gravity dark
  - [+] colours — text on a fill, not on the page > minimal light
  - [+] colours — text on a fill, not on the page > minimal dark
  - [+] colours — text on a fill, not on the page > slate light
  - [+] colours — text on a fill, not on the page > slate dark
  - [+] colours — text on a fill, not on the page > gravity light
  - [+] colours — text on a fill, not on the page > gravity dark
  - [+] colours — a control's outline shows at 3:1 (WCAG 1.4.11) > minimal light
  - [+] colours — a control's outline shows at 3:1 (WCAG 1.4.11) > minimal dark
  - [+] colours — a control's outline shows at 3:1 (WCAG 1.4.11) > slate light
  - [+] colours — a control's outline shows at 3:1 (WCAG 1.4.11) > slate dark
  - [+] colours — a control's outline shows at 3:1 (WCAG 1.4.11) > gravity light
  - [+] colours — a control's outline shows at 3:1 (WCAG 1.4.11) > gravity dark
  - [+] colours — a chart's bars show at 3:1, the faded past ones too (WCAG 1.4.11) > minimal light
  - [+] colours — a chart's bars show at 3:1, the faded past ones too (WCAG 1.4.11) > minimal dark
  - [+] colours — a chart's bars show at 3:1, the faded past ones too (WCAG 1.4.11) > slate light
  - [+] colours — a chart's bars show at 3:1, the faded past ones too (WCAG 1.4.11) > slate dark
  - [+] colours — a chart's bars show at 3:1, the faded past ones too (WCAG 1.4.11) > gravity light
  - [+] colours — a chart's bars show at 3:1, the faded past ones too (WCAG 1.4.11) > gravity dark
  - [+] colours — a chart's bars show at 3:1, the faded past ones too (WCAG 1.4.11) > is what the past bars are drawn at
  - [+] colours — the browser's own controls take the theme's > gives the controls the text colour, from body
  - [+] colours — the browser's own controls take the theme's > draws them in the palette in force — light, and dark under .dark-mode
  - [+] colours — the browser's own controls take the theme's > lets no component set a colour of its own on them (0.02s)
  - [+] colours — components read roles, never values (règle 6) > declares no colour literal as a var() fallback (0.02s)
  - [+] colours — components read roles, never values (règle 6) > keeps the base semantic tokens out of JavaScript, whatever route they take (0.06s)
  - [+] colours — components read roles, never values (règle 6) > explains every text colour still written as a value (0.02s)
  - [+] colours — components read roles, never values (règle 6) > fades nothing that is read at rest
  - [+] colours — components read roles, never values (règle 6) > paints text with a text-safe token, never a base semantic one (0.02s)
  - [+] colours — components read roles, never values (règle 6) > paints text in the accent with its text variant, never --accent-primary (0.02s)
  - [+] colours — components read roles, never values (règle 6) > reads the accent as text where it is, and only there
  - [+] an icon is never a picture written into a stylesheet > no stylesheet of the app holds one (0.02s)

**js/common.test.js**

  - [+] escapeHtml (P1 — XSS prevention) > escapes < and > as entities
  - [+] escapeHtml (P1 — XSS prevention) > escapes & as &amp;
  - [+] escapeHtml (P1 — XSS prevention) > neutralises XSS payload — no executable HTML tag
  - [+] escapeHtml (P1 — XSS prevention) > leaves plain text unchanged
  - [+] escapeHtml (P1 — XSS prevention) > passes through non-string values unchanged
  - [+] escapeHtml (P1 — XSS prevention) > empty string returns empty string
  - [+] SW reload guard (sw-reloading sessionStorage key) > reloads on first controllerchange and sets guard key
  - [+] SW reload guard (sw-reloading sessionStorage key) > does NOT reload if guard key is already set (loop prevention)
  - [+] SW reload guard (sw-reloading sessionStorage key) > clearGuard removes the key so the next update can reload
  - [+] SW reload guard (sw-reloading sessionStorage key) > clearGuard is idempotent when key is absent
  - [+] SW reload guard (sw-reloading sessionStorage key) > two rapid controllerchange events only reload once

**js/control-border.test.js**

  - [+] the controls' border > defaults to the border colour, declared once, on :root and body
  - [+] the controls' border > is set by Minimal in light and in dark, each on its own grounds (UI guidelines rule 11)
  - [+] the controls' border > — the fields — draw their outline with it
  - [+] the controls' border > — the config editor's fields — draw their outline with it
  - [+] the controls' border > — the library's search bar — draw their outline with it
  - [+] the controls' border > — the settings panel's theme list — draw their outline with it
  - [+] the controls' border > — Performance's governor list — draw their outline with it
  - [+] the controls' border > — the log's level list — draw their outline with it
  - [+] the controls' border > — HQPlayer's DSP lists — draw their outline with it
  - [+] the controls' border > — the grey buttons of tiles and panels — draw their outline with it
  - [+] the controls' border > — their ghost variant — draw their outline with it
  - [+] the controls' border > — the framed buttons — draw their outline with it
  - [+] the controls' border > — the framed icon buttons — draw their outline with it
  - [+] the controls' border > — the filters — draw their outline with it
  - [+] the controls' border > — Radio's views — draw their outline with it
  - [+] the controls' border > — Radio's + Add custom station — draw their outline with it
  - [+] the controls' border > — the queue's Refresh and Clear — draw their outline with it
  - [+] the controls' border > — Browse's pills — draw their outline with it
  - [+] the controls' border > — Search's sources — draw their outline with it
  - [+] the controls' border > — the HIGHRESAUDIO filters' toggle — draw their outline with it
  - [+] the controls' border > — the HQPlayer card's volume button — draw their outline with it
  - [+] the controls' border > — the full-screen player's switch button — draw their outline with it
  - [+] the controls' border > — a playlist's icon buttons — draw their outline with it
  - [+] the controls' border > — System's RUNNING / STOPPED of the events — draw their outline with it
  - [+] the controls' border > — the log's refresh and Live — draw their outline with it
  - [+] the controls' border > — the log's levels — draw their outline with it
  - [+] the controls' border > — the audio diagram's buttons — draw their outline with it (0.04s)
  - [+] the controls' border > — the audio diagram's switches — draw their outline with it (0.04s)
  - [+] the controls' border > — the buttons that move a service in the audio diagram — draw their outline with it (0.04s)
  - [+] the controls' border > — the switches — draw their outline with it
  - [+] the controls' border > — Radio's country and genre lists — draw their outline with it
  - [+] the controls' border > — a UPnP server row's Play, Add to queue and Add to playlist — draw their outline with it
  - [+] the controls' border > outline no other control in the cards' colour (0.06s)
  - [+] the controls' border > outline no control of a template in the cards' colour through a style attribute
  - [+] the controls' border > reads the classes the templates put on their controls
  - [+] the controls' border > names only rules that exist and still draw an outline, so an exception cannot outlive its reason

**js/date-names.test.js**

  - [+] day and month names > are British English, asked of the browser nowhere but utils-lit.js (0.10s)
  - [+] day and month names > are written nowhere else: every other date or number is digits, in the browser's way (0.09s)
  - [+] day and month names > reads what it should refuse
  - [+] day and month names > are written in British English, a time beside them in the browser's own way (0.02s)
  - [+] a moment > carries its year when it is not this one's
  - [+] a moment > reads -- for null
  - [+] a moment > reads -- for undefined
  - [+] a moment > reads -- for ""
  - [+] a moment > reads -- for "nonsense"
  - [+] a moment > is the one formatTimestamp writes once a day old
  - [+] a day > is a calendar day
  - [+] a day > dates a configuration file in calendar days: yesterday at 23:50 is yesterday at 00:10

**js/declared-tokens.test.js**

  - [+] tokens — a var() names a token something declares (règle 6) > reads none without a fallback that nothing declares
  - [+] tokens — a var() names a token something declares (règle 6) > reads none with a fallback that nothing declares, but the ways in
  - [+] tokens — a var() names a token something declares (règle 6) > keeps its ways in true: each still read with a fallback, and still set by nothing

**js/delete-color.test.js**

  - [+] the controls that delete > are never written in the red variant, in any screen (0.04s)
  - [+] the controls that delete > are never painted red, in any stylesheet (0.02s)
  - [+] the controls that delete > turn orange under the pointer when that is all the colour they have
  - [+] the controls that delete > carry the orange in their label, not in their border alone
  - [+] the controls that delete > keep their label readable on the orange a hover fills them with
  - [+] the controls that delete > do not fill with orange under the pointer while disabled

**js/fonts.test.js**

  - [+] fonts — served from disk, everywhere > is pulled in by the stylesheet manifest, so every surface gets it
  - [+] fonts — served from disk, everywhere > index.html reaches no font host
  - [+] fonts — served from disk, everywhere > login.html reaches no font host
  - [+] fonts — served from disk, everywhere > public/offline.html reaches no font host
  - [+] fonts — served from disk, everywhere > index.html declares a CSP that forbids remote fonts
  - [+] fonts — served from disk, everywhere > login.html declares a CSP that forbids remote fonts
  - [+] fonts — served from disk, everywhere > leaves no font host in the service worker
  - [+] fonts — served from disk, everywhere > declares every @font-face with a relative url, never a remote one
  - [+] fonts — served from disk, everywhere > ships every referenced font file, as real WOFF2
  - [+] fonts — served from disk, everywhere > covers the weights the UI actually asks of each family
  - [+] fonts — served from disk, everywhere > declares an interface face heavy enough for the heaviest rule in the tree (0.04s)
  - [+] fonts — served from disk, everywhere > declares latin last in each family, so the shared marks do not pull latin-ext
  - [+] fonts — served from disk, everywhere > redistributes the OFL text inside the deployed artifact
  - [+] typography — the theme layer owns the family, and always wins > defaults to Inter on :root
  - [+] typography — the theme layer owns the family, and always wins > names, in both tokens, families the stylesheet actually declares
  - [+] typography — the theme layer owns the family, and always wins > keeps the family out of the components, stylesheet or script (0.04s)
  - [+] typography — the theme layer owns the family, and always wins > never sets an uppercase label in the monospace face (0.02s)
  - [+] typography — the theme layer owns the family, and always wins > never lets waiting for a face swallow what arrived meanwhile
  - [+] typography — the theme layer owns the family, and always wins > resolves the token in one place for the consumers that cannot read CSS
  - [+] typography — the theme layer owns the family, and always wins > keeps the family out of every stylesheet but the theme layer
  - [+] typography — the theme layer owns the family, and always wins > loads the themes after the defaults, since specificity cannot separate them
  - [+] typography — the theme layer owns the family, and always wins > reaches every element a component may read the token from
  - [+] typography — the theme layer owns the family, and always wins > leaves the default theme on the reference typeface
  - [+] typography — the theme layer owns the family, and always wins > offers system names only as a fallback, never as the choice

**js/form-fields.test.js**

  - [+] typed fields > carry .form-control, or sit in a wrapper that draws them alike
  - [+] typed fields > take no size, font, padding, border or fill from the class beside .form-control (0.02s)
  - [+] typed fields > drawn outside .form-control, use its padding, border, corners and text size
  - [+] typed fields > are not restyled by a rule that reaches them through their container
  - [+] typed fields > find their drawing wrappers loaded throughout the app
  - [+] fields of a .form-field > carry .form-control, lists included
  - [+] the scan > reads the fields where the app writes them
  - [+] the scan > sees a wrapper through a nested div, and not after it closes
  - [+] the scan > reads a type and a class in either quote
  - [+] the scan > counts a class set by an expression or a property as a class
  - [+] the scan > reads the element a rule styles, not its ancestors

**js/halloween.test.js**

  - [+] the figures > the spider: one drawing, framed as the stylesheet frames it
  - [+] the figures > the bat: one drawing, framed as the stylesheet frames it (0.01s)
  - [+] the figures > the ghost: one drawing, framed as the stylesheet frames it
  - [+] the figures > paints them in the page's ink, and no colour is written as a value
  - [+] the figures > lets no pointer land on a figure
  - [+] the sign-in page > hangs the app's spiders behind the card: before it in the page, at no level of their own
  - [+] the fullscreen player's lantern > glows on the cover alone — the stand-in inside it would double it — in its own file
  - [+] the splash screen > index.html carries the spider and the day's line, and the name as everywhere
  - [+] the splash screen > login.html carries the spider and the day's line, and the name as everywhere
  - [+] the splash screen > shows them on that day only, and the everyday line every other day
  - [+] the splash screen > keeps them under the screen's exemption from the app's Animations setting
  - [+] the empty pages a ghost haunts > a history with nothing in it (0.11s)
  - [+] the empty pages a ghost haunts > ag-system-page.js: <div class="history-empty ag-hw-haunt">No events recorded</div>
  - [+] the empty pages a ghost haunts > ag-library-queue.js: <div class="lib-empty ag-hw-haunt">Queue is empty</div>
  - [+] the empty pages a ghost haunts > ag-library-queue.js: <div class="lib-empty ag-hw-haunt">No upcoming ${originLabel(activeFilter)} tracks</div>
  - [+] the empty pages a ghost haunts > ag-library-upnp-browser.js: <div class="lib-empty ag-hw-haunt">No items</div>
  - [+] the empty pages a ghost haunts > ag-library-stats.js: <p class="lib-stats-empty ag-hw-haunt">Nothing recorded yet.
  - [+] the empty pages a ghost haunts > ag-library-search.js: <div class="lib-empty ag-hw-haunt">                     ${_query ? `No results for
  - [+] the empty pages a ghost haunts > ag-library-browse.js: <div class="lib-empty ${awaitingEntry ? '' : 'ag-hw-haunt'}">${awaitingEntry ? 'Loading…' : 'No albums found'}</div>
  - [+] the empty pages a ghost haunts > ag-library-radio.js: <div class="lib-radio-empty ${this._view === 'search' ? '' : 'ag-hw-haunt'}">${this._emptyMessage()}</div>
  - [+] the empty pages a ghost haunts > never haunts a wait or an error
  - [+] the empty pages a ghost haunts > draws the ghost above the message and the line under it, on that day only
  - [+] less motion, and the app's animations off > hides everything that moves for a viewer who asks for less motion, and on paper
  - [+] less motion, and the app's animations off > hides the app's moving figures when its own Animations setting is off
  - [+] less motion, and the app's animations off > moves whole elements only: no SVG group, no shadow, no size animated

**js/holiday-boot.test.js**

  - [+] the day > Sat Oct 31 2026 00:00:01 GMT+0100 (Central European Standard Time): true
  - [+] the day > Sat Oct 31 2026 23:59:59 GMT+0100 (Central European Standard Time): true
  - [+] the day > Fri Oct 31 2031 12:00:00 GMT+0100 (Central European Standard Time): true
  - [+] the day > Fri Oct 30 2026 23:59:59 GMT+0100 (Central European Standard Time): false
  - [+] the day > Sun Nov 01 2026 00:00:00 GMT+0100 (Central European Standard Time): false
  - [+] the day > Tue Mar 31 2026 12:00:00 GMT+0200 (Central European Summer Time): false
  - [+] a look on another day > "?halloween": true
  - [+] a look on another day > "?halloween=1": true
  - [+] a look on another day > "?tab=library&halloween": true
  - [+] a look on another day > "?halloweenx": false
  - [+] a look on another day > "?nohalloween": false
  - [+] a look on another day > "": false
  - [+] a look on another day > lasts while the page stays open, though the app moves to another address
  - [+] kept right while the page stays open > reads the date again when the page comes back into view: an app left open across midnight
  - [+] kept right while the page stays open > reads it again at midnight, for a screen left on all night
  - [+] kept right while the page stays open > sees within the hour a clock set right after the page opened
  - [+] kept right while the page stays open > keeps one timer waiting, however often the page comes back
  - [+] Christmas > Thu Dec 24 2026 00:00:01 GMT+0100 (Central European Standard Time): true
  - [+] Christmas > Fri Dec 25 2026 23:59:59 GMT+0100 (Central European Standard Time): true
  - [+] Christmas > Wed Dec 24 2031 12:00:00 GMT+0100 (Central European Standard Time): true
  - [+] Christmas > Wed Dec 23 2026 23:59:59 GMT+0100 (Central European Standard Time): false
  - [+] Christmas > Sat Dec 26 2026 00:00:00 GMT+0100 (Central European Standard Time): false
  - [+] Christmas > Wed Jun 24 2026 12:00:00 GMT+0200 (Central European Summer Time): false
  - [+] Christmas > Sun Jan 25 2026 12:00:00 GMT+0100 (Central European Standard Time): false
  - [+] Christmas > a look on another day, "?christmas": true
  - [+] Christmas > a look on another day, "?christmas=1": true
  - [+] Christmas > a look on another day, "?tab=library&christmas": true
  - [+] Christmas > a look on another day, "?christmasx": false
  - [+] Christmas > a look on another day, "?nochristmas": false
  - [+] Christmas > a look on another day, "": false
  - [+] Christmas > wears its own class, never the other day's
  - [+] Christmas > comes on at midnight on the 24th and goes at midnight after the 25th, for a screen left on
  - [+] Christmas > reads the date again when the page comes back into view, both days with one timer
  - [+] where it runs > index.html loads it as a plain script, before the stylesheet
  - [+] where it runs > login.html loads it as a plain script, before the stylesheet

**js/hover-media.test.js**

  - [+] every hover rule waits for a pointer that can hover > in the stylesheets (0.13s)
  - [+] every hover rule waits for a pointer that can hover > in the CSS written by components (0.03s)
  - [+] every hover rule waits for a pointer that can hover > in the pages
  - [+] every hover rule waits for a pointer that can hover > sees the hover rules it guards (0.07s)
  - [+] a touch screen shows the press instead > fades a button under the finger
  - [+] a touch screen shows the press instead > multiplies a button's own opacity rather than replacing it
  - [+] a touch screen shows the press instead > leaves a busy button still
  - [+] a touch screen shows the press instead > leaves a card still while a button inside it is pressed
  - [+] a touch screen shows the press instead > has one home, which the pages load where base.css held it
  - [+] the check > refuses a hover rule on its own
  - [+] the check > accepts it under @media (hover: hover), nested in another query too
  - [+] the check > refuses it under another query alone
  - [+] the check > refuses a query a touch screen can still match
  - [+] the check > accepts the query in its other spellings
  - [+] the check > refuses a mixed rule, which must be split
  - [+] the check > is not fooled by comments, strings or imports
  - [+] the check > reads the CSS of a component
  - [+] the check > splits a selector list on its own commas, not on those nested inside it
  - [+] the check > reads a rule's queries and declarations
  - [+] the check > tells guarded rules from the others

**js/layout-tokens.test.js**

  - [+] layout dimensions have one owner at phone width > finds the phone-width values where they actually apply
  - [+] layout dimensions have one owner at phone width > does not declare them a second time in themes.css

**js/layout-units.test.js**

  - [+] layout dimensions carry a unit > declares no height, width or offset as a bare 0, anywhere (0.03s)
  - [+] layout dimensions carry a unit > still finds both blocks it guards
  - [+] content running to the bottom of the screen keeps the mini-player's room > declares that room once: the bar while it shows, its pull tab once folded
  - [+] content running to the bottom of the screen keeps the mini-player's room > sizes the pull tab's touch area from the same number
  - [+] content running to the bottom of the screen keeps the mini-player's room > reserves it under the card grids, portrait and landscape, bar and column
  - [+] content running to the bottom of the screen keeps the mini-player's room > gives a tab bar its height back in a low window too
  - [+] content running to the bottom of the screen keeps the mini-player's room > reserves it under the library, in landscape as well as portrait
  - [+] content running to the bottom of the screen keeps the mini-player's room > raises the install banner above the bar, or its pull tab, and the footer

**js/library-api.test.js**

  - [+] queueItem > routes to /library/queue by default
  - [+] queueItem > always posts to /library/queue — HQPlayer routing is the backend's call
  - [+] queueItem > carries the position a playlist is played from
  - [+] queueItem > sends the first position too — 0 is a position, not an absence
  - [+] queueItem > names the track the position points at, so the core can find it if it moved
  - [+] queueItem > leaves the field out when no position is given
  - [+] upnpPlay > routes to /library/upnp-play by default
  - [+] upnpPlay > always posts to /library/upnp-play — HQPlayer routing is the backend's call
  - [+] queueWithFeedback > calls queueFn and shows success toast on success
  - [+] queueWithFeedback > shows error toast when queueFn throws (0.02s)
  - [+] queueWithFeedback > needs no label, nor an answer with a body
  - [+] queueWithFeedback > tells the tracks a speaker left out, in place of the plain success
  - [+] queueWithFeedback > a speaker that took them all: the plain success
  - [+] playWithFeedback > returns true and stays silent when the play is accepted
  - [+] playWithFeedback > relays the server message verbatim rather than a generic one
  - [+] playWithFeedback > returns false on failure so the caller can skip opening the player
  - [+] playWithFeedback > names the tracks HQPlayer dropped, without calling the play a failure
  - [+] playWithFeedback > names the one track when only one was dropped
  - [+] playWithFeedback > still counts them when a CDN redirect hides which ones they were
  - [+] playWithFeedback > trails off rather than listing a whole album
  - [+] playWithFeedback > names the service and the track it could not provide, and says the next one plays
  - [+] playWithFeedback > lists the tracks a service could not provide, without counting them against the queue
  - [+] playWithFeedback > still names the service when the titles are unknown
  - [+] playWithFeedback > says nothing when every track was kept
  - [+] playWithFeedback > says nothing on a path that reports no refusals at all
  - [+] playWithFeedback > says what a speaker left out: DSD files, which it does not play
  - [+] playWithFeedback > says what a speaker left out: one alone
  - [+] playWithFeedback > says what a speaker left out: DSD files among others
  - [+] playWithFeedback > says what a speaker left out: the end of a long list it refused
  - [+] playWithFeedback > says nothing when the speaker took every track
  - [+] playWithFeedback > says it is working when the play takes longer than a moment
  - [+] playWithFeedback > stays silent for a play that comes back quickly
  - [+] playWithFeedback > does not leave the notice pending after a failure either
  - [+] playWithFeedback > turns the notice into the failure when the notice is on screen
  - [+] playWithFeedback > turns the notice into the skipped tracks too
  - [+] playWithFeedback > and into the tracks a speaker left out
  - [+] playWithFeedback > never rethrows — the caller must not need its own catch
  - [+] playWithFeedback > falls back to a readable message when the error carries none
  - [+] playWithFeedback > survives a rejection that is not an Error object
  - [+] tellTracksLeftBehind > left by the box: an info says they wait in its queue, and leaves by itself
  - [+] tellTracksLeftBehind > left by a speaker: gone with its list, a warning that stays until closed
  - [+] tellTracksLeftBehind > one track alone is not told as several
  - [+] tellTracksLeftBehind > DSD files a speaker does not play: the message says why
  - [+] tellTracksLeftBehind > DSD files among others: how many stayed because of it
  - [+] tellTracksLeftBehind > a core that does not count the DSD apart: the tracks left alone are told
  - [+] tellTracksLeftBehind > every track followed: nothing is told
  - [+] tellTracksLeftBehind > a core that does not say: nothing is told
  - [+] tellTracksLeftBehind > an answer without a body: nothing is told
  - [+] tellTracksLeftBehind > no answer: nothing is told
  - [+] playlist helpers > reads a playlist's tracks, and an answer that is not a list as none
  - [+] playlist helpers > creates without retrying, and announces the playlist made
  - [+] playlist helpers > announces an add only when something went in
  - [+] playlist helpers > announces a removal only when the track was there
  - [+] playlist helpers > renames with both fields, without retrying
  - [+] playlist helpers > sends no description when none is given — the core then keeps the current one
  - [+] playlist helpers > deletes without retrying — a retried deletion would answer "no longer exists"
  - [+] playlist helpers > announces nothing when a write fails
  - [+] playlist helpers > shows the core's own words for a failure, and a sentence when there are none
  - [+] moveQueueItem > moves the track by its song id beside the track named, for the source browsed
  - [+] moveQueueItem > escapes the source in the address
  - [+] playQueueItem > plays the track by its song id, for the source browsed
  - [+] playOutputQueueItem > plays the track by its place in the list and its id, naming the output it was read from
  - [+] playOutputQueueItem > escapes the source in the address
  - [+] moveRoonMusic > names the zone the music leaves and the one it goes to, and is never sent again by itself

**js/library-store.favorites.test.js**

  - [+] library-store favorites > fetches once and serves subsequent reads from the cache (dedup + TTL)
  - [+] library-store favorites > returns a copy — mutating the result never leaks into the cache
  - [+] library-store favorites > setAlbumFavorited optimistically updates the cache, persists, and notifies
  - [+] library-store favorites > reverts the cache and re-notifies when persistence fails
  - [+] library-store favorites > unsubscribe stops notifications

**js/library-store.test.js**

  - [+] subscribeAirPlayRendererStatus > hears the AirPlay speaker's state, and nothing once unsubscribed
  - [+] subscribeRendererStatus > invokes callback when renderer-status-update event fires
  - [+] subscribeRendererStatus > stops invoking callback after unsubscribe
  - [+] subscribeRendererStatus > supports multiple independent subscribers
  - [+] subscribeRendererStatus > does not invoke other subscribers after one unsubscribes
  - [+] subscribeRendererStatus > ignores events with null detail
  - [+] subscribeRendererStatus > isolates callback errors — one failing callback does not prevent others
  - [+] getOfflinePlayerSnapshot > returns null when localStorage is empty
  - [+] getOfflinePlayerSnapshot > returns the parsed object when a valid snapshot exists
  - [+] getOfflinePlayerSnapshot > returns null when localStorage contains malformed JSON
  - [+] getOfflinePlayerSnapshot > returns null for empty string value
  - [+] pwa-install-prompt dismiss persistence > banner is not dismissed when localStorage is empty
  - [+] pwa-install-prompt dismiss persistence > sets a numeric timestamp string on dismiss
  - [+] pwa-install-prompt dismiss persistence > is considered dismissed when timestamp is recent (< 30 days)
  - [+] pwa-install-prompt dismiss persistence > is NOT considered dismissed when timestamp is older than 30 days
  - [+] notifyOutputError > raises a toast when the active output starts failing
  - [+] notifyOutputError > does not repeat the toast while the same failure persists
  - [+] notifyOutputError > announces a different failure even without recovery in between
  - [+] notifyOutputError > re-arms after recovery so the next failure is announced again
  - [+] notifyOutputError > stays silent when the output is healthy
  - [+] notifyOutputError > ignores an error on an output that is not active
  - [+] getSnapshot > serves the cached value on a second call
  - [+] getSnapshot > refetches when forced, and returns the new list
  - [+] the Roon zones the box sends > reach whoever follows them, until they leave
  - [+] the Roon zones the box sends > take the place of those read before
  - [+] the Roon zones the box sends > are not undone by an answer written before them
  - [+] the Roon zones the box sends > do not stand for a reading: a list that opens later asks
  - [+] getHraCategories > asks the core again after an empty answer
  - [+] getHraCategories > serves the cached list once it has one
  - [+] getHraCategories > refetches when forced
  - [+] getHraCategories > answers with an empty list rather than throwing when the core is unreachable
  - [+] hasSubscription > narrows only on an explicit false — absent, null and unknown all read as subscribed
  - [+] getHraConnection > reads /highresaudio/connection and hands the object through
  - [+] getHraConnection > serves the cached answer to the next pill switch
  - [+] getHraConnection > asks again once the sources card forgot it — a new account must not inherit the old answer
  - [+] getHraConnection > a request in flight when the account changes can neither stamp the cache nor answer for it
  - [+] getHraConnection > a sign-in seeds the cache from the POST body — no second round-trip for the browse
  - [+] getHraConnection > seeding with something unusable leaves the cache empty rather than poisoned
  - [+] getHraConnection > answers null rather than throwing when the core is unreachable, and does not keep it
  - [+] getHraConnection > answers null to a body that is not an object, and never caches it
  - [+] forgetHraAccount > drops every cache scoped to the account — favourites and genres too, not just the connection
  - [+] getHraLabels > asks the core for the labels route
  - [+] getHraLabels > serves the cached list once it has one
  - [+] getHraLabels > answers with an empty list rather than throwing
  - [+] getHraPlaylistGroups > asks for the grouping it was given
  - [+] getHraPlaylistGroups > keeps the two groupings in caches of their own
  - [+] getHraPlaylistGroups > answers an unknown grouping with an empty list, asking the core nothing
  - [+] forgetHraAccount — the two shelves added with the menu restructure > drops the labels and both playlist groupings too — they missed the purge (review)
  - [+] getHraSearchFilters > asks again after an answer missing one of HRA's two lists
  - [+] getHraSearchFilters > serves the cached answer once it has a whole one
  - [+] getHraSearchFilters > serves the cache in the same shape it serves a fetch
  - [+] getHraSearchFilters > answers with three empty lists rather than throwing when the core is unreachable
  - [+] getHraSearchFilters > is dropped on sign-out with everything else HRA
  - [+] getQobuzShelves > reads the list from the core rather than holding a copy
  - [+] getQobuzShelves > serves the cached list once it has one
  - [+] getQobuzShelves > asks the core again after an empty answer
  - [+] getQobuzShelves > answers with an empty list rather than throwing when the core is unreachable
  - [+] getQobuzGenres > fetches the tree from its own endpoint
  - [+] getQobuzGenres > keeps its own cache, separate from the HIGHRESAUDIO tree
  - [+] getQobuzGenres > answers with an empty list rather than throwing when the core is unreachable
  - [+] getQobuzPlaylistTags > reads the categories from their own endpoint
  - [+] getQobuzPlaylistTags > serves the cached list once it has one
  - [+] getQobuzPlaylistTags > asks the core again after an empty answer
  - [+] getQobuzPlaylistTags > answers with an empty list rather than throwing when the core is unreachable
  - [+] the three Tidal lists > each reads its own endpoint
  - [+] the three Tidal lists > keeps three separate caches, so one never serves under another
  - [+] the three Tidal lists > answer with an empty list rather than throwing when the core is unreachable
  - [+] the Tidal Explore tree > reads the entries from their own endpoint, and caches them
  - [+] the Tidal Explore tree > encodes the page path rather than pasting it into the query
  - [+] the Tidal Explore tree > normalises a page so the strips can read it without checking
  - [+] the Tidal Explore tree > normalises the shapes a malformed answer could take
  - [+] the Tidal Explore tree > throws why a page did not come, rather than answering an empty one
  - [+] the Tidal Explore tree > is not cached — there are dozens of pages and each is one small request
  - [+] a list that does not come > reads as empty, and says why — getHraCategories
  - [+] a list that does not come > reads as empty, and says why — getHraGenres
  - [+] a list that does not come > reads as empty, and says why — getHraLabels
  - [+] a list that does not come > reads as empty, and says why — getQobuzShelves
  - [+] a list that does not come > reads as empty, and says why — getQobuzGenres
  - [+] a list that does not come > reads as empty, and says why — getQobuzPlaylistTags
  - [+] a list that does not come > reads as empty, and says why — getTidalShelves
  - [+] a list that does not come > reads as empty, and says why — getTidalGenres
  - [+] a list that does not come > reads as empty, and says why — getTidalMoods
  - [+] a list that does not come > reads as empty, and says why — getTidalExplore
  - [+] a list that does not come > reads as empty, and says why — getHraPlaylistGroups
  - [+] a list that does not come > tells everyone who waited on the one request
  - [+] a list that does not come > says nothing of a list that came, an empty one included
  - [+] the player stream, when it drops > leaves a first transport error to the browser, which reconnects by itself
  - [+] the player stream, when it drops > closes the stream and backs off when the error comes again before it reopened
  - [+] the player stream, when it drops > backs off longer at each failed attempt while the box stays out of reach
  - [+] the player stream, when it drops > starts afresh once the stream reopened
  - [+] the player stream, when it drops > reopens a stream the server closed, after a delay
  - [+] the player stream, when it drops > opens nothing again once nobody listens
  - [+] the player stream, given up — the session is asked about > when the server refused it
  - [+] the player stream, given up — the session is asked about > when it failed twice before reopening
  - [+] the player stream, given up — the session is asked about > not once nobody listens
  - [+] the player stream, joined while a reconnect waits > cancels the reconnect: one stream open, not two
  - [+] the player stream, for a subscriber that joins it late > gets the last state at once, then the live ones
  - [+] the player stream, for a subscriber that joins it late > gets nothing from a stream that has delivered nothing yet
  - [+] the player stream, for a subscriber that joins it late > gets nothing once it left before the replay
  - [+] the player stream, for a subscriber that joins it late > forgets a stream's last state when it closes
  - [+] the level meter stream > opens one stream on /player/levels for its screens, and closes it with the last
  - [+] the level meter stream > tells a screen that joins late the meter's state, not an old level
  - [+] the level meter stream > drops a level that is not JSON

**js/license-tiers.test.js**

  - [+] isLicensed > reads the verdict the core publishes
  - [+] isLicensed > takes the verdict over the status, whatever the status says
  - [+] isLicensed > locks a tampered box — the core refuses it every Pro route
  - [+] isLicensed > opens only a licence or a trial from a core that publishes no verdict
  - [+] isLicensed > leaves everything open while the licence is not read yet
  - [+] isLicensed > reads the box's licence once it is recorded
  - [+] proState > is unknown until the licence is read, then locked or open
  - [+] setLicense > tells every listener, with the whole answer
  - [+] shouldPromptForLicense > prompts a box on the free tier, and one whose term ended
  - [+] shouldPromptForLicense > stays quiet for a version-locked licence
  - [+] shouldPromptForLicense > stays quiet for a box with Pro
  - [+] isProSource / isLockedSource > reads the flag the core puts on each source
  - [+] isProSource / isLockedSource > reads a source without the flag as Starter — an older core refuses it nothing
  - [+] isProSource / isLockedSource > locks a Pro source on a Starter box only
  - [+] openLicensePanel > takes the user to the Admin tab and opens the activation window (0.01s)
  - [+] openLicensePanel > reaches the tab bar it is handed, and passes keepOpen on
  - [+] openLicensePanel > does not offer the generic window to a version-locked licence

**js/log-tags.test.js**

  - [+] the log > draws no tint under a level tag
  - [+] the log > writes each level in a text colour
  - [+] the log > marks an error or a warning row with a stripe, not a tint

**js/login-density.test.js**

  - [+] the sign-in page keeps its own steps > declares every step it used to inherit, on its own body class
  - [+] the sign-in page keeps its own steps > steps --font-size-lg down at phone width, as the theme used to
  - [+] the sign-in page keeps its own steps > is pinning steps the theme no longer carries
  - [+] why the page needs them > does not load the script that carried the compact class
  - [+] why the page needs them > is the only page that loads the stylesheet without the shell

**js/login-guidelines.test.js**

  - [+] login page — no phantom tokens (règle 6) > every custom property it reads resolves under every theme
  - [+] login page — no phantom tokens (règle 6) > writes no colour literal of its own
  - [+] login page — no phantom tokens (règle 6) > declares no fallback value inside var()
  - [+] login page — contrast floor (règle 8) > never paints text with --text-tertiary
  - [+] login page — contrast floor (règle 8) > --text-secondary clears 4.5:1 in minimal clair
  - [+] login page — contrast floor (règle 8) > --text-secondary clears 4.5:1 in minimal sombre
  - [+] login page — contrast floor (règle 8) > states the error in --text-primary, not in the red
  - [+] login page — scale discipline (règles 15 et 16) > writes no arbitrary padding or margin
  - [+] login page — scale discipline (règles 15 et 16) > keeps the 11px step for uppercase labels only
  - [+] login page — a button handed back must still work > hands the auto-passkey trigger back to the user after a failure
  - [+] login page — a button handed back must still work > does not arm that trigger with { once: true }
  - [+] login page — a button handed back must still work > still guards against a double submit while the attempt runs

**js/login-layout.test.js**

  - [+] the sign-in page scrolls when the card does not fit > lets the body scroll vertically
  - [+] the sign-in page scrolls when the card does not fit > holds the window still, so the body keeps its box and a card that fits does not move
  - [+] the sign-in page scrolls when the card does not fit > takes the screen's height with the bars shown: in Safari 100vh hid the end of the scroll
  - [+] the sign-in page scrolls when the card does not fit > centres the card with automatic margins, so a tall one starts at the top
  - [+] the sign-in page scrolls when the card does not fit > leaves the app's body as it was: its panes scroll on their own
  - [+] held sideways, the card is two columns > applies to a screen held sideways and low, not to a tablet nor a computer
  - [+] held sideways, the card is two columns > sets the brand on the left, the form on the right, the footer under the brand
  - [+] held sideways, the card is two columns > tightens the form only: the offer is not a flex box, a gap would do nothing there
  - [+] held sideways, the card is two columns > keeps the card clear of the notch and the home indicator: the page runs under them
  - [+] held sideways, the card is two columns > moves the theme switch to the empty corner, off the first field
  - [+] held sideways, the card is two columns > lays the automatic passkey panel over both columns: who and where and the core left, the key right
  - [+] the automatic passkey panel, in the order it is read > groups who and where, the key, then the core and the licence, then the way back (0.01s)
  - [+] the automatic passkey panel, in the order it is read > upright, makes no boxes of the blocks: the panel reads as the one column it always was
  - [+] the automatic passkey panel, in the order it is read > never reorders them on screen: a screen reader would read another order than shown
  - [+] the passkey key is filled, as the main button > is filled with the main button's colour, the key in the page's
  - [+] the passkey key is filled, as the main button > opens up under a pointer only: a tap would leave it outlined
  - [+] the passkey key is filled, as the main button > stays filled while pressed
  - [+] the licence stands 8px under the core, in the header and in the panel > in the header, as far under the core as the core under the line above
  - [+] the licence stands 8px under the core, in the header and in the panel > upright in the panel, back by the difference between its md gap and sm
  - [+] the licence stands 8px under the core, in the header and in the panel > sideways, with no margin: the block parts its items by sm already

**js/manual-shots.test.js**

  - [+] parseEnv > reads assignments and skips blank lines and comments
  - [+] parseEnv > drops matching quotes only
  - [+] parseEnv > splits at the first "=" and ignores lines that assign nothing
  - [+] parseEnv > cuts a comment after a space off an unquoted value, as the core's python-dotenv does
  - [+] parseEnv > drops an export prefix
  - [+] readSessionSecrets > returns the JWT secret of the dev core, and its admin's session
  - [+] readSessionSecrets > reads an admin from before versions and keys as the core does
  - [+] readSessionSecrets > names an accounts file without an admin
  - [+] readSessionSecrets > signs with the algorithm the core is set to
  - [+] readSessionSecrets > names what the file lacks
  - [+] readSessionSecrets > names the file it could not read
  - [+] forgeToken > signs an admin token the way the core checks it: HS256 over header.payload
  - [+] forgeToken > lasts two hours from now, for an admin, with a fresh id each time
  - [+] forgeToken > carries the admin's session version and key, as a login does
  - [+] forgeToken > depends on the secret
  - [+] forgeToken > signs with the core's algorithm when it is not HS256
  - [+] forgeToken > refuses an algorithm it cannot sign with
  - [+] sessionStorageItems > holds what the app keeps once signed in: token, user and expiry
  - [+] the machine's address > takes the first IPv4 address that is not a loopback
  - [+] the machine's address > reads the numeric family of some Node 18 releases
  - [+] the machine's address > finds none on a machine with a loopback only
  - [+] the machine's address > answers the address the system routes from
  - [+] the machine's address > falls back to the interfaces when there is no route, or when the route names no address
  - [+] the machine's address > answers localhost on a machine with no network at all
  - [+] the machine's address > finds an address on this machine, never 0.0.0.0
  - [+] instanceUrls > serves the dev instance through localhost, its network address apart, and a release over HTTPS
  - [+] instanceUrls > takes the release from the environment, trailing slashes dropped
  - [+] instanceUrls > reaches the network address with the dev server's own scheme and port
  - [+] instanceUrls > takes a dev server named by its network address as that address
  - [+] proWarning > says nothing when the dev core opens Pro
  - [+] proWarning > warns when the dev core runs without Pro, naming its status
  - [+] proWarning > reads a core that does not publish pro by its status, as the app does
  - [+] proWarning > warns when the licence could not be read
  - [+] geometry > frames the union of several boxes, skipping absent ones
  - [+] geometry > ends a figure the margin below its last box, or halfway to a row that comes sooner
  - [+] geometry > ends a figure on its last box when the next one touches it, or when the margin is none
  - [+] geometry > refuses a next box that starts inside the last one: it would cut the figure's subject
  - [+] geometry > widens a clip to whole CSS pixels, cutting nothing
  - [+] geometry > keeps a clip that lies inside the window
  - [+] geometry > cuts a clip to the window's width: a full-width box at a fractional position rounds one pixel wider
  - [+] geometry > says to raise the height of a figure running past the bottom, and to scroll one above the top
  - [+] geometry > refuses a clip that frames nothing
  - [+] geometry > turns a box to hide into figure pixels, with a margin and a radius a third of its height
  - [+] geometry > keeps a box on the figure's edge inside the figure, and never blurs under 4 pixels
  - [+] the manual's figures > are read from the chapters, each with the chapters that show it
  - [+] the manual's figures > are none when there is no manual
  - [+] recipes > cover every figure the manual shows, and nothing else
  - [+] recipes > each say where the figure starts and how it is framed
  - [+] recipes > take the showcase on the phone held on its side
  - [+] recipes > take the figures that follow what plays now last
  - [+] selectRecipes > takes every figure but those following what plays now, and says which were left out
  - [+] selectRecipes > takes them all once the lab is staged for playback
  - [+] selectRecipes > takes the figures named, in the table's order
  - [+] selectRecipes > takes nothing when a name is unknown
  - [+] selectRecipes > refuses a playback figure named without --playback, and takes it with it
  - [+] the review page > says how each figure compares
  - [+] the review page > escapes an attribute's quotes on top of the app's own escaping
  - [+] the review page > embeds both images, and lists what failed with its reason
  - [+] capture.js, run as a command > prints its usage (0.09s)
  - [+] capture.js, run as a command > lists every figure it can take (0.08s)
  - [+] capture.js, run as a command > refuses a figure it has no recipe for (0.07s)
  - [+] capture.js, run as a command > refuses a figure taken from what plays now unless the lab is staged for it (0.07s)
  - [+] capture.js, run as a command > refuses an option it does not know (0.07s)
  - [+] capture.js, run as a command > never takes the next option for the output folder (0.07s)
  - [+] the DEV badge > is found by the id the app gives it

**js/modal-paragraph-reset.test.js**

  - [+] modal paragraph reset > no stylesheet targets modal paragraphs with the weight of a class
  - [+] modal paragraph reset > still resets plain paragraphs, so they do not take the browser margin

**js/module-imports.test.js**

  - [+] every module comes from this server > finds the sources
  - [+] every module comes from this server > imports nothing over http (0.12s)
  - [+] every module comes from this server > mocks the specifier the code actually imports (0.04s)
  - [+] every module comes from this server > keeps one copy of @lit/context, at the declared version (0.04s)
  - [+] nothing else comes from another host either > finds the pages
  - [+] nothing else comes from another host either > no page loads a script or a stylesheet from another host
  - [+] nothing else comes from another host either > the policy of each page allows no other host to run code or style it
  - [+] nothing else comes from another host either > no code builds a script element (0.02s)
  - [+] nothing else comes from another host either > the service worker precaches nothing from another host
  - [+] the libraries stay off the startup > js/main.js reaches none of them statically (0.04s)
  - [+] the libraries stay off the startup > js/login.js reaches none of them statically
  - [+] the libraries stay off the startup > the precache keeps them, with the screens that need them
  - [+] the libraries stay off the startup > the screens that need them do import them
  - [+] the pipeline is held from the start > js/main.js reaches js/core/pipeline-state.js statically (0.04s)

**js/net-errors.test.js**

  - [+] isNetworkError > recognises Chromium's transport failure once the fetch site has tagged it
  - [+] isNetworkError > recognises Gecko's transport failure once the fetch site has tagged it
  - [+] isNetworkError > recognises WebKit's transport failure once the fetch site has tagged it
  - [+] isNetworkError > recognises a transport failure whose wording nobody has seen yet
  - [+] isNetworkError > does not claim an untagged TypeError raised after a successful response
  - [+] isNetworkError > does not claim an untagged TypeError even when it is worded like a transport failure
  - [+] isNetworkError > does not claim an AbortError
  - [+] isNetworkError > does not claim a 401 as a network failure
  - [+] isNetworkError > does not claim a 403 as a network failure
  - [+] isNetworkError > does not claim a 404 as a network failure
  - [+] isNetworkError > does not claim a 500 as a network failure
  - [+] isNetworkError > does not claim a 502 as a network failure
  - [+] isNetworkError > lets a status override the tag, never the reverse
  - [+] isNetworkError > is not fooled by an ordinary error that merely mentions failure
  - [+] isNetworkError > survives null being thrown
  - [+] isNetworkError > survives undefined being thrown
  - [+] isNetworkError > survives Load failed being thrown
  - [+] isNetworkError > survives 42 being thrown
  - [+] asNetworkError > returns the same error, tagged
  - [+] asNetworkError > wraps a non-Error rejection rather than dropping it
  - [+] isGatewayError > recognises the measured case — a proxy 502 with an HTML body
  - [+] isGatewayError > recognises a 503 that carries no message either
  - [+] isGatewayError > recognises a 504 that carries no message either
  - [+] isGatewayError > claims a 502 whose detail is an EMPTY string
  - [+] isGatewayError > claims a 503 whose detail is an EMPTY string
  - [+] isGatewayError > claims a 504 whose detail is an EMPTY string
  - [+] isGatewayError > never claims a 502 the core worded itself (License server error.)
  - [+] isGatewayError > never claims a 502 the core worded itself (Could not start Qobuz sign-in: play.qobuz.com unreachable)
  - [+] isGatewayError > never claims a 502 the core worded itself (Favorite add failed)
  - [+] isGatewayError > never claims a 504 the core worded itself (HIGHRESAUDIO took too long to answer. It is not the box: the service is slow to reply.)
  - [+] isGatewayError > never claims a 503 the core worded itself (Qobuz not connected. Please authenticate in Library → Manage.)
  - [+] isGatewayError > never claims a 500, whatever its body
  - [+] isGatewayError > leaves a 400 alone
  - [+] isGatewayError > leaves a 401 alone
  - [+] isGatewayError > leaves a 403 alone
  - [+] isGatewayError > leaves a 404 alone
  - [+] isGatewayError > leaves a 422 alone
  - [+] isGatewayError > leaves a 429 alone
  - [+] isGatewayError > leaves a 500 alone
  - [+] isGatewayError > claims nothing when no status came back
  - [+] connectionMessage > names the address that was tried
  - [+] connectionMessage > still reads as a sentence when the host is unknown
  - [+] connectionMessage > tells the reader what to do, not what failed
  - [+] throwForStatus — one error shape for every caller > turns the service worker's synthetic offline 503 back into a transport failure
  - [+] throwForStatus — one error shape for every caller > keeps a core 503 as what the core said
  - [+] throwForStatus — one error shape for every caller > leaves detail null when the body is not JSON — never statusText
  - [+] throwForStatus — one error shape for every caller > reads slowapi's wording under `error` as something the server said
  - [+] throwForStatus — one error shape for every caller > marks the service worker's offline answer as final — not worth a retry
  - [+] throwForStatus — one error shape for every caller > uses the very literal the service worker writes
  - [+] throwForStatus — one error shape for every caller > joins a 422 field list into one line and keeps it raw underneath
  - [+] readJson > tags a body read the connection dropped, which a retry can fix
  - [+] readJson > leaves a body that is not JSON alone — no retry will change it
  - [+] validationField > drops the leading body/query and joins the rest
  - [+] fetchOrThrow > returns an ok response untouched
  - [+] fetchOrThrow > tags a rejection at the fetch site
  - [+] signInFailureMessage — checked against what the servers really send > server.py with the core stopped — 502, HTML body → names the box and asks for a re-probe
  - [+] signInFailureMessage — checked against what the servers really send > nothing answered → names the box and asks for a re-probe
  - [+] signInFailureMessage — checked against what the servers really send > a proxy 503 with no message → names the box and asks for a re-probe
  - [+] signInFailureMessage — checked against what the servers really send > a licence server that answered badly → shows what it said, and does NOT re-probe the box
  - [+] signInFailureMessage — checked against what the servers really send > a HIGHRESAUDIO catalogue answering slowly → shows what it said, and does NOT re-probe the box
  - [+] signInFailureMessage — checked against what the servers really send > a Qobuz sign-in that could not start → shows what it said, and does NOT re-probe the box
  - [+] signInFailureMessage — checked against what the servers really send > a running core that crashed → an internal error, not a switched-off box
  - [+] signInFailureMessage — checked against what the servers really send > six wrong passwords in a minute → the wait, not `HTTP 429`
  - [+] signInFailureMessage — checked against what the servers really send > a refused field → a sentence, never the array
  - [+] signInFailureMessage — checked against what the servers really send > a wrong password keeps the form's own line over the core's "Invalid credentials"
  - [+] signInFailureMessage — checked against what the servers really send > a revoked passkey shows the core's sentence when the path asks for it
  - [+] signInFailureMessage — checked against what the servers really send > a 403 names no API key, which no longer exists
  - [+] signInFailureMessage — checked against what the servers really send > a 403 from a core older than the interface shows that core's own sentence
  - [+] signInFailureMessage — checked against what the servers really send > survives being handed nothing at all
  - [+] signInFailureMessage — checked against what the servers really send > never shows a bare status line for a status it has no sentence for
  - [+] signInFailureMessage — checked against what the servers really send > explains a WebAuthn SecurityError instead of quoting the engine
  - [+] signInFailureMessage — checked against what the servers really send > does not read a superseded WebAuthn ceremony as an unreachable box

**js/no-tooltips.test.js**

  - [+] no tooltip in the interface > no tag sets a title attribute (0.03s)
  - [+] no tooltip in the interface > no script sets one
  - [+] the check > tells an attribute from a property binding
  - [+] the check > reads a whole tag, across lines and past the arrow of a listener

**js/no-undef.test.js**

  - [+] no undeclared identifier anywhere in the tree > reports no error
  - [+] no undeclared identifier anywhere in the tree > reports no stale eslint-disable directive
  - [+] no undeclared identifier anywhere in the tree > actually looked at the application, rather than at nothing
  - [+] no undeclared identifier anywhere in the tree > does not lint generated output that git already refuses to track
  - [+] each file is checked against its own platform, not against every platform > gives the service worker its own globals and not the browser DOM
  - [+] each file is checked against its own platform, not against every platform > gives the build config Node and not the DOM
  - [+] each file is checked against its own platform, not against every platform > gives the application the DOM and not Node
  - [+] each file is checked against its own platform, not against every platform > knows the Storybook preview runs in a browser, unlike Storybook's own config
  - [+] each file is checked against its own platform, not against every platform > knows the Storybook setup file runs in Chromium, despite looking like a test helper
  - [+] each file is checked against its own platform, not against every platform > accepts the names the compatibility layer publishes, and still catches a typo (0.01s)
  - [+] each file is checked against its own platform, not against every platform > no longer accepts Chart or CodeMirror as globals

**js/offline-banner.test.js**

  - [+] the banner reserves its height wherever content starts under the topbar > declares that height once, as a dimension
  - [+] the banner reserves its height wherever content starts under the topbar > never writes that number out again (0.01s)
  - [+] the banner reserves its height wherever content starts under the topbar > sets the offset outside every desktop-only query
  - [+] the banner reserves its height wherever content starts under the topbar > is reserved by every surface that starts under the topbar
  - [+] the banner reserves its height wherever content starts under the topbar > steps the mobile horizontal tab bar down below the banner
  - [+] the banner reserves its height wherever content starts under the topbar > collapses to zero when the banner is parked off-screen

**js/orientation-lock.test.js**

  - [+] applyOrientationLock > touch device, locked while in landscape: adds the class and calls lock("portrait")
  - [+] applyOrientationLock > touch device, locked but already portrait: skips the redundant lock (manifest handles it)
  - [+] applyOrientationLock > touch device, unlocked: removes the class and calls lock("any") to override the manifest
  - [+] applyOrientationLock > non-touch (desktop/mouse): never touches the Screen Orientation API, still toggles the class
  - [+] applyOrientationLock > no Screen Orientation API (iOS): no-op on the API, still toggles the class
  - [+] applyOrientationLock > swallows a rejected lock()
  - [+] applyOrientationLock > swallows a SYNCHRONOUS throw from lock() (legacy engines)

**js/output-switch.test.js**

  - [+] confirmOutputSwitch > asks before a service that restarts is moved, whichever name it goes by: airplay
  - [+] confirmOutputSwitch > asks before a service that restarts is moved, whichever name it goes by: shairport-sync
  - [+] confirmOutputSwitch > asks before a service that restarts is moved, whichever name it goes by: shairport_sync
  - [+] confirmOutputSwitch > asks before a service that restarts is moved, whichever name it goes by: hqplayerd
  - [+] confirmOutputSwitch > says what is cut, and names the move on its button: airplay
  - [+] confirmOutputSwitch > says what is cut, and names the move on its button: hqplayerd
  - [+] confirmOutputSwitch > lets mpd move without a question
  - [+] confirmOutputSwitch > lets upmpdcli move without a question
  - [+] confirmOutputSwitch > lets roonbridge move without a question
  - [+] confirmOutputSwitch > lets mono-sgen move without a question
  - [+] confirmOutputSwitch > lets hqplayer move without a question
  - [+] mayBePlaying > a service that runs
  - [+] mayBePlaying > under its other name
  - [+] mayBePlaying > its state not known
  - [+] mayBePlaying > its file naming no device: it plays on the default one
  - [+] mayBePlaying > stopped
  - [+] mayBePlaying > failed
  - [+] mayBePlaying > HQPlayer on a sound card
  - [+] mayBePlaying > HQPlayer on none
  - [+] mayBePlaying > HQPlayer stopped
  - [+] tellSwitchFailed > says why, when the box gives a reason: Error: ALSA device not detected by system
  - [+] tellSwitchFailed > says why, when the box gives a reason: Error
  - [+] every place that moves an output > is found: the Outputs tab, the diagram, the list beside it and the Guided view
  - [+] every place that moves an output > components/organisms/ag-audio-pipeline.js says so when it was not moved
  - [+] every place that moves an output > components/organisms/ag-guided-config.js says so when it was not moved
  - [+] every place that moves an output > components/organisms/ag-library-outputs.js says so when it was not moved
  - [+] every place that moves an output > components/organisms/ag-mobile-pipeline.js says so when it was not moved
  - [+] every place that moves an output > components/organisms/ag-audio-pipeline.js asks first
  - [+] every place that moves an output > components/organisms/ag-guided-config.js asks first
  - [+] every place that moves an output > components/organisms/ag-library-outputs.js asks first
  - [+] every place that moves an output > components/organisms/ag-mobile-pipeline.js asks first

**js/player-utils.test.js**

  - [+] TRANSITION_GUARD_MS > is 8 seconds
  - [+] inTransition > returns false for null
  - [+] inTransition > returns true when within guard window
  - [+] inTransition > returns false when outside guard window
  - [+] isDsd > detects DSD in string
  - [+] isDsd > returns false for PCM
  - [+] isDsd > detects DSD in format object
  - [+] isDsd > returns false for PCM object
  - [+] isDsd > handles null/undefined
  - [+] isLiveStream > reads the core's answer, which holds for a station the radio module does not know
  - [+] isLiveStream > takes the core's word over the old reading, both ways
  - [+] isLiveStream — a core that sends no `live`, or says it does not know > reads origin and length when the core has no rule for the player (null)
  - [+] isLiveStream — a core that sends no `live`, or says it does not know > is a radio station with no duration
  - [+] isLiveStream — a core that sends no `live`, or says it does not know > is not a radio item that carries a duration
  - [+] isLiveStream — a core that sends no `live`, or says it does not know > is not a track waiting for its duration
  - [+] isLiveStream — a core that sends no `live`, or says it does not know > is not anything when nothing plays
  - [+] isSelfManagedDriver > true for the HQPlayer driver (control_id)
  - [+] isSelfManagedDriver > true for a renderer cast even when re-badged (display != routing)
  - [+] isSelfManagedDriver > false for local MPD playback
  - [+] isSelfManagedDriver > falls back to source_id when control_id is absent (legacy state)
  - [+] isSelfManagedDriver > false for null/empty
  - [+] applySeekGuard > passes the state through when no seek is pending
  - [+] applySeekGuard > holds the target while a stale position arrives
  - [+] applySeekGuard > releases as soon as the backend position reaches the target
  - [+] applySeekGuard > expires so a refused seek cannot freeze the bar
  - [+] applySeekGuard > releases on a track change instead of holding the old target
  - [+] applySeekGuard > treats a missing elapsed as position zero, not as arrival
  - [+] applySeekGuard > does not mutate the incoming state object
  - [+] applySeekGuard > tolerates a small drift as arrival rather than fighting the backend
  - [+] activeOutput > picks the entry named by active_output_id
  - [+] activeOutput > falls back to the active flag when no id is given
  - [+] activeOutput > returns null when there are no outputs
  - [+] shownOutput > is the output each plays on, beside a upnp_renderer that holds a paused track
  - [+] shownOutput > is the output each plays on, beside a cast_renderer that holds a paused track
  - [+] shownOutput > is the output each plays on, beside a airplay_renderer that holds a paused track
  - [+] shownOutput > is the box's own for a player that does not say where it plays: a Roon zone of this box
  - [+] shownOutput > is the active output while nothing is in the player: where the queue would play
  - [+] shownOutput > is none for an output the state does not list: the name the core gives is read
  - [+] Roon in another room > names its zone, and says nothing of it that is true of the box's DAC, idle and in error
  - [+] Roon in another room > names its zone, and says nothing of it that is true of a speaker chosen for the queue, asleep
  - [+] Roon in another room > names its zone, and says nothing of it that is true of no output yet
  - [+] Roon in another room > is the box's own output as soon as Roon plays on the box
  - [+] Roon in another room > leaves the box's own report to whoever asks for it: the toast of a blocked play
  - [+] Roon in another room > names a zone Roon gives no name to
  - [+] outputLabel > names the active output
  - [+] outputLabel > names a selected output that is stopped, instead of claiming none is selected
  - [+] outputLabel > falls back to the flat label, then to a placeholder
  - [+] outputHeading > heads the box's own converter as the DAC
  - [+] outputHeading > heads a speaker of type upnp_renderer "Output": the name under it says which speaker it is
  - [+] outputHeading > heads a speaker of type cast_renderer "Output": the name under it says which speaker it is
  - [+] outputHeading > heads a speaker of type airplay_renderer "Output": the name under it says which speaker it is
  - [+] outputHeading > heads a selected speaker that is stopped the same way
  - [+] outputHeading > heads an unknown output as before
  - [+] isOutputStopped > is true for a selected output sitting idle
  - [+] isOutputStopped > is false while it plays or pauses
  - [+] isOutputStopped > is false when the state is unknown — never inferred from a missing item
  - [+] activeOutputError > reads the error of the output designated by active_output_id
  - [+] activeOutputError > returns the message when the active output is the failing one
  - [+] outputErrorLabel > says a qobuz track is Pro on a Starter box
  - [+] outputErrorLabel > says a tidal track is Pro on a Starter box
  - [+] outputErrorLabel > says a highresaudio track is Pro on a Starter box
  - [+] outputErrorLabel > says it of the track on a box with Pro: the service itself refused it
  - [+] outputErrorLabel > says nothing of Pro while the licence is not read
  - [+] outputErrorLabel > says nothing of Pro for a refusal that is not a relay, nor for a relay that did not refuse
  - [+] outputErrorLabel > says a track that could not be reached of the track, not of the output
  - [+] outputErrorLabel > says the same of a name that does not resolve or an address that does not answer
  - [+] outputErrorLabel > keeps an output that fails an output
  - [+] outputErrorLabel > shows the core's sentence for a track a service could not provide
  - [+] outputErrorLabel > still names a busy device, and falls back for the rest
  - [+] isOutputUnreachable > is true for a selected speaker that cannot be contacted
  - [+] isOutputUnreachable > is false when it answers
  - [+] isOutputUnreachable > is false when the backend does not send the flag
  - [+] seekRefusalRollback > restores the pre-seek position on a 503 for the same track
  - [+] seekRefusalRollback > does nothing on other statuses — the seek may in fact have landed
  - [+] seekRefusalRollback > does nothing once the track has changed — the anchor belongs to another song
  - [+] seekRefusalRollback > does nothing without a seek in flight or without an anchor
  - [+] toggleRefusalRollback > restores the pre-flip transport state on a 503 for the same track
  - [+] toggleRefusalRollback > restores it on a 403 too: refused for want of Pro, before anything was sent
  - [+] toggleRefusalRollback > does nothing on other statuses — the toggle may in fact have landed
  - [+] toggleRefusalRollback > does nothing once the track has changed
  - [+] toggleRefusalRollback > does nothing without an anchor
  - [+] applyVolumeGuard > passes the state through when no change is pending
  - [+] applyVolumeGuard > holds the target while a level the finger already left arrives
  - [+] applyVolumeGuard > releases on the exact target
  - [+] applyVolumeGuard > does not accept a neighbouring level as the destination
  - [+] applyVolumeGuard > expires so a refused level cannot freeze the slider
  - [+] applyVolumeGuard > releases when the source changes — the volume is someone else's now
  - [+] applyVolumeGuard > leaves the incoming object untouched while holding
  - [+] hiResLabel > labels DSD by its level, MQA, and a rate from 88.2 kHz
  - [+] hiResLabel > labels nothing under 88.2 kHz, or without a format
  - [+] hiResLabel > never labels a lossy stream, whatever its rate
  - [+] playKey > is the source, and the zone Roon plays in
  - [+] playKey > is the same from one track to the next, and through a pause
  - [+] playKey > is null while nothing is in the player
  - [+] resolutionLabel > writes bits and rate as the signal path does, a decimal kept where there is one
  - [+] resolutionLabel > writes nothing when either is unknown
  - [+] playPauseIntent > pauses what the screen shows playing, plays everything else
  - [+] volumeActsOnDsd > is what the core says
  - [+] volumeActsOnDsd > falls back to the self-managed drivers when the core does not say it
  - [+] showsVolumeControl and showsDsdLock — the slider or the padlock > a PCM track shows the slider of a player that can set a volume, never the lock
  - [+] showsVolumeControl and showsDsdLock — the slider or the padlock > a DSD track MPD leaves alone shows the lock in place of the slider
  - [+] showsVolumeControl and showsDsdLock — the slider or the padlock > a DSD track MPD turns into PCM before its volume keeps the slider
  - [+] showsVolumeControl and showsDsdLock — the slider or the padlock > the full-screen player passes its format object
  - [+] showsVolumeControl and showsDsdLock — the slider or the padlock > a player that cannot set a volume shows no slider, and still the lock on DSD
  - [+] isNetworkSpeakerOutput > { type: 'upnp_renderer' } → true
  - [+] isNetworkSpeakerOutput > { type: 'cast_renderer' } → true
  - [+] isNetworkSpeakerOutput > { type: 'airplay_renderer' } → true
  - [+] isNetworkSpeakerOutput > { type: 'local' } → false
  - [+] isNetworkSpeakerOutput > { type: 'mpd_output' } → false
  - [+] isNetworkSpeakerOutput > null → false
  - [+] isNetworkSpeakerOutput > undefined → false
  - [+] isNetworkSpeakerOutput > a Cast speaker manages DSD and volume in its own chain, as a UPnP renderer does
  - [+] isNetworkSpeakerOutput > so does an AirPlay speaker: every network speaker, as the core counts them
  - [+] formatLabel > writes a PCM track as its codec, bit depth and rate
  - [+] formatLabel > writes a DSD track as its level alone: its rate is in the name
  - [+] formatLabel > writes a lossy stream as its codec and bitrate: it has no bit depth to give
  - [+] formatLabel > says nothing of a format not known
  - [+] sourceDiffusion > reads each engine by its own entry
  - [+] sourceDiffusion > says nothing of an engine at rest, stopped, missing or unnamed
  - [+] chainLine > names the two ends of the path, the state and the format
  - [+] chainLine > follows the player paused too: it is still in the player
  - [+] chainLine > names HQPlayer in between when the sound goes through it, by a short name
  - [+] chainLine > names HQPlayer once when the path starts with it
  - [+] chainLine > ends on HQPlayer when its sound comes out elsewhere
  - [+] chainLine > ends on the network speaker or the Roon zone the sound reaches
  - [+] chainLine > says "unreachable" while the output it plays on, or would, cannot be reached
  - [+] chainLine > says nothing of the queue's output at rest when the page names a Roon zone instead
  - [+] chainLine > says nothing of the queue's output either while Roon plays in another room
  - [+] chainLine > names where the player plays, not the page's Roon zone, while something is in it
  - [+] chainLine > with nothing in the player, names the source chosen and where the queue would play
  - [+] chainLine > takes the output the page knows better at rest: a Roon zone
  - [+] chainLine > names where the source chosen would play, not the Roon zone the state names at rest
  - [+] chainLine > falls back on the flat output label, then on the source alone
  - [+] chainLine > is null when there is nothing to name
  - [+] chainLine > with something in the player and no path, names what the player names, in its state
  - [+] chainLine > takes no name the player gives once it has stopped

**js/private-members.test.js**

  - [+] private members — each one a script uses is defined > in every script of the app (0.27s)
  - [+] private members — each one a script uses is defined > reads a call, a bound method and a listener whose method is missing — and nothing in a comment
  - [+] private members — each one a script uses is defined > counts what a class inherits from a module of the app, and its fields

**js/pro-tint.test.js**

  - [+] the Pro tint > is taken from the brand colour, on a light surface and on a dark one
  - [+] the Pro tint > takes no state colour
  - [+] the surfaces the Pro edition locks wear it > a locked tab
  - [+] the surfaces the Pro edition locks wear it > the card standing in for a Pro feature
  - [+] the surfaces the Pro edition locks wear it > a Pro source's own card
  - [+] the surfaces the Pro edition locks wear it > a locked Config tile
  - [+] the surfaces the Pro edition locks wear it > a Pro source's chip in the search
  - [+] the surfaces the Pro edition locks wear it > an output a Starter box cannot switch to
  - [+] the surfaces the Pro edition locks wear it > a queued track a Starter box will skip
  - [+] the surfaces the Pro edition locks wear it > the track playing, when it is one
  - [+] the surfaces the Pro edition locks wear it > the player's next track, when it is one
  - [+] the surfaces the Pro edition locks wear it > deepens on hover where a tap does something
  - [+] the padlock of a search chip > keeps off the name: the chip is a flex box, which drops the space before it

**js/push-manager.test.js**

  - [+] push-manager — turning notifications on > subscribes, then has the box send this device the test notification (0.02s)
  - [+] push-manager — turning notifications on > is unavailable where the browser has no push — over HTTP, or an iPhone tab
  - [+] push-manager — turning notifications on > waits for a worker still installing — a first visit — rather than call it unavailable (0.05s)
  - [+] push-manager — turning notifications on > calls it unavailable once a worker that never comes has been waited for
  - [+] push-manager — turning notifications on > says notifications are blocked, before asking the box anything
  - [+] push-manager — turning notifications on > says notifications are blocked when the prompt is refused
  - [+] push-manager — turning notifications on > says the box has no keys
  - [+] push-manager — turning notifications on > subscribes with the key the box gave
  - [+] push-manager — turning notifications on > says the box gave a key that cannot be read, rather than blame the browser
  - [+] push-manager — turning notifications on > says the box did not answer
  - [+] push-manager — turning notifications on > says the browser's own notification service failed it
  - [+] push-manager — turning notifications on > undoes the browser subscription the box refused
  - [+] push-manager — turning notifications on > undoes both sides when the test notification does not go out, in the box's words
  - [+] push-manager — turning notifications on > keeps the subscription on a core too old to have the test, and says it was not tested
  - [+] push-manager — turning notifications on > undoes it on the test route's own 404 — the box does not know this device
  - [+] push-manager — turning notifications off > undoes the subscription, and tells the box which one
  - [+] push-manager — turning notifications off > is off even when the box does not hear of it: nothing can reach the device (0.01s)
  - [+] push-manager — turning notifications off > stays on when the browser cannot undo it, and says so
  - [+] push-manager — this device's endpoint > is the subscription's
  - [+] push-manager — this device's endpoint > is none when not subscribed
  - [+] push-manager — this device's endpoint > is none where push does not exist

**js/pwa-manager.test.js**

  - [+] snapshots are coalesced instead of written on every event > writes once for a burst on the same key
  - [+] snapshots are coalesced instead of written on every event > keeps the last value, not the first
  - [+] snapshots are coalesced instead of written on every event > writes every distinct key in the same pass
  - [+] snapshots are coalesced instead of written on every event > dates a snapshot when it was taken, not when it was written
  - [+] snapshots are coalesced instead of written on every event > starts a new window after a flush
  - [+] nothing queued is lost when the app is put away > writes immediately rather than waiting out the window
  - [+] nothing queued is lost when the app is put away > does not write the same value twice when the timer then fires
  - [+] nothing queued is lost when the app is put away > survives a storage quota error without dropping the rest
  - [+] a reading is served from the queue while it waits there > hands back the queued value, not the older stored one
  - [+] a reading is served from the queue while it waits there > falls back to storage once the queue is empty

**js/radius-tokens.test.js**

  - [+] the theme entries that replaced literal radii > default to the literal each one replaced, so other themes keep their look
  - [+] the theme entries that replaced literal radii > are the only radius the converted elements read
  - [+] minimal: one 2px radius > sets every step to 2px, the fourth included
  - [+] minimal: one 2px radius > sets the converted elements and the badges to 2px
  - [+] minimal: one 2px radius > leaves the pull tab at its own radius
  - [+] the mini player's origin badge is the output badge's twin > shares one rule with the output badge
  - [+] the mini player's origin badge is the output badge's twin > gets no look of its own in the player stylesheet
  - [+] the mini player's origin badge is the output badge's twin > shows no HIGHRESAUDIO logo, which stretched the badge beside the output one
  - [+] the mini player's origin badge is the output badge's twin > defaults the badge radius to the output badge own small radius

**js/real-buttons.test.js**

  - [+] what acts as a button is a <button> > role="button" sits on the element that cannot be a button, and nowhere else (0.04s)
  - [+] the check > recognises an exception by the whole name of its class

**js/service-focus.test.js**

  - [+] service-focus > keeps the unit asked for, tells a page already built, and opens the Services tab (0.02s)
  - [+] service-focus > keeps it already when the page is told: the event reads it
  - [+] service-focus > hands it once: a tile is shown once
  - [+] service-focus > keeps the last one asked for
  - [+] service-focus > asks nothing without a unit
  - [+] service-focus > keeps the request without a tab bar to open
  - [+] service-focus — a request the page never took expires > still holds it at the end of the delay
  - [+] service-focus — a request the page never took expires > drops it past the delay: a list that comes late shows no tile
  - [+] service-focus — a request the page never took expires > counts the delay from the last request
  - [+] service-focus — a request the page never took expires > leaves the page far more time than the 341 ms measured

**js/session-boot.test.js**

  - [+] a launch with no session > leaves for the sign-in page, replacing this one in the history
  - [+] a launch with no session > saves where to come back, as requireAuth() does
  - [+] a launch with no session > keeps the view the app was opened on
  - [+] a launch with no session > leaves with an expired session too
  - [+] a launch with no session > leaves with a user it cannot read, as initAuth() drops it — else the app left once loaded
  - [+] a launch with no session > leaves with a session missing its user or its expiry
  - [+] a launch with a session > stays, the session kept in localStorage ("remember me")
  - [+] a launch with a session > stays, the session kept in sessionStorage
  - [+] a launch with a session > reads sessionStorage only when localStorage holds no token, as initAuth() does
  - [+] the same session as js/auth.js > the same three keys
  - [+] the same session as js/auth.js > the same trace as requireAuth(), where to come back, its query and view included
  - [+] where it runs > in the app page's <head>, after the theme, before the body
  - [+] where it runs > a plain script — a module would run after the first paint
  - [+] where it runs > not on the sign-in page, which it leads to

**js/session-client.test.js**

  - [+] a request carries the session, and no key > sends the session as a bearer token (0.04s)
  - [+] a request carries the session, and no key > sends nothing of the kind without a session
  - [+] a request carries the session, and no key > uploads with the session, and no key
  - [+] an event stream carries the session in its address > puts the session in the address, and no key
  - [+] an event stream carries the session in its address > forwards the parameters it is given, the empty ones left out
  - [+] an event stream carries the session in its address > gives no address without a session
  - [+] an event stream carries the session in its address > opens no player stream from the store without a session (0.02s)
  - [+] an event stream carries the session in its address > opens no dashboard worker without a session, and keeps the caller sequence alive
  - [+] a cover carries no credential > is the cover path alone, session or not
  - [+] a cover carries no credential > is empty without a cover

**js/sizes.test.js**

  - [+] the type scale is one closed scale > declares seven steps, in one place
  - [+] the type scale is one closed scale > gives every step a different value
  - [+] the type scale is one closed scale > orders the steps by their names
  - [+] the type scale is one closed scale > names no step it does not declare (0.03s)
  - [+] sizes come from the scale > finds the sources
  - [+] sizes come from the scale > writes no size as a value, unless it says why (0.03s)
  - [+] sizes come from the scale > is documented with the values it actually has
  - [+] sizes come from the scale > leaves the pipeline diagram off the scale
  - [+] sizes come from the scale > keeps the touch-field size a literal
  - [+] sizes come from the scale > reserves the smallest step for labels, not for read text
  - [+] every card title is one size > finds the card titles
  - [+] every card title is one size > sizes them on the title step only

**js/splash-boot.test.js**

  - [+] shown at a launch of the installed app > on an iPhone's home screen (navigator.standalone)
  - [+] shown at a launch of the installed app > elsewhere (display-mode: standalone)
  - [+] not shown > in a browser tab — it was painted there for ~0.1 s
  - [+] not shown > on a reload: the app's own after an update, or the user's
  - [+] not shown > on the page a sign-out or a sign-in opens: the same opening of the app
  - [+] the mark a leaving page leaves > is the key skipNextSplash() writes
  - [+] the mark a leaving page leaves > counts once: the page after shows its screen again
  - [+] the mark a leaving page leaves > is forgotten even where it does not matter — a tab, a reload
  - [+] the mark a leaving page leaves > no longer counts after a while: left by a navigation that never happened, it would hide a later launch's
  - [+] the mark a leaving page leaves > a storage that refuses (a private mode) shows the screen
  - [+] where it runs > in index.html's <head>, after the theme, before the body
  - [+] where it runs > in login.html's <head>, after the theme, before the body
  - [+] where it runs > a plain script — a module would run after the first paint

**js/splash-screen.test.js**

  - [+] what the splash screen shows > the app's icon at 96px, its name and the landing's line — no drawn key any more
  - [+] what the splash screen shows > on the theme's tokens, no colour written as a value
  - [+] what the splash screen shows > those of the theme the launch images are painted from, whatever the user's
  - [+] how the splash screen moves > lets the wave stop short of the name: 22px past a 96px icon, 32px to the name
  - [+] how the splash screen moves > keeps moving with the app's Animations setting off — the user's choice
  - [+] how the splash screen moves > moves nothing under the device's Reduce motion: no entrance, no wave
  - [+] how the splash screen moves > pulses the icon's light instead, in light only — it stood still, and showed nothing going on
  - [+] how the splash screen moves > moves in CSS only: the heartbeat drawn frame by frame in JavaScript is gone
  - [+] when the splash screen goes > stays for the entrance and one whole wave: at 0.7 s it was gone before the wave was seen (0.01s)
  - [+] when the splash screen goes > fades once the document is ready and the minimum has passed
  - [+] when the splash screen goes > counts from when the screen starts moving, not from the navigation's start
  - [+] when the splash screen goes > is taken out of the page where public/splash-boot.js did not show it
  - [+] when the splash screen goes > leaves the page once its own fade has ended
  - [+] when the splash screen goes > not on a child's transition, which bubbles up to it (0.01s)
  - [+] when the splash screen goes > leaves anyway when its fade never says it ended — its waves would run on, unseen
  - [+] when the splash screen goes > gives the fade time to end before that: 400ms, and 150ms under Reduce motion
  - [+] where the splash screen is > on the sign-in page too, the same markup: a launch with no session lands there
  - [+] where the splash screen is > the same size there: it uses no step the sign-in page redefines for itself
  - [+] where the splash screen is > started by each page's script — imported first, run once the module's imports have loaded
  - [+] where the splash screen is > painted only where public/splash-boot.js says so — never in a tab, even for an instant
  - [+] once per opening of the app > a page about to leave for the other one marks the next as skipped, with the time
  - [+] once per opening of the app > a sign-out, on the way to the sign-in page
  - [+] once per opening of the app > a sign-in, on the way to the app
  - [+] iOS's launch images > — index.html — one per declared screen, at that screen's size (0.03s)
  - [+] iOS's launch images > — login.html — one per declared screen, at that screen's size
  - [+] iOS's launch images > are the plain ground the entrance starts from — the default theme's dark ground, nothing on it (0.07s)
  - [+] iOS's launch images > the script reads a screen's size from its media query, landscape included
  - [+] iOS's launch images > the script writes one colour, in one grey channel when it is a grey
  - [+] iOS's launch images > the script reads the default theme's dark ground

**js/sse.test.js**

  - [+] network speaker status routing > renderer_status reaches the page as renderer-status-update, payload untouched
  - [+] network speaker status routing > cast_renderer_status reaches the page as cast-renderer-status-update, payload untouched
  - [+] network speaker status routing > airplay_renderer_status reaches the page as airplay-renderer-status-update, payload untouched
  - [+] Roon's zones routing > reach the page with every zone, none included
  - [+] services_metrics routing > emits the whole event, envelope included
  - [+] services_metrics routing > still emits one event per service, unchanged
  - [+] services_metrics routing > emits the envelope before the per-service events
  - [+] services_metrics routing > carries a true memory_accounting through as well
  - [+] services_metrics routing > emits the envelope even when the event lists no service
  - [+] services_metrics routing > delivers one event per throttle window, not one per subscriber
  - [+] worker errors > routes nothing when the worker reports an error
  - [+] worker errors > names a dropped connection instead of logging undefined
  - [+] worker errors > asks about the session when the stream fails
  - [+] the worker sends errors in the shape the page reads > sees every error path in the file
  - [+] the worker sends errors in the shape the page reads > never posts an error without an error field
  - [+] the worker sends errors in the shape the page reads > does not route an error through the generic forward helper
  - [+] a new session token > reconnects the open stream with it
  - [+] a new session token > leaves the stream of a hidden tab closed
  - [+] closing the stream > does nothing before the stream was opened
  - [+] closing the stream > asks the worker to close its stream
  - [+] closing the stream > keeps the worker: a page that stays after all gets its stream back through it
  - [+] closing the stream > is what the app runs on its way out
  - [+] the worker and the page know the same events > finds both lists
  - [+] the worker and the page know the same events > has the worker listen to every event the page routes
  - [+] the worker and the page know the same events > has the page route every event the worker forwards
  - [+] usb_drive routing > shows the core's notice whatever page is open
  - [+] hqplayer_queue routing > shows the core's notice whatever page is open, and tells an open queue

**js/state-colours.test.js**

  - [+] colour kept for states > — START, ACTIVATE — reads its role, whose default is the colour it had
  - [+] colour kept for states > — their words — reads its role, whose default is the colour it had
  - [+] colour kept for states > — a confirming button — reads its role, whose default is the colour it had
  - [+] colour kept for states > — its words — reads its role, whose default is the colour it had
  - [+] colour kept for states > — a plain action written as a badge — reads its role, whose default is the colour it had
  - [+] colour kept for states > — its words — reads its role, whose default is the colour it had
  - [+] colour kept for states > — the orange one — reads its role, whose default is the colour it had
  - [+] colour kept for states > — its words — reads its role, whose default is the colour it had
  - [+] colour kept for states > — a service's figure at rest — reads its role, whose default is the colour it had
  - [+] colour kept for states > — the running share of a health bar — reads its role, whose default is the colour it had
  - [+] colour kept for states > — "1 running" — reads its role, whose default is the colour it had
  - [+] colour kept for states > — the stripe of a critical service — reads its role, whose default is the colour it had
  - [+] colour kept for states > — its CRITICAL tag — reads its role, whose default is the colour it had
  - [+] colour kept for states > — the tag's tint — reads its role, whose default is the colour it had
  - [+] colour kept for states > — a profile's critical services — reads its role, whose default is the colour it had
  - [+] colour kept for states > — their stripe — reads its role, whose default is the colour it had
  - [+] colour kept for states > — the stripe of an installed package — reads its role, whose default is the colour it had
  - [+] colour kept for states > is set by Minimal, every role in a text colour, stated once for both modes
  - [+] colour kept for states > — the latency histogram under 200 µs — reads its roles, whose defaults are the colours it had
  - [+] colour kept for states > — the latency histogram — gets #rrggbb in every theme and mode: an alpha is appended
  - [+] colour kept for states > is left to its semantic colour by every other theme
  - [+] the components wear the classes these rules read > — js/components/molecules/ag-service-card.js — tags a critical service with .critical-tag
  - [+] the components wear the classes these rules read > — js/components/molecules/ag-config-card.js — tags a critical service with .critical-tag
  - [+] the components wear the classes these rules read > — js/components/molecules/ag-systemd-card.js — tags a critical service with .critical-tag
  - [+] the components wear the classes these rules read > marks the four plain actions of a tab's title as .action-tag
  - [+] the components wear the classes these rules read > leaves no green or orange action badge without .action-tag, anywhere — the phone's CONFIG was missed once (0.04s)
  - [+] the components wear the classes these rules read > draws UPDATE ALL in orange in every theme: updates are waiting, nothing failed (user's choice)

**js/static-assets.test.js**

  - [+] the app shell lists files the box actually serves > finds the list
  - [+] the app shell lists files the box actually serves > ships every same-origin entry it promises to precache
  - [+] the app shell lists files the box actually serves > ships every image the service worker names elsewhere
  - [+] the marks the library shows exist too > finds the marks
  - [+] the marks the library shows exist too > ships every file they name, in both variants
  - [+] the marks the library shows exist too > gives each mark a light and a dark variant
  - [+] the app icon is declared once and reserved everywhere > declares one size
  - [+] the app icon is declared once and reserved everywhere > reserves that size at every call-site that renders it inline
  - [+] the manifest points at icons that exist > declares some
  - [+] the manifest points at icons that exist > ships every one of them
  - [+] the manifest points at icons that exist > offers a square icon for every purpose it declares

**js/stats-colours.test.js**

  - [+] the Stats view's ordered steps > — .lib-stats-q--dsd — fills with its role and edges with it
  - [+] the Stats view's ordered steps > — .lib-stats-q--hires — fills with its role and edges with it
  - [+] the Stats view's ordered steps > — .lib-stats-q--cd — fills with its role and edges with it
  - [+] the Stats view's ordered steps > — .lib-stats-q--lossy — fills with its role and edges with it
  - [+] the Stats view's ordered steps > — .lib-stats-heat--1 — fills with its role and edges with it
  - [+] the Stats view's ordered steps > — .lib-stats-heat--2 — fills with its role and edges with it
  - [+] the Stats view's ordered steps > — .lib-stats-heat--3 — fills with its role and edges with it
  - [+] the Stats view's ordered steps > — .lib-stats-heat--4 — fills with its role and edges with it
  - [+] the Stats view's ordered steps > defaults to the steps of the text colour they drew, solid and without an edge
  - [+] the Stats view's ordered steps > draws them in Minimal as the latency histogram's four classes, each stated once
  - [+] the Stats view's ordered steps > is set nowhere else, and its defaults are stated once

**js/status-dot.test.js**

  - [+] no status dot glows > .service-state-dot.up is green and flat
  - [+] no status dot glows > .profile-status-dot.up is green and flat
  - [+] no status dot glows > .connection-dot-large.connected is green and flat
  - [+] no status dot glows > .lib-queue-lbl::before is green and flat
  - [+] no status dot glows > has no glow when orange either
  - [+] no status dot glows > is red, steady and flat when failed
  - [+] no status dot glows > is orange, steady and flat when what was chosen does not answer
  - [+] no status dot glows > blinks by opacity alone
  - [+] no status dot glows > is flat in the pipeline node panel too

**js/sw.test.js**

  - [+] immutable assets are served from the cache, whatever their hash spells > serves /assets/main-Di28GOqk.js from the cache without touching the network
  - [+] immutable assets are served from the cache, whatever their hash spells > serves /assets/nowplaying-1_u92sT-.js from the cache without touching the network
  - [+] immutable assets are served from the cache, whatever their hash spells > serves /assets/webauthn-_7fd-y_O.js from the cache without touching the network
  - [+] immutable assets are served from the cache, whatever their hash spells > serves /assets/inter-latin-Dx4kXJAl.woff2 from the cache without touching the network
  - [+] immutable assets are served from the cache, whatever their hash spells > serves /assets/webauthn-Cg0gqqmA.css from the cache without touching the network
  - [+] immutable assets are served from the cache, whatever their hash spells > does not rewrite the precached entry for /assets/main-Di28GOqk.js on every load
  - [+] immutable assets are served from the cache, whatever their hash spells > does not rewrite the precached entry for /assets/nowplaying-1_u92sT-.js on every load
  - [+] immutable assets are served from the cache, whatever their hash spells > does not rewrite the precached entry for /assets/webauthn-_7fd-y_O.js on every load
  - [+] immutable assets are served from the cache, whatever their hash spells > does not rewrite the precached entry for /assets/inter-latin-Dx4kXJAl.woff2 on every load
  - [+] immutable assets are served from the cache, whatever their hash spells > does not rewrite the precached entry for /assets/webauthn-Cg0gqqmA.css on every load
  - [+] immutable assets are served from the cache, whatever their hash spells > does not claim a third party's /assets/ as its own
  - [+] the shell can start offline right after an update > precaches /js/sse-worker.js
  - [+] the shell can start offline right after an update > precaches /theme-boot.js
  - [+] the shell can start offline right after an update > precaches /session-boot.js
  - [+] the shell can start offline right after an update > precaches /splash-boot.js
  - [+] the shell can start offline right after an update > precaches /holiday-boot.js
  - [+] the shell can start offline right after an update > still serves /js/sse-worker.js when the network is gone
  - [+] the shell can start offline right after an update > still serves /theme-boot.js when the network is gone
  - [+] the shell can start offline right after an update > still serves /session-boot.js when the network is gone
  - [+] the shell can start offline right after an update > still serves /splash-boot.js when the network is gone
  - [+] the shell can start offline right after an update > still serves /holiday-boot.js when the network is gone
  - [+] the shell can start offline right after an update > refuses a shell entry that the box does not ship
  - [+] unhashed static files ride on the cache rename, not on revalidation > asks the network once for /pics/qobuz.webp, then never again
  - [+] unhashed static files ride on the cache rename, not on revalidation > asks the network once for /pics/splash/apple-splash-1125-2436.png, then never again
  - [+] unhashed static files ride on the cache rename, not on revalidation > asks the network once for /theme-boot.js, then never again
  - [+] unhashed static files ride on the cache rename, not on revalidation > asks the network once for /session-boot.js, then never again
  - [+] unhashed static files ride on the cache rename, not on revalidation > asks the network once for /splash-boot.js, then never again
  - [+] unhashed static files ride on the cache rename, not on revalidation > asks the network once for /holiday-boot.js, then never again
  - [+] unhashed static files ride on the cache rename, not on revalidation > asks the network once for /pics/halloween/spider.svg, then never again
  - [+] unhashed static files ride on the cache rename, not on revalidation > asks the network once for /docs/manual/README.md, then never again
  - [+] unhashed static files ride on the cache rename, not on revalidation > asks the network once for /docs/manual/04-listening.md, then never again
  - [+] unhashed static files ride on the cache rename, not on revalidation > asks the network once for /docs/manual/images/ios-fullscreen.webp, then never again
  - [+] unhashed static files ride on the cache rename, not on revalidation > treats /fonts/ as ordinary — the woff2 are hashed into /assets/
  - [+] activating a new version sweeps only this file's caches > deletes the previous version and leaves anything else alone
  - [+] a notification raises the window that is already open > focuses the interface on a box reached at an address
  - [+] a notification raises the window that is already open > steers the open interface to another page rather than stacking one
  - [+] a notification raises the window that is already open > still focuses when navigate() refuses, instead of doing nothing
  - [+] a notification raises the window that is already open > ignores a window belonging to another site
  - [+] a notification raises the window that is already open > opens nothing when the notification was dismissed
  - [+] the app icon counts the notifications that arrived out of sight > adds one per notification while the app is out of sight (0.01s)
  - [+] the app icon counts the notifications that arrived out of sight > keeps the count when the worker is stopped between two pushes
  - [+] the app icon counts the notifications that arrived out of sight > counts two pushes landing together as two
  - [+] the app icon counts the notifications that arrived out of sight > changes the count one push at a time, however many land together
  - [+] the app icon counts the notifications that arrived out of sight > counts right with two workers at once, which no queue of one can order
  - [+] the app icon counts the notifications that arrived out of sight > opens the store again when the first open fails, as on an iPhone just woken
  - [+] the app icon counts the notifications that arrived out of sight > gives up a change that fails twice, and still gives the next one its two tries
  - [+] the app icon counts the notifications that arrived out of sight > does not count a notification that arrives with the app on screen
  - [+] the app icon counts the notifications that arrived out of sight > starts again from zero once the page says the app is looked at
  - [+] the app icon counts the notifications that arrived out of sight > keeps the worker awake until the count is back to zero
  - [+] the app icon counts the notifications that arrived out of sight > takes the number off the icon even when the count cannot be kept
  - [+] the app icon counts the notifications that arrived out of sight > counts nothing and writes nothing where an icon carries no number
  - [+] the app icon counts the notifications that arrived out of sight > still shows the notification when the count cannot be kept
  - [+] the offline page reads the same in both copies of it > serves an English offline page
  - [+] the offline page reads the same in both copies of it > writes the brand as markup on both, as the rule says
  - [+] the offline page reads the same in both copies of it > keeps the last-resort string in English too
  - [+] the offline page reads the same in both copies of it > never calls the product anything but its name
  - [+] the file says what the file does > names every strategy it has, and no strategy it does not
  - [+] the file says what the file does > does not describe a revalidation strategy it no longer has
  - [+] the interface's question about the version goes to the box > leaves it to the network, the box down included
  - [+] the interface's question about the version goes to the box > stores nothing of it
  - [+] the interface's question about the version goes to the box > still serves the page itself from the cache when the box is down
  - [+] live streams go straight to the network > leaves /api/player/state?token=t to the network, without a call of its own
  - [+] live streams go straight to the network > leaves /api/sse/dashboard?token=t to the network, without a call of its own
  - [+] live streams go straight to the network > still answers the rest of the API, with the offline marker when the box is gone
  - [+] dynamic data is never served from the cache > answers /api/player/state with the offline marker rather than a stale body
  - [+] dynamic data is never served from the cache > answers /sse/events with the offline marker rather than a stale body
  - [+] dynamic data is never served from the cache > answers /status with the offline marker rather than a stale body
  - [+] dynamic data is never served from the cache > answers /sysinfo/current with the offline marker rather than a stale body
  - [+] dynamic data is never served from the cache > answers /auth/login with the offline marker rather than a stale body
  - [+] dynamic data is never served from the cache > does not mistake a third party's /api/ for the core
  - [+] dynamic data is never served from the cache > does not revalidate a third party's /pics/ in the background

**js/sync-manual.test.js**

  - [+] syncManual > copies the chapters and their figures, and leaves the website's pages out
  - [+] syncManual > replaces what the app held, so a chapter taken out of the manual leaves the app
  - [+] syncManual > updates the copy in place, as a running dev server needs
  - [+] syncManual > takes a figure out of the copy when the manual drops it
  - [+] syncManual > copies the figures only, and drops a figure folder the manual emptied
  - [+] syncManual > tells whether the README carries the trademark notice
  - [+] syncManual > refuses a folder with no table of contents, and touches nothing
  - [+] syncManual > looks for the manual in the site repository beside this one
  - [+] syncManual > reads the manual from AG_MANUAL_SRC when it is set, as an absolute path
  - [+] sync-manual, run as a command > stops a build that would ship without the manual (0.06s)
  - [+] sync-manual, run as a command > stops a build whose README lost the trademark notice, before copying anything (0.06s)
  - [+] sync-manual, run as a command > stops the build too when started through a symbolic link (0.06s)
  - [+] sync-manual, run as a command > only warns in development, where the window then says it cannot load (0.06s)
  - [+] the build scripts carry the manual > copies it before every build, and a missing manual stops the build
  - [+] the build scripts carry the manual > copies it before the development server starts

**js/tab-transition-chrome.test.js**

  - [+] the fixed controls stay above the content while a tab changes > animates the content as a named element, which is why the controls need names too
  - [+] the fixed controls stay above the content while a tab changes > names 'topbar' in the rule of '.topbar'
  - [+] the fixed controls stay above the content while a tab changes > names 'main-tabs' in the rule of '.tabs'
  - [+] the fixed controls stay above the content while a tab changes > names 'tab-sidebar-toggle' in the rule of '.tab-sidebar-toggle'
  - [+] the fixed controls stay above the content while a tab changes > names 'config-panel' in the rule of '.config-modal'
  - [+] the fixed controls stay above the content while a tab changes > names 'config-panel-toggle' in the rule of '.config-panel-toggle'
  - [+] the fixed controls stay above the content while a tab changes > names 'now-playing-bar' in the rule of '.now-playing-bar'
  - [+] the fixed controls stay above the content while a tab changes > names 'offline-banner' in the rule of '.offline-banner'
  - [+] the fixed controls stay above the content while a tab changes > names 'toast-container' in the rule of '.toast-container'
  - [+] the fixed controls stay above the content while a tab changes > names 'pwa-install-banner' in the rule of '.pwa-install-banner'
  - [+] the fixed controls stay above the content while a tab changes > names both buttons that stand for the folded mini-player
  - [+] the fixed controls stay above the content while a tab changes > shows 'topbar' live and still, with no picture from before the change
  - [+] the fixed controls stay above the content while a tab changes > shows 'main-tabs' live and still, with no picture from before the change
  - [+] the fixed controls stay above the content while a tab changes > shows 'tab-sidebar-toggle' live and still, with no picture from before the change
  - [+] the fixed controls stay above the content while a tab changes > shows 'config-panel' live and still, with no picture from before the change
  - [+] the fixed controls stay above the content while a tab changes > shows 'config-panel-toggle' live and still, with no picture from before the change
  - [+] the fixed controls stay above the content while a tab changes > shows 'now-playing-bar' live and still, with no picture from before the change
  - [+] the fixed controls stay above the content while a tab changes > shows 'offline-banner' live and still, with no picture from before the change
  - [+] the fixed controls stay above the content while a tab changes > shows 'toast-container' live and still, with no picture from before the change
  - [+] the fixed controls stay above the content while a tab changes > shows 'pwa-install-banner' live and still, with no picture from before the change
  - [+] the fixed controls stay above the content while a tab changes > shows 'now-playing-pull-tab' live and still, with no picture from before the change
  - [+] the fixed controls stay above the content while a tab changes > shows 'now-playing-restore' live and still, with no picture from before the change
  - [+] the fixed controls stay above the content while a tab changes > gives the class of 'topbar' to one element only
  - [+] the fixed controls stay above the content while a tab changes > gives the class of 'main-tabs' to one element only
  - [+] the fixed controls stay above the content while a tab changes > gives the class of 'tab-sidebar-toggle' to one element only
  - [+] the fixed controls stay above the content while a tab changes > gives the class of 'config-panel' to one element only (0.01s)
  - [+] the fixed controls stay above the content while a tab changes > gives the class of 'config-panel-toggle' to one element only
  - [+] the fixed controls stay above the content while a tab changes > gives the class of 'now-playing-bar' to one element only
  - [+] the fixed controls stay above the content while a tab changes > gives the class of 'offline-banner' to one element only
  - [+] the fixed controls stay above the content while a tab changes > gives the class of 'toast-container' to one element only
  - [+] the fixed controls stay above the content while a tab changes > gives the class of 'pwa-install-banner' to one element only
  - [+] the fixed controls stay above the content while a tab changes > draws each component that holds one of them once
  - [+] the fixed controls stay above the content while a tab changes > gives no two declarations the same name, anywhere in the app

**js/text-selection.test.js**

  - [+] text selection is off by default > turns selection off on body rather than on a list of elements
  - [+] text selection is off by default > keeps the -webkit- prefix, since nothing prefixes for us
  - [+] text selection is off by default > also suppresses the iOS long-press callout, which is a separate mechanism
  - [+] text selection is off by default > re-enables selection everywhere the user has to copy or type
  - [+] text selection is off by default > never grants the exception to .xterm (0.22s)
  - [+] components in a shadow root carry the rule themselves > declares user-select in every component the body rule cannot reach (0.01s)

**js/theme-boot.test.js**

  - [+] theme boot — reaches the page before the first paint > index.html loads it synchronously, ahead of the stylesheet
  - [+] theme boot — reaches the page before the first paint > index.html allows it under its own CSP
  - [+] theme boot — reaches the page before the first paint > login.html loads it synchronously, ahead of the stylesheet
  - [+] theme boot — reaches the page before the first paint > login.html allows it under its own CSP
  - [+] theme boot — reaches the page before the first paint > is served at a stable path, not fingerprinted into assets/
  - [+] theme boot — reaches the page before the first paint > is precached, so a cold load offline still gets it
  - [+] theme boot — its copies match their source > knows the same themes as the registry
  - [+] theme boot — its copies match their source > falls back to the same theme as common.js
  - [+] theme boot — its copies match their source > reads the keys common.js and the config panel write
  - [+] theme boot — its copies match their source > knows the same appearances as appearance.js
  - [+] theme boot — its copies match their source > paints the browser chrome the colours updateThemeColorMeta would
  - [+] theme boot — its copies match their source > stamps the root element, the only one that exists that early
  - [+] theme boot — its copies match their source > recreates the theme-color meta rather than updating it
  - [+] theme boot — its copies match their source > survives storage being unavailable
  - [+] theme boot — its copies match their source > carries the whole Safari remedy, not just the node swap
  - [+] theme boot — reachable from the interface, and safe there > exposes the routine the appearance switch calls (0.04s)
  - [+] theme boot — reachable from the interface, and safe there > paints the chrome of a theme it knows (0.01s)
  - [+] theme boot — reachable from the interface, and safe there > decides the palette as appearance.js decides it, in every case (0.06s)
  - [+] theme boot — reachable from the interface, and safe there > opens a device that never chose in its own appearance
  - [+] theme boot — reachable from the interface, and safe there > falls back rather than throwing on a theme it does not know

**js/themes.test.js**

  - [+] theme layer — every theme is scoped to itself > minimal.css writes only under its own selector
  - [+] theme layer — every theme is scoped to itself > slate.css writes only under its own selector
  - [+] theme layer — every theme is scoped to itself > gravity.css writes only under its own selector
  - [+] theme layer — a palette applies before any script runs > index.html stamps data-theme in the markup
  - [+] theme layer — a palette applies before any script runs > login.html stamps data-theme in the markup
  - [+] theme layer — a palette applies before any script runs > leaves no colour on :root for a page to fall back to
  - [+] theme layer — no theme depends on another > minimal resolves every token without help from a sibling theme
  - [+] theme layer — no theme depends on another > slate resolves every token without help from a sibling theme (0.02s)
  - [+] theme layer — no theme depends on another > gravity resolves every token without help from a sibling theme (0.01s)
  - [+] theme layer — a token a script reads exists in every theme > finds the tokens scripts read
  - [+] theme layer — a token a script reads exists in every theme > minimal declares every one of them, light and dark (0.02s)
  - [+] theme layer — a token a script reads exists in every theme > slate declares every one of them, light and dark
  - [+] theme layer — a token a script reads exists in every theme > gravity declares every one of them, light and dark

**js/title-spacing.test.js**

  - [+] every title row stands 24px above what follows > gives each kind of row 24px below it
  - [+] every title row stands 24px above what follows > lets no other rule change it, but for a nested row or one alone in its card
  - [+] every title row stands 24px above what follows > lets no title text add to it
  - [+] every title row stands 24px above what follows > adds nothing to it from what follows

**js/toast-calls.test.js**

  - [+] showToast calls — the type comes first > reads the calls of the whole app
  - [+] showToast calls — the type comes first > reads the updates of the "in progress" toasts and the relays too
  - [+] showToast calls — the type comes first > open each call with one of the four types, or a variable known to hold one
  - [+] showToast calls — the type comes first > list no variable that is no longer there

**js/topbar-buttons.test.js**

  - [+] the top bar draws all its buttons alike > still renders the Library button with the generic class
  - [+] the top bar draws all its buttons alike > gives it the settings button's own rule, not a copy of it
  - [+] the top bar draws all its buttons alike > does the same on hover, so it does not fill with a grey box
  - [+] the top bar draws all its buttons alike > leaves the footer's button alone

**js/ui-helpers.test.js**

  - [+] getUserFriendlyError > reads a tagged transport failure, whatever the engine called it
  - [+] getUserFriendlyError > does not turn an untagged TypeError into a connection error
  - [+] getUserFriendlyError > reads a gateway answer the same way net-errors does
  - [+] getUserFriendlyError > survives being handed nothing
  - [+] getUserFriendlyError > maps HTTP 401
  - [+] getUserFriendlyError > shows a 401 the core words itself as it is, never as an API key
  - [+] getUserFriendlyError > maps HTTP 403
  - [+] getUserFriendlyError > maps HTTP 404
  - [+] getUserFriendlyError > maps HTTP 500
  - [+] getUserFriendlyError > returns error.detail when available
  - [+] getUserFriendlyError > returns error.message for unknown errors
  - [+] getUserFriendlyError > returns default for empty error
  - [+] showToast — the type comes first, and a wrong one is said aloud > coerces an unknown type and reports the call (0.05s)
  - [+] showToast — three at most, no twin, said once, a handle for the result > keeps three on screen: a fourth sends the oldest away (0.02s)
  - [+] showToast — three at most, no twin, said once, a handle for the result > sends away the toast said longest ago, not the first on the page (0.02s)
  - [+] showToast — three at most, no twin, said once, a handle for the result > counts an update as said: an operation's result is not the first to go (0.02s)
  - [+] showToast — three at most, no twin, said once, a handle for the result > does not add a toast identical to one on screen: that one starts its time over (0.01s)
  - [+] showToast — three at most, no twin, said once, a handle for the result > adds a toast that differs in its words or its type (0.01s)
  - [+] showToast — three at most, no twin, said once, a handle for the result > says each toast once, an error in the region that interrupts (0.02s)
  - [+] showToast — three at most, no twin, said once, a handle for the result > says both of two toasts that come together — emptying the region dropped the first (0.01s)
  - [+] showToast — three at most, no twin, said once, a handle for the result > keeps the last three lines a region said, no more (0.02s)
  - [+] showToast — three at most, no twin, said once, a handle for the result > has the page say only the line added: its two regions are not atomic
  - [+] showToast — three at most, no twin, said once, a handle for the result > says a notice updated before it shows once, in its new words
  - [+] showToast — three at most, no twin, said once, a handle for the result > keeps an error on screen whatever duration the call gave
  - [+] showToast — three at most, no twin, said once, a handle for the result > returns a handle that turns the notice into its result, in the same toast
  - [+] showToast — three at most, no twin, said once, a handle for the result > shows the result as a new toast when the notice was closed meanwhile
  - [+] showToast — three at most, no twin, said once, a handle for the result > gives each of two calls that share a notice its own outcome
  - [+] showToast — three at most, no twin, said once, a handle for the result > lets a handle follow the toast its update had to show anew
  - [+] showToast — three at most, no twin, said once, a handle for the result > returns a handle that shows nothing on a page without a toast container
  - [+] showPasswordConfirm — field styling contract > styles the field through .form-control, never an inline font-size (0.01s)
  - [+] showPasswordConfirm — field styling contract > keeps the password affordances the browser needs
  - [+] a confirmation that deletes — the option reaches the dialog > showConfirm: destructive only when asked
  - [+] a confirmation that deletes — the option reaches the dialog > showPasswordConfirm: destructive only when asked
  - [+] confirmRemoval — asking before a row leaves its list > names the item and the list, and offers an orange Remove
  - [+] confirmRemoval — asking before a row leaves its list > resolves true on Remove, so the caller goes ahead
  - [+] confirmRemoval — asking before a row leaves its list > adds the note after the question, and only when there is one
  - [+] confirmRemoval — asking before a row leaves its list > shows a name from the network as text, never as markup
  - [+] a string message is shown as text; markup is a Lit template > showConfirm: a string with tags stays text, and the console says so
  - [+] a string message is shown as text; markup is a Lit template > showConfirm: plain text raises nothing
  - [+] a string message is shown as text; markup is a Lit template > showConfirm: a Lit template keeps its markup and shows the name as text
  - [+] a string message is shown as text; markup is a Lit template > showPasswordConfirm: a string with tags stays text
  - [+] showPasswordConfirm — the focus > leaves it to the dialog, which focuses the field once shown: a second timer did it again 50 ms later
  - [+] showPasswordConfirm — dialog contrast > carries the dialog variant so the field is not the colour of the modal
  - [+] downloadBlob — the two details that decide whether a file is written > clicks an anchor that is part of the document
  - [+] downloadBlob — the two details that decide whether a file is written > does not revoke the object URL before returning
  - [+] downloadBlob — the two details that decide whether a file is written > still frees the memory, one turn later
  - [+] downloadBlob — the two details that decide whether a file is written > leaves no anchor behind
  - [+] downloadBlob — the two details that decide whether a file is written > downloadTextFile goes through the same path, with the given type
  - [+] copyToClipboard — a failure is reported, never passed off as a copy > uses the Clipboard API when it accepts
  - [+] copyToClipboard — a failure is reported, never passed off as a copy > falls back to execCommand on plain HTTP, and resolves when it copies
  - [+] copyToClipboard — a failure is reported, never passed off as a copy > rejects when the fallback copies nothing — it returns false, it does not throw

**js/unavailable-tiles.test.js**

  - [+] a tile of missing software > is never faded whole, not even under the pointer
  - [+] a tile of missing software > fades everything but its header and its footer
  - [+] a tile of missing software > fades a profile footer's list of critical services with its body
  - [+] a critical tile of missing software > .service-tile gets back the left edge of its other sides
  - [+] a critical tile of missing software > .profile-tile gets back the left edge of its other sides
  - [+] a critical tile of missing software > .systemd-tile gets back the left edge of its other sides
  - [+] a critical tile of missing software > .config-tile gets back the left edge of its other sides

**js/validation.test.js**

  - [+] validation.js > validateTopologyConfig > posts the topology to the topology validation route
  - [+] validation.js > validateTopologyConfig > returns the validation response verbatim (errors + warnings)
  - [+] validation.js > validateTopologyConfig > rethrows when the API call fails

**js/version.test.js**

  - [+] version propagation (single source: audiogravity.ops/VERSION) > VERSION is a valid semver (1.1.0)
  - [+] version propagation (single source: audiogravity.ops/VERSION) > js/core/config.js UI_VERSION matches VERSION (UI display)
  - [+] version propagation (single source: audiogravity.ops/VERSION) > sw.js CACHE_NAME matches VERSION (PWA cache busting)

**js/webauthn.test.js**

  - [+] loginWithPasskey > short-circuits (NoPasskeyError) without prompting when the username has no passkey
  - [+] loginWithPasskey > prompts and completes when the user has passkeys
  - [+] loginWithPasskey > discoverable flow (no username) still prompts even with empty allowCredentials
  - [+] webauthnFetch — what a refusal and a dead network look like to the caller > carries the status and the core's own sentence on a 401
  - [+] webauthnFetch — what a refusal and a dead network look like to the caller > reads a slowapi rate limit, which is worded under `error`, not `detail`
  - [+] webauthnFetch — what a refusal and a dead network look like to the caller > leaves detail null on a proxy 502 whose body is HTML
  - [+] webauthnFetch — what a refusal and a dead network look like to the caller > tags a transport failure whatever the engine calls it
  - [+] registerPasskey — with a session the core ended > ends the session here too (0.02s)

**js/wordmark.test.js**

  - [+] the wordmark is text, at every call-site > is imported by the stylesheet manifest, so login and the app both get it
  - [+] the wordmark is text, at every call-site > index.html writes the brand as markup, in the shared class
  - [+] the wordmark is text, at every call-site > login.html writes the brand as markup, in the shared class
  - [+] the wordmark is text, at every call-site > js/components/molecules/ag-tabs.js writes the brand as markup, in the shared class
  - [+] the wordmark is text, at every call-site > js/login.js sets the footer credit in the same treatment
  - [+] the wordmark is text, at every call-site > js/components/organisms/ag-footer.js sets the footer credit in the same treatment
  - [+] the wordmark is text, at every call-site > leaves the drawn logo behind everywhere, precache included
  - [+] the mark is styled in one place > sets the landing page treatment on the shared class
  - [+] the mark is styled in one place > inherits its colour rather than declaring one
  - [+] the mark is styled in one place > goes inline in running text, so a link underline reaches it
  - [+] the mark is styled in one place > keeps the mark an inline-block, so a flex parent cannot reach the <sup>
  - [+] the mark is styled in one place > sizes the superscript against the mark, not against the type scale
  - [+] the mark is styled in one place > leaves the call-sites nothing to declare but their size

**js/components/component-imports.test.js**

  - [+] component import graph > every <ag-*> tag used in a component template is imported by that component (0.23s)

**js/components/library-constants.test.js**

  - [+] originBadge > returns null for empty/unknown origin
  - [+] originBadge > maps a known origin to its label and an icon
  - [+] originBadge > uses the explicit name over the generic label
  - [+] originBadge > falls back to the library icon for an unknown but truthy origin
  - [+] originBadge > exposes a label for every mapped origin
  - [+] originBadge > badges "external" properly instead of showing the raw key
  - [+] originBadge > gives "external" its own icon, not the generic fallback
  - [+] originBadgeName — the specific name the core already publishes > hands back the name the payload carries
  - [+] originBadgeName — the specific name the core already publishes > leaves the generic label alone when there is no specific name
  - [+] originBadgeName — the specific name the core already publishes > names HQPlayer when nothing else can be named
  - [+] originBadgeName — the specific name the core already publishes > does not hide the content behind the processor that plays it
  - [+] originBadgeName — the specific name the core already publishes > leaves a third-party renderer as external — AG cannot name it
  - [+] initOriginLabels > merges new origin keys from the backend into ORIGIN_LABELS
  - [+] initOriginLabels > overwrites existing labels with backend values
  - [+] initOriginLabels > keeps static fallbacks intact when the backend is unreachable
  - [+] initOriginLabels > calls GET /player/origins
  - [+] queueSourceLabel — header labels by playing origin > shows the origin label for streams that play over MPD (radio, upnp)
  - [+] queueSourceLabel — header labels by playing origin > keeps the full source label for local library and HIGHRESAUDIO (not "Library"/"HRA")
  - [+] queueSourceLabel — header labels by playing origin > reuses the source label for Qobuz/Tidal (origin and source agree)
  - [+] queueSourceLabel — header labels by playing origin > falls back to the browsed source label when there is no origin
  - [+] queueSourceLabel — header labels by playing origin > falls back to the source label for an unknown origin
  - [+] the radio is a source, and the picker knows it > resolves a playing station to the radio, not to the engine
  - [+] the radio is a source, and the picker knows it > keeps the radio out of the shared search picker, deliberately
  - [+] the radio is a source, and the picker knows it > keeps inputs out of it too — there is no catalogue behind a door
  - [+] resolvePlayingSource — SOURCE vs engine > resolves a Qobuz stream (MPD engine) to the Qobuz browse source, not "Local Library"
  - [+] resolvePlayingSource — SOURCE vs engine > resolves Tidal and HIGHRESAUDIO streams to their own browse source
  - [+] resolvePlayingSource — SOURCE vs engine > keeps a local-file stream on the MPD engine ("Local Library")
  - [+] resolvePlayingSource — SOURCE vs engine > leaves non-MPD engines (Roon) on their own source_id
  - [+] resolvePlayingSource — SOURCE vs engine > still resolves by origin against a core that predates the field
  - [+] resolvePlayingSource — SOURCE vs engine > prefers an explicit origin_name (e.g. UPnP server) for the label
  - [+] resolvePlayingSource — SOURCE vs engine > falls back gracefully for an unknown source
  - [+] normalizeSearchSources > maps a pipeline source to {id,label,group,location,pro}
  - [+] normalizeSearchSources > keeps whether a source is Pro, as the core publishes it, for the padlock
  - [+] normalizeSearchSources > dedups Roon (src_roon + src_mono-sgen → one)
  - [+] normalizeSearchSources > drops mpris receivers (no library API)
  - [+] normalizeSearchSources > drops entries the backend marks as not selectable
  - [+] normalizeSearchSources > keeps sources from a backend that does not send the flag
  - [+] normalizeSearchSources > appends known UPnP servers with their location URL
  - [+] normalizeSearchSources > falls back to "UPnP" label and empty location when missing
  - [+] normalizeSearchSources > does not add the same UPnP server twice
  - [+] normalizeSearchSources > tolerates null/undefined inputs
  - [+] SOURCE_MARKS — a source shown by its mark instead of its name > gives HIGHRESAUDIO a mark, because its owner asked to be shown rather than named
  - [+] SOURCE_MARKS — a source shown by its mark instead of its name > gives Qobuz, Tidal and Roon one too — these logos ARE the name written out
  - [+] SOURCE_MARKS — a source shown by its mark instead of its name > marks every id Roon answers to, not just one of them
  - [+] SOURCE_MARKS — a source shown by its mark instead of its name > src_highresaudio carries both theme variants and the name for anyone the image cannot reach
  - [+] SOURCE_MARKS — a source shown by its mark instead of its name > src_qobuz carries both theme variants and the name for anyone the image cannot reach
  - [+] SOURCE_MARKS — a source shown by its mark instead of its name > src_tidal carries both theme variants and the name for anyone the image cannot reach
  - [+] SOURCE_MARKS — a source shown by its mark instead of its name > src_roon carries both theme variants and the name for anyone the image cannot reach
  - [+] SOURCE_MARKS — a source shown by its mark instead of its name > sizes the two wide marks apart from HIGHRESAUDIO
  - [+] SOURCE_MARKS — a source shown by its mark instead of its name > renders the source badge as a mask, so it survives the selected card
  - [+] SOURCE_MARKS — a source shown by its mark instead of its name > leaves every other source to be named
  - [+] canAddToPlaylist — where "Add to playlist" may be offered > offers it on a HIGHRESAUDIO catalogue item
  - [+] canAddToPlaylist — where "Add to playlist" may be offered > offers it on a Qobuz track or album, purchased or not
  - [+] canAddToPlaylist — where "Add to playlist" may be offered > never on a purchase: HIGHRESAUDIO files those in a tree of their own
  - [+] canAddToPlaylist — where "Add to playlist" may be offered > not on a source whose playlists the core cannot write yet
  - [+] canAddToPlaylist — where "Add to playlist" may be offered > not without an id
  - [+] canAddToPlaylist — where "Add to playlist" may be offered > lists the sources in one place: HIGHRESAUDIO and Qobuz today
  - [+] canOpenPlaylist / canEditPlaylist / canCreatePlaylist — a playlist's page > opens the account's playlists and the service's alike
  - [+] canOpenPlaylist / canEditPlaylist / canCreatePlaylist — a playlist's page > edits only the account's own — the service's selections are read-only
  - [+] canOpenPlaylist / canEditPlaylist / canCreatePlaylist — a playlist's page > opens every Qobuz playlist, and edits only those the core lists as the account's
  - [+] canOpenPlaylist / canEditPlaylist / canCreatePlaylist — a playlist's page > does neither on a source whose playlists the core cannot open yet
  - [+] canOpenPlaylist / canEditPlaylist / canCreatePlaylist — a playlist's page > does neither without an id
  - [+] canOpenPlaylist / canEditPlaylist / canCreatePlaylist — a playlist's page > creates on the sources it writes
  - [+] needsRoonZone — the one test of the browse, the search and the queue > src_mono-sgen with zone : true
  - [+] needsRoonZone — the one test of the browse, the search and the queue > src_roon with zone null: true
  - [+] needsRoonZone — the one test of the browse, the search and the queue > src_roon with zone undefined: true
  - [+] needsRoonZone — the one test of the browse, the search and the queue > src_mono-sgen with zone z-box: false
  - [+] needsRoonZone — the one test of the browse, the search and the queue > src_roon with zone z-box: false
  - [+] needsRoonZone — the one test of the browse, the search and the queue > src_mpd with zone : false
  - [+] needsRoonZone — the one test of the browse, the search and the queue > src_qobuz with zone null: false
  - [+] needsRoonZone — the one test of the browse, the search and the queue > null with zone : false

**js/components/stats-format.test.js**

  - [+] fmtListened > 0 s reads 0 min
  - [+] fmtListened > null s reads 0 min
  - [+] fmtListened > undefined s reads 0 min
  - [+] fmtListened > -5 s reads 0 min
  - [+] fmtListened > 10 s reads 1 min
  - [+] fmtListened > 89 s reads 1 min
  - [+] fmtListened > 91 s reads 2 min
  - [+] fmtListened > 3540 s reads 59 min
  - [+] fmtListened > 3600 s reads 1 h 00
  - [+] fmtListened > 3900 s reads 1 h 05
  - [+] fmtListened > 7180 s reads 2 h 00
  - [+] fmtListened > 356400 s reads 99 h 00
  - [+] fmtListened > 360000 s reads 100 h
  - [+] fmtListened > 1124640 s reads 312 h
  - [+] fmtShare > 38 of 100 reads 38 %
  - [+] fmtShare > 1 of 3 reads 33 %
  - [+] fmtShare > 1 of 200 reads <1 %
  - [+] fmtShare > 0 of 100 reads 0 %
  - [+] fmtShare > 5 of 0 reads 0 %
  - [+] the days > a day is the local midnight of its date, never the day before
  - [+] the days > the licence's end reads through the same day (0.02s)
  - [+] the days > a bar is read as its day, or its month, in British English whatever the browser
  - [+] the days > labels every bar of a week or a year, three of a month
  - [+] the days > a month of a long history carries its whole year: "Sep 25" read as a day
  - [+] niceCeiling > 0 s tops at 60 s
  - [+] niceCeiling > 45 s tops at 60 s
  - [+] niceCeiling > 61 s tops at 120 s
  - [+] niceCeiling > 1500 s tops at 1500 s
  - [+] niceCeiling > 1560 s tops at 1800 s
  - [+] niceCeiling > 3600 s tops at 3600 s
  - [+] niceCeiling > 3601 s tops at 7200 s
  - [+] niceCeiling > 27000 s tops at 28800 s
  - [+] niceCeiling > 111600 s tops at 144000 s
  - [+] fmtWhen > today, the time; yesterday, the word; this week, the day; else the date
  - [+] heatLevel > 0 s against a busiest hour of 3600 s is step 0
  - [+] heatLevel > null s against a busiest hour of 3600 s is step 0
  - [+] heatLevel > -5 s against a busiest hour of 3600 s is step 0
  - [+] heatLevel > 600 s against a busiest hour of 0 s is step 0
  - [+] heatLevel > 1 s against a busiest hour of 3600 s is step 1
  - [+] heatLevel > 900 s against a busiest hour of 3600 s is step 1
  - [+] heatLevel > 901 s against a busiest hour of 3600 s is step 2
  - [+] heatLevel > 1800 s against a busiest hour of 3600 s is step 2
  - [+] heatLevel > 2700 s against a busiest hour of 3600 s is step 3
  - [+] heatLevel > 2701 s against a busiest hour of 3600 s is step 4
  - [+] heatLevel > 3600 s against a busiest hour of 3600 s is step 4
  - [+] heatLevel > 5000 s against a busiest hour of 3600 s is step 4
  - [+] heatLevel > any time at all is drawn: never the step of nothing
  - [+] the week > names its seven days Monday first
  - [+] the week > hour 0 reads 00:00
  - [+] the week > hour 7 reads 07:00
  - [+] the week > hour 21 reads 21:00

**js/components/utils-lit.test.js**

  - [+] loadWithState > holds _loading while the read is out, and hands back its result
  - [+] loadWithState > keeps the message of a failed read, and logs it
  - [+] loadWithState > an earlier read ending first leaves _loading to the latest, still out
  - [+] loadWithState > an overtaken read that fails late writes no error over the latest's success
  - [+] loadWithState > tells its work whether it is still the latest read, for the answer to be dropped
  - [+] loadWithState > keeps each host to its own reads
  - [+] svgIcon > wraps an icon in a sized <svg> with the Lucide stroke convention
  - [+] svgIcon > honours a custom size
  - [+] safeToFixed > formats valid numbers
  - [+] safeToFixed > returns fallback for null/undefined/NaN
  - [+] safeToFixed > supports custom fallback
  - [+] formatMemory > formats MB
  - [+] formatMemory > formats GB
  - [+] formatMemory > handles null
  - [+] formatUptime > formats days
  - [+] formatUptime > formats hours
  - [+] formatUptime > formats minutes
  - [+] formatUptime > handles null
  - [+] formatWindowSpan > writes the time a chart covers in minutes, hours and days
  - [+] formatWindowSpan > says "<1m" under a minute, rather than "0m"
  - [+] formatWindowSpan > writes nothing when nothing is covered yet
  - [+] formatCpuFrequency > writes the speed in whole MHz
  - [+] formatCpuFrequency > says the processor slowed down instead of a figure that is not its speed
  - [+] formatCpuFrequency > writes N/A when no speed is known
  - [+] slowedBySupply > holds for a throttled core of a processor with no throttle counter: a Raspberry Pi short of power
  - [+] slowedBySupply > does not for a processor that counts its slowdowns, whose figure is a measured speed
  - [+] slowedBySupply > does not for a core that was not throttled
  - [+] formatRate > formats MB/s
  - [+] formatRate > formats GB/s
  - [+] formatRate > formats KB/s
  - [+] formatRate > handles non-number
  - [+] fmtDuration > formats seconds as M:SS
  - [+] fmtDuration > returns --:-- for null/NaN
  - [+] trackTitle > is the title the source declared
  - [+] trackTitle > is "Unknown track" when there is none: empty, null, missing, no track at all
  - [+] getActivityLevelForCPU > returns correct levels
  - [+] getActivityLevelForMemory > returns correct levels
  - [+] getActivityLevelForRate > returns correct levels
  - [+] pickPrimaryCoverToken > returns track token when only track
  - [+] pickPrimaryCoverToken > returns station token when only station
  - [+] pickPrimaryCoverToken > returns null for empty item
  - [+] pickPrimaryCoverToken > returns null for null
  - [+] pickPrimaryCoverToken > prefers track when both present (default)
  - [+] pickPrimaryCoverToken > prefers station when preferStation=true
  - [+] formatTimestamp > returns -- for null
  - [+] formatTimestamp > returns -- for undefined
  - [+] formatTimestamp > returns "Just now" for recent timestamps
  - [+] formatTimestamp > returns Xm ago for timestamps within an hour
  - [+] formatTimestamp > returns Xh ago for timestamps within 24h
  - [+] formatTimestamp > returns locale string for timestamps older than 24h (0.02s)
  - [+] loadConnection > sets _connection on success and clears _loading
  - [+] loadConnection > sets _connection to null on fetch failure
  - [+] loadConnection > always clears _loading even on failure
  - [+] loadConnection > quiet — a card already shown reads again > never shows the placeholder, and adopts the answer
  - [+] loadConnection > quiet — a card already shown reads again > keeps what the card shows when the read fails
  - [+] loadConnection > quiet — a card already shown reads again > leaves a first load in progress to clear its own placeholder
  - [+] reloadCards — a view shown again has its cards read again > asks each card the selector names, and nothing else
  - [+] reloadCards — a view shown again has its cards read again > asks nothing of a view that holds none of them
  - [+] catalogueErrorMessage > relays the core reason when an external catalogue refused the request
  - [+] catalogueErrorMessage > has its own wording when a 503 carries no reason
  - [+] catalogueErrorMessage > keeps the caller fallback for anything that is not a 503
  - [+] catalogueErrorMessage > does not throw on a null error
  - [+] searchErrorMessage > relays the reason the core gives with its 503
  - [+] searchErrorMessage > says that the box does not answer when nothing did
  - [+] searchErrorMessage > shows no internal words, and never says that nothing was found
  - [+] radioPlayErrorMessage > shows the core's words for a 403 the route answers on purpose
  - [+] radioPlayErrorMessage > shows the core's words for a 404 the route answers on purpose
  - [+] radioPlayErrorMessage > shows the core's words for a 409 the route answers on purpose
  - [+] radioPlayErrorMessage > shows the core's words for a 501 the route answers on purpose
  - [+] radioPlayErrorMessage > shows the core's words for a 503 the route answers on purpose
  - [+] radioPlayErrorMessage > stays neutral for a 500 nobody worded
  - [+] radioPlayErrorMessage > stays neutral for a 502 nobody worded
  - [+] radioPlayErrorMessage > stays neutral for a 504 nobody worded
  - [+] radioPlayErrorMessage > stays neutral for a undefined nobody worded
  - [+] radioPlayErrorMessage > stays neutral for a refusal that came without words
  - [+] radioPlayErrorMessage > never blames MPD, which was working
  - [+] fmtIsoDate > keeps the calendar day whatever the viewer timezone
  - [+] fmtIsoDate > formats the first of a month without slipping into the previous one
  - [+] fmtIsoDate > returns nothing for an absent date, so callers can fall back
  - [+] fmtIsoDate > shows an unrecognised value as authored rather than inventing a day
  - [+] isPast > is false on the expiry day itself — a licence is valid through it
  - [+] isPast > is true the day after
  - [+] isPast > compares in UTC, matching the core
  - [+] isPast > is false when there is no date at all
  - [+] KEY_NOT_FOUND > keeps the sentence the manual quotes, then says who moves a licence
  - [+] planLabel > names a perpetual licence
  - [+] planLabel > does not call a paid term a trial
  - [+] planLabel > carries the end date, formatted without shifting the day
  - [+] planLabel > handles a term with no date rather than printing undefined
  - [+] planLabel > shows an unknown plan as given instead of inventing one
  - [+] locationHost > reads the address alone from 'http://192.0.2.42:9791/a3f9/Upnp/device.xml'
  - [+] locationHost > reads the address alone from 'http://renderer.local:8080/desc.xml'
  - [+] locationHost > reads the address alone from 'http://[2001:db8::7]:49152/description.xml'
  - [+] locationHost > reads the host a server answers on, port included, from 'http://192.0.2.42:9791/a3f9/Upnp/device.xml'
  - [+] locationHost > reads the host a server answers on, port included, from 'http://192.0.2.42/a3f9/Upnp/device.xml'
  - [+] locationHost > reads the host a server answers on, port included, from 'http://[2001:db8::7]:49152/description.xml'
  - [+] locationHost > says nothing of a device without an address ('')
  - [+] locationHost > says nothing of a device without an address (undefined)
  - [+] locationHost > says nothing of a device without an address (null)
  - [+] locationHost > says nothing of an address it cannot read, rather than take the list down

**js/core/BodyPortalController.test.js**

  - [+] BodyPortalController > renders on <body>, outside the host and outside .main-content (0.03s)
  - [+] BodyPortalController > follows the host's updates, and keeps the host as the `this` of its listeners
  - [+] BodyPortalController > leaves with the host, container and all
  - [+] BodyPortalController > comes back with the host, as it was (0.01s)
  - [+] BodyPortalController > gives each host a container of its own

**js/core/CodeMirrorController.test.js**

  - [+] CodeMirrorController > registers with its host and starts idle
  - [+] CodeMirrorController > builds the editor with the loaded library and ends ready
  - [+] CodeMirrorController > ends idle when the view no longer wants an editor
  - [+] CodeMirrorController > ends failed when the chunk does not arrive
  - [+] CodeMirrorController > ends failed, without a rejection, when the editor fails to build
  - [+] CodeMirrorController > leaves a build asked for during another to that one
  - [+] CodeMirrorController > re-renders its host at each change, after the update under way
  - [+] CodeMirrorController > sends the user to a reload, the one thing that loads it again

**js/core/DragToReorderController.test.js**

  - [+] DragToReorderController > registers itself with the host
  - [+] DragToReorderController > lifts the held row and readies the others to slide (0.16s)
  - [+] DragToReorderController > drops a row moved down past the next one's middle one place lower, that one sliding up (0.01s)
  - [+] DragToReorderController > passes no row a little short of half a row, either way
  - [+] DragToReorderController > drops the last row moved up to the top at index 0, the others sliding down
  - [+] DragToReorderController > commits nothing for a row dropped where it was, and puts it back (0.01s)
  - [+] DragToReorderController > keeps the lift of a row taken while the one let go before still slides back (0.02s)
  - [+] DragToReorderController > puts the rows sliding back at rest at once when the list leaves the page
  - [+] DragToReorderController > commits nothing when the system takes the touch (pointercancel)
  - [+] DragToReorderController > holds one row at a time, and only the finger that took it moves it
  - [+] DragToReorderController > takes no secondary button, and no handle outside a row
  - [+] DragToReorderController > lets go when its handle stops being one, or the list leaves the page (0.01s)
  - [+] DragToReorderController > scrolls the list by itself near its bottom edge, the held row along with it (0.01s)
  - [+] DragToReorderController > scrolls the list from just above what covers its bottom, the finger in reach
  - [+] DragToReorderController > starts the list under a sticky header the host names
  - [+] DragToReorderController > stops its frames with the gesture
  - [+] dragHandle directive > wires the four pointer listeners and takes the touch whole
  - [+] dragHandle directive > disabled, wires nothing and leaves the touch to the list
  - [+] dragHandle directive > turned off, or out of the page, unwires and lets the gesture go
  - [+] dragHandle directive > throws when used outside an element binding

**js/core/FavoritesController.test.js**

  - [+] FavoritesController > registers with the host
  - [+] FavoritesController > load() subscribes, fills the id set, and requests an update
  - [+] FavoritesController > load() re-subscribes when the source changes (unsubscribing the previous one)
  - [+] FavoritesController > a favorites notification re-syncs from the cache
  - [+] FavoritesController > hostDisconnected unsubscribes
  - [+] FavoritesController > toggle(add) optimistically adds and persists
  - [+] FavoritesController > toggle(remove) optimistically removes and persists
  - [+] FavoritesController > reverts the optimistic change and toasts when persistence fails
  - [+] FavoritesController > says the failure as an error, with the reason the service gave
  - [+] FavoritesController > names a removal that failed as a removal

**js/core/FetchController.test.js**

  - [+] a panel that declares a snapshot key > saves what it fetched, under that key
  - [+] a panel that declares a snapshot key > serves the saved state instead of an error when the fetch fails
  - [+] a panel that declares a snapshot key > hands the saved state to onSuccess, in the shape the panel reads
  - [+] a panel that declares a snapshot key > still reports the failure when nothing was ever saved
  - [+] a panel that declares a snapshot key > drops the stale mark as soon as a fetch succeeds again
  - [+] a panel that declares a snapshot key > still calls onError, so a panel can react to the outage itself
  - [+] a panel that declares a snapshot key > tells onError that a snapshot was served, since `message` is then null
  - [+] a failure that carries a status is reported, never papered over > reports HTTP 401 rather than serving the snapshot
  - [+] a failure that carries a status is reported, never papered over > reports HTTP 403 rather than serving the snapshot
  - [+] a failure that carries a status is reported, never papered over > reports HTTP 500 rather than serving the snapshot
  - [+] a failure that carries a status is reported, never papered over > serves the snapshot for the service worker's own offline answer
  - [+] what may be saved is guarded separately from what may be served > refuses to save a payload the panel marks as degraded
  - [+] what may be saved is guarded separately from what may be served > saves it once the panel says the reading is whole
  - [+] what may be saved is guarded separately from what may be served > is declared by the one panel whose fetch degrades instead of failing
  - [+] what may be saved is guarded separately from what may be served > refuses to save an empty listing that a null body made look valid
  - [+] what may be saved is guarded separately from what may be served > still displays the degraded reading — the guard is on saving only
  - [+] a panel that declares nothing behaves exactly as before > saves nothing
  - [+] a panel that declares nothing behaves exactly as before > reports the failure, snapshot or not
  - [+] who may serve a stale reading, and who may never > ag-profiles-page.js keeps its reading for the next offline start
  - [+] who may serve a stale reading, and who may never > ag-services-page.js keeps its reading for the next offline start
  - [+] who may serve a stale reading, and who may never > ag-system-dashboard.js keeps its reading for the next offline start
  - [+] who may serve a stale reading, and who may never > ag-audio-software-page.js keeps its reading for the next offline start
  - [+] who may serve a stale reading, and who may never > ag-admin-page.js keeps its reading for the next offline start
  - [+] who may serve a stale reading, and who may never > ag-performance-page.js keeps its reading for the next offline start
  - [+] who may serve a stale reading, and who may never > ag-config-page.js must NEVER serve a stale reading — you can save from it
  - [+] who may serve a stale reading, and who may never > ag-systemd-page.js must NEVER serve a stale reading — you can save from it
  - [+] who may serve a stale reading, and who may never > ag-services-page.js guards what it saves, because its fetch resolves on a failure
  - [+] who may serve a stale reading, and who may never > ag-audio-software-page.js guards what it saves, because its fetch resolves on a failure
  - [+] who may serve a stale reading, and who may never > ag-admin-page.js guards what it saves, because its fetch resolves on a failure
  - [+] who may serve a stale reading, and who may never > ag-performance-page.js guards what it saves, because its fetch resolves on a failure
  - [+] who may serve a stale reading, and who may never > the log viewer never does either
  - [+] with no store registered at all > leaves a declared key inert rather than throwing

**js/core/HalloweenController.test.js**

  - [+] isHalloween > is the class on <html>
  - [+] HalloweenController > reads the day as its host connects (0.01s)
  - [+] HalloweenController > renders its host again when the day comes, and when it goes
  - [+] HalloweenController > costs its host no render when another class of <html> changes
  - [+] HalloweenController > tells a removed host nothing, and reads the day again when it comes back

**js/core/InfiniteScrollController.test.js**

  - [+] InfiniteScrollController > registers itself with its host
  - [+] InfiniteScrollController > asks for the next page when the sentinel comes into reach, and only then (0.01s)
  - [+] InfiniteScrollController > looks 200 px ahead of the end by default, so the page lands before the reader
  - [+] InfiniteScrollController > attaches once, whatever the number of renders
  - [+] InfiniteScrollController > stops watching once the list is complete, and watches again when it grows
  - [+] InfiniteScrollController > waits for the sentinel when the host has not rendered it yet
  - [+] InfiniteScrollController > looks at the end again once a page has landed
  - [+] InfiniteScrollController > waits for the reader when no page landed — no asking a failing server in a loop
  - [+] InfiniteScrollController > lets go of the observer when the host leaves the page

**js/core/LicenseController.test.js**

  - [+] LicenseController > starts from the licence already read
  - [+] LicenseController > starts from nothing while the licence is not read
  - [+] LicenseController > follows every reading while the component is in the page
  - [+] LicenseController > stops following once the component has left
  - [+] LicenseController > tells the component the new licence and the one before, the new one in place
  - [+] LicenseController > reads a forgotten licence as none
  - [+] LicenseController > works on a host without controllers (a component built in a unit test)

**js/core/PagedRowsController.test.js**

  - [+] PagedRowsController — to the end of a level > adds the rows after those listed, page after page, then stops watching (0.28s)
  - [+] PagedRowsController — to the end of a level > goes on after a page that came short, while the level holds more (0.19s)
  - [+] PagedRowsController — to the end of a level > stops at an empty page, whatever count its server gave (0.07s)
  - [+] PagedRowsController — to the end of a level > goes by full pages when its server gives no count (0.09s)
  - [+] PagedRowsController — to the end of a level > waits for a tap on "Show more" once the level is long (0.83s)
  - [+] PagedRowsController — from one level to another > drops the page of a level left meanwhile (0.08s)
  - [+] PagedRowsController — from one level to another > goes on with the level it was on when the other could not be opened (0.24s)
  - [+] PagedRowsController — from one level to another > asks for no page while another level is on its way (0.05s)
  - [+] PagedRowsController — from one level to another > empties the list when it is given no level (0.05s)
  - [+] PagedRowsController — a page that fails > is asked for again when the reader comes back to the end, not in a loop (0.10s)

**js/core/PlayerChangeController.test.js**

  - [+] playingSignature > tells a track, its source and whether it plays
  - [+] playingSignature > a station is its station, whatever song it announces
  - [+] playingSignature > two sources, in whatever order the state lists them
  - [+] playingSignature > reads a state with nothing in it
  - [+] untilCounted > waits for what plays to reach the seconds that count, a second past
  - [+] untilCounted > waits for nothing when all counts already, is paused, or nothing is asked
  - [+] untilCounted > waits for the last of two sources to count
  - [+] PlayerChangeController > follows only once asked, and once however often asked
  - [+] PlayerChangeController > calls back once a change has settled, once for its burst of states
  - [+] PlayerChangeController > a station's next song is no change
  - [+] PlayerChangeController > calls back again once a track just started has played the seconds that count
  - [+] PlayerChangeController > a view opened on a track just started reads again once it counts
  - [+] PlayerChangeController > calls back when the page comes back
  - [+] PlayerChangeController > stops with the view, timers too, and takes up again when it returns
  - [+] PlayerChangeController — for a view that shows what plays > keeps the last state, and none before the first nor once stopped
  - [+] PlayerChangeController — for a view that shows what plays > asks the view to render at once on the first state and on each change, not on a tick
  - [+] PlayerChangeController — for a view that shows what plays > counts the changes, and keeps counting across a stop — never back to an old count
  - [+] PlayerChangeController — what counts as a change, the view's call > takes the signature a view gives it
  - [+] PlayerChangeController — what counts as a change, the view's call > keeps what plays as its signature otherwise: a toggle of the random order is no change

**js/core/ScrollEdgesController.test.js**

  - [+] ScrollEdgesController > registers itself with the host
  - [+] ScrollEdgesController > marks the right edge only, at the start of an overflowing strip
  - [+] ScrollEdgesController > marks both edges in the middle
  - [+] ScrollEdgesController > drops the right marker at the end — within a pixel of slack
  - [+] ScrollEdgesController > marks neither edge when everything fits
  - [+] ScrollEdgesController > re-reads the edges as the strip is scrolled
  - [+] ScrollEdgesController > a drag costs no render: only overflowing-at-all asks for one
  - [+] ScrollEdgesController > asks for a render when the strip starts overflowing
  - [+] ScrollEdgesController > re-attaching the same pair keeps one listener, and reads no layout
  - [+] ScrollEdgesController > says nothing at all about a strip in a hidden view
  - [+] ScrollEdgesController > takes its markers off the element it stops watching
  - [+] ScrollEdgesController > lets go of the strip when the host disconnects, and re-reads on reconnect
  - [+] ScrollEdgesController > watches the strip for width changes, not just scrolls
  - [+] ScrollEdgesController > re-reads once the webfonts have landed — they widen the labels, not the box
  - [+] ScrollEdgesController > survives a browser without ResizeObserver
  - [+] ScrollEdgesController > does nothing at all when attached to nothing
  - [+] ScrollEdgesController > falls back to marking the strip itself when given no target

**js/core/SectionInViewController.test.js**

  - [+] SectionInViewController — the section asked for, under the bar > scrolls the section to the bar's bottom, less its own margin
  - [+] SectionInViewController — the section asked for, under the bar > goes by the scroller's top when there is no bar
  - [+] SectionInViewController — the section asked for, under the bar > scrolls back to the top when none is asked for, or it is not drawn yet
  - [+] SectionInViewController — the section asked for, under the bar > does nothing when nothing scrolls
  - [+] SectionInViewController — the section asked for, under the bar > leaves the page of the tab being left alone, and places the section once its own shows
  - [+] SectionInViewController — kept there while the cards above fill in > aligns at once, and again each time the screen grows
  - [+] SectionInViewController — kept there while the cards above fill in > lets go once the reader takes the page
  - [+] SectionInViewController — kept there while the cards above fill in > lets go after SETTLE_MS, by itself
  - [+] SectionInViewController — kept there while the cards above fill in > drops the previous placing when a section is asked for again
  - [+] SectionInViewController — kept there while the cards above fill in > lets go when the screen is hidden, or leaves the page
  - [+] SectionInViewController — kept there while the cards above fill in > still aligns once where there is no ResizeObserver

**js/core/SwipeToDismissController.test.js**

  - [+] SwipeToDismissController > registers itself with the host
  - [+] SwipeToDismissController > drags the element left imperatively past the slop
  - [+] SwipeToDismissController > does not move within the slop
  - [+] SwipeToDismissController > clamps right swipes to zero (left only)
  - [+] SwipeToDismissController > commits onCommit(key) and snaps back when released past the threshold
  - [+] SwipeToDismissController > does NOT commit when released below the threshold
  - [+] SwipeToDismissController > never commits on pointercancel, even past the threshold
  - [+] SwipeToDismissController > respects a custom commit threshold
  - [+] SwipeToDismissController > ignores non-primary buttons
  - [+] SwipeToDismissController > carries the SINGLE key for single-element hosts
  - [+] SwipeToDismissController > screen-edge guard (panel-open swipe coexistence) > ignores a gesture that starts in the right-edge band (reserved for the settings panel)
  - [+] SwipeToDismissController > screen-edge guard (panel-open swipe coexistence) > ignores a gesture that starts in the left-edge band (reserved for the sidebar)
  - [+] SwipeToDismissController > screen-edge guard (panel-open swipe coexistence) > still arms and commits a gesture that starts clear of the reserved bands
  - [+] SwipeToDismissController > screen-edge guard (panel-open swipe coexistence) > exempts the MOUSE: an edge-start mouse drag still arms (no touch panel to coexist with)
  - [+] SwipeToDismissController > interactive-target guard (row action buttons) > ignores a gesture that starts on an action button
  - [+] SwipeToDismissController > interactive-target guard (row action buttons) > still arms when the gesture starts on the row itself
  - [+] SwipeToDismissController > interactive-target guard (row action buttons) > ignores an interactive ancestor that sits OUTSIDE the swiped row
  - [+] SwipeToDismissController > interactive-target guard (row action buttons) > still ignores a control that IS inside the swiped row
  - [+] SwipeToDismissController > interactive-target guard (row action buttons) > arms on the row's own content drawn as one button, marked to let the swipe through
  - [+] SwipeToDismissController > interactive-target guard (row action buttons) > still ignores a button of the row that is not so marked
  - [+] SwipeToDismissController > interactive-target guard (row action buttons) > arms when the event carries no DOM target (synthetic events must not throw)
  - [+] SwipeToDismissController > multi-touch / pointer isolation > ignores a second concurrent pointerdown and never mixes their state
  - [+] SwipeToDismissController > multi-touch / pointer isolation > ignores move/end from a foreign pointerId
  - [+] SwipeToDismissController > trailing-click suppression + timer cleanup > keeps `swiping` true through the trailing click, then clears it
  - [+] SwipeToDismissController > trailing-click suppression + timer cleanup > does not leave `swiping` set after a plain tap (never crossed the slop)
  - [+] SwipeToDismissController > trailing-click suppression + timer cleanup > hostDisconnected clears the pending timer
  - [+] SwipeToDismissController > resting state — nothing red under an untouched row > reveals the backdrop while dragging and hides it once the row is back (0.04s)
  - [+] SwipeToDismissController > resting state — nothing red under an untouched row > holds the row opaque over the backdrop while dragging, then lets it go
  - [+] SwipeToDismissController > resting state — nothing red under an untouched row > holds a row without a backdrop opaque too
  - [+] SwipeToDismissController > resting state — nothing red under an untouched row > clears the inline transform once the snap-back has run
  - [+] SwipeToDismissController > resting state — nothing red under an untouched row > leaves no trace at all after a plain tap
  - [+] SwipeToDismissController > resting state — nothing red under an untouched row > does not strip a row a new gesture has already taken over
  - [+] SwipeToDismissController > resting state — nothing red under an untouched row > cleans up per row: a gesture on another row does not strand the first
  - [+] SwipeToDismissController > resting state — nothing red under an untouched row > hides the backdrop at once on a commit, before the wrap is reused
  - [+] SwipeToDismissController > resting state — nothing red under an untouched row > does not reveal the backdrop for a rightward drag
  - [+] SwipeToDismissController > resting state — nothing red under an untouched row > rests a row still animating when the host goes away
  - [+] SwipeToDismissController > resting state — nothing red under an untouched row > release() frees a row un-wired mid-gesture, and the controller with it
  - [+] SwipeToDismissController > resting state — nothing red under an untouched row > keeps `swiping` true for a fresh drag started during the trailing click
  - [+] swipeRow directive > stamps the coexistence contract and wires the four pointer listeners
  - [+] swipeRow directive > does not wire or stamp when enabled is false
  - [+] swipeRow directive > tears down listeners and the contract on disconnect
  - [+] swipeRow directive > throws when used outside an element binding

**js/core/app-badge.test.js**

  - [+] the app tells the worker when it is looked at > says so as soon as it starts
  - [+] the app tells the worker when it is looked at > says so again on each return to the foreground, and not when it leaves
  - [+] the app tells the worker when it is looked at > wakes no worker where an icon carries no number
  - [+] the app tells the worker when it is looked at > is how both pages the app opens on start — the interface and the sign-in page
  - [+] the app tells the worker when it is looked at > does nothing, and throws nothing, with no worker in control

**js/core/box-notice.test.js**

  - [+] a notice of the box > is shown as the core words it
  - [+] a notice of the box > keeps the kind success
  - [+] a notice of the box > keeps the kind info
  - [+] a notice of the box > keeps the kind warning
  - [+] a notice of the box > keeps the kind error
  - [+] a notice of the box > shows an unknown kind as info rather than not at all
  - [+] a notice of the box > has a title even when the core sent none
  - [+] a notice of the box > shows nothing for nothing
  - [+] a notice of the box > shows nothing for null
  - [+] a notice of the box > shows nothing for a string
  - [+] a notice of the box > shows nothing for no words at all
  - [+] a notice of the box > shows nothing for words that are not text
  - [+] a notice the core sends again to every stream that opens > is shown once, and the next one too
  - [+] a notice the core sends again to every stream that opens > is not shown again by a page opened later, nor by another tab
  - [+] a notice the core sends again to every stream that opens > is shown once by a browser that stores nothing
  - [+] a notice the core sends again to every stream that opens > leaves one without a name shown each time: a drive plugged in again

**js/core/code-highlight.test.js**

  - [+] highlightCode > shell: "curl -fsSL https://x/install.sh | sudo bash"
  - [+] highlightCode > shell: "cat /proc/cmdline   # 'memory' missing"
  - [+] highlightCode > shell: "sudo cp a b.bak-$(date +%F)"
  - [+] highlightCode > shell: "sed -i '1 s/$/ x/' f"
  - [+] highlightCode > shell: "echo \"a \\\"b\\\"\" \\\n    | sudo tee -a /etc/fstab"
  - [+] highlightCode > shell: "bash -s -- \\\n    --email you@example.com"
  - [+] highlightCode > shell: "tee f >/dev/null <<'EOF'\nuser=a\nEOF\nls"
  - [+] highlightCode > shell: "a 2>&1 && b"
  - [+] highlightCode > shell: "x#y $HOME ${A} $? $"
  - [+] highlightCode > shell: "printf '<b>' & ls"
  - [+] highlightCode > shell: "# note\nsudo -E tee x"
  - [+] highlightCode > shell: "echo a b"
  - [+] highlightCode > shell: "sudo -u audiogravity systemctl status x"
  - [+] highlightCode > shell: "LANG=C sort f"
  - [+] highlightCode > shell: "echo sudo tee"
  - [+] highlightCode > json: "{\"a\": \"b\", \"n\": -1.5e3, \"t\": true, \"z\": null}"
  - [+] highlightCode > json: "{\"k\" : \"a\\\"<b>\", \"l\": [1, false]}"
  - [+] highlightCode > colours sh as bash
  - [+] highlightCode > colours shell as bash
  - [+] highlightCode > leaves "" alone
  - [+] highlightCode > leaves "text" alone
  - [+] highlightCode > leaves "ini" alone
  - [+] highlightCode > leaves "python" alone
  - [+] highlightCode > keeps every character: what the block shows is exactly what was written (0.04s)
  - [+] renderCodeBlock > colours a known language and closes the block as marked does
  - [+] renderCodeBlock > flags a nocopy block whatever its language
  - [+] renderCodeBlock > renders an untagged block plainly
  - [+] renderCodeBlock > keeps a language that is not a word out of the attribute
  - [+] parity with the site, on the real manual > colours every block exactly as the site pages do (0.02s)

**js/core/codemirror.test.js**

  - [+] the CodeMirror the editors load > is CodeMirror 5, the same instance on every call
  - [+] the CodeMirror the editors load > knows the mode the Expert editor uses for ini
  - [+] the CodeMirror the editors load > knows the mode the Expert editor uses for conf
  - [+] the CodeMirror the editors load > knows the mode the Expert editor uses for libconfig
  - [+] the CodeMirror the editors load > knows the mode the Expert editor uses for xml
  - [+] the CodeMirror the editors load > knows the mode the Expert editor uses for something-else
  - [+] the CodeMirror the editors load > knows the JSON editor's mode
  - [+] the CodeMirror the editors load > knows the options the JSON editor turns on

**js/core/config.test.js**

  - [+] the address of the core > is the page's own /api
  - [+] the address of the core > is not taken from a runtime config any more
  - [+] the address of the core > holds no key, and asks for none

**js/core/copyright-year.test.js**

  - [+] copyrightYear > turns at midnight on 1 January, by the clock of the device
  - [+] copyrightYear > never goes back before 2026, on a device whose clock did
  - [+] the copyright line, as 2027 begins > says 2027 under the app (0.16s)
  - [+] the copyright line, as 2027 begins > says 2027 under the sign-in page (0.18s)
  - [+] no source of the app writes a year by hand beside a copyright sign (0.10s)

**js/core/credentials.test.js**

  - [+] sessionEnded > is true for a challenged 401 on a request that carried a session
  - [+] sessionEnded > reads the RFC 6750 form with parameters, whatever the case
  - [+] sessionEnded > is false when the request carried no session — a sign-in attempt
  - [+] sessionEnded > is false for a 401 without the challenge — a password typed wrong
  - [+] sessionEnded > is false for a challenge on another status

**js/core/escape-html.test.js**

  - [+] escapeHtml > escapes the three characters that open markup or an entity
  - [+] escapeHtml > writes a no-break space as an entity, as a serialised text node does
  - [+] escapeHtml > leaves quotes alone — fit for an element body, not for an attribute
  - [+] escapeHtml > returns a non-string unchanged
  - [+] escapeHtml > gives what the browser gives when it serialises a text node

**js/core/gesture-constants.test.js**

  - [+] edge band invariant > reserves more room than the panels actually claim
  - [+] edge band invariant > keeps a usable safety margin, not a token one
  - [+] edge band invariant > treats every panel-open touch as an edge start
  - [+] edge band invariant > leaves the middle of the screen alone
  - [+] edge band invariant > yields in the margin itself — where nothing should happen

**js/core/keep-in-view.test.js**

  - [+] keepInView > centres the item in its own strip (0.16s)
  - [+] keepInView > never touches an overflow-hidden ancestor — the page must not shift (0.01s)
  - [+] keepInView > scrolls vertically only when the item is actually out of view (0.02s)
  - [+] keepInView > animates by default, instantly on first or with animations off (0.02s)
  - [+] keepInView > is a no-op without an element or without a designed scroller
  - [+] scrollParent — the container that really scrolls > skips a wrapper that grows with its content, and finds the one that scrolls (0.01s)
  - [+] scrollParent — the container that really scrolls > answers null while nothing overflows (0.02s)
  - [+] scrollParent — the container that really scrolls > never answers a clipping container

**js/core/latency-bands.test.js**

  - [+] latencyBand > puts each threshold in the band it opens
  - [+] latencyBand > puts what is not a latency in the first band
  - [+] latencyBand > starts the bands where the legend says
  - [+] the reader of the bands > writes no threshold of its own

**js/core/latest-throttle.test.js**

  - [+] latestThrottle > sends the first value at once
  - [+] latestThrottle > sends the values offered within the interval once, the latest, when it ends
  - [+] latestThrottle > lets at most one value through per interval during a long stream
  - [+] latestThrottle > flush sends the waiting value at once, and nothing more afterwards
  - [+] latestThrottle > keeps working after a flush — the next drag is not held
  - [+] latestThrottle > flush with nothing waiting sends nothing
  - [+] latestThrottle > cancel drops the waiting value — a later flush has nothing to send
  - [+] latestThrottle > a value of 0 is sent like any other
  - [+] latestThrottle > after a quiet interval, the next value goes at once again
  - [+] latestThrottle > a clock set back never holds a value longer than one interval

**js/core/manual-notice.test.js**

  - [+] parseNotice > reads it from the README, its lines joined and its markup kept
  - [+] parseNotice > finds it wherever its lines break
  - [+] parseNotice > finds nothing in a README without it
  - [+] parseNotice > finds nothing when the words are there but not as an italic passage

**js/core/metrics-window.test.js**

  - [+] isMeasured > accepts any finite number, zero included
  - [+] isMeasured > rejects what the core sends when it has no reading
  - [+] appendBounded > returns a new array, leaving the one a chart holds untouched
  - [+] appendBounded > keeps only the newest entries
  - [+] appendBounded > starts a series that does not exist yet
  - [+] appendMeasured > stores a missing reading as null, a gap, never a zero
  - [+] appendMeasured > keeps a reading of zero
  - [+] MAX_SAMPLE_GAP_MS > lies above the core slowest rate (30 s), so a normal sample never opens a gap
  - [+] isPause > sees no pause before the first sample
  - [+] isPause > sees one only past the longest normal silence
  - [+] appendSample and appendSampleTime > append the sample and its time, nothing more, on a steady stream
  - [+] appendSample and appendSampleTime > put a gap before the sample after a pause, and time both, so series and times stay in step
  - [+] appendSample and appendSampleTime > store a reading that is not a measurement as a gap, and keep the window
  - [+] spanOfLast > measures from the oldest to the newest of the samples a chart holds
  - [+] spanOfLast > covers nothing below two samples, or when the times do not reach back that far

**js/core/package-availability.test.js**

  - [+] describeAvailability > has nothing to say about an available package
  - [+] describeAvailability > has nothing to say when the core sent no verdict (a core older than the field)
  - [+] describeAvailability > keeps the core's own reason
  - [+] describeAvailability > names unsupported and explains it when no reason came
  - [+] describeAvailability > names unknown and explains it when no reason came
  - [+] describeAvailability > names blocked and explains it when no reason came
  - [+] describeAvailability > stays neutral about a verdict it does not know yet

**js/core/page-in-view.test.js**

  - [+] the page slides only when it is what the screen shows > is in view when the middle of the screen is part of the page (0.02s)
  - [+] the page slides only when it is what the screen shows > is in view when the middle of the screen is the page itself
  - [+] the page slides only when it is what the screen shows > is not in view under the full-screen player
  - [+] the page slides only when it is what the screen shows > is not in view when nothing answers there
  - [+] the page slides only when it is what the screen shows > is not in view in a document without the page
  - [+] the page slides only when it is what the screen shows > looks at the middle of the screen
  - [+] a tab change asks it before sliding > starts the transition only when the page is in view
  - [+] a tab change asks it before sliding > says, in development, when the browser skips the slide

**js/core/pipeline-state.test.js**

  - [+] the newer of two pipelines > is the one the core computed later
  - [+] the newer of two pipelines > is not the same pipeline come again
  - [+] the newer of two pipelines > orders a time whose fraction the core left out, at zero, as its value
  - [+] the newer of two pipelines > is any pipeline when none is held, or when one has no time to order by
  - [+] the newer of two pipelines > reads the two ways the core writes universal time as one instant
  - [+] the newer of two pipelines > orders the hour repeated when the clocks go back by when it was
  - [+] the pipeline now > reads the core once for the callers of the moment
  - [+] the pipeline now > asks the core nothing once it holds a live update
  - [+] the pipeline now > keeps the live update that arrived while the reading was on its way, if newer
  - [+] the pipeline now > keeps the reading when it is the newer of the two
  - [+] the pipeline now > sets aside an older live update — the offline replay of a saved pipeline
  - [+] the pipeline now > keeps no failure: the next caller reads the core again
  - [+] where the services play > changes with a service's output, on any device
  - [+] where the services play > changes between two outputs the audio chain does not describe, which no port names
  - [+] where the services play > does not depend on the order the core lists them in
  - [+] where the services play > is empty for a pipeline without services, or none
  - [+] the output a service plays on > is the one the newest pipeline names, null for a service at rest
  - [+] the output a service plays on > is unknown before the first pipeline, and for a service the chain does not have
  - [+] an output switched > is told, and nothing else is: not the first pipeline, nor one published again (0.05s)
  - [+] an output switched > is not told from an older pipeline: the offline replay puts nothing back
  - [+] an output switched > is told to everyone who asked, until they ask no more
  - [+] the pipeline read again > is told to every component, though one is held already
  - [+] the pipeline read again > is one reading for the callers of the moment, told once, and another one later
  - [+] the pipeline read again > rejects when the core cannot be read, and tells nothing

**js/core/reload-guard.test.js**

  - [+] reloadAllowed > allows a first reload
  - [+] reloadAllowed > refuses one within the window, and allows it once the window is over
  - [+] reloadAllowed > takes a reload dated in the future for a long past one
  - [+] reloadAllowed > refuses without session storage, where nothing would stop a loop
  - [+] claimReload > records the reload, so that the next claim waits
  - [+] claimReload > records nothing when refused
  - [+] claimReload > refuses a reload it cannot record
  - [+] claimReload > keeps each reason apart

**js/core/scroll-behavior.test.js**

  - [+] scrollBehavior > scrolls smoothly when nothing asks for less motion
  - [+] scrollBehavior > jumps when animations are off in the app
  - [+] scrollBehavior > jumps when the system asks for reduced motion, animations on in the app
  - [+] scrollBehavior > scrolls smoothly in a browser that cannot answer the query

**js/core/services-here.test.js**

  - [+] servicesHere > leaves out what the core says cannot run on this box
  - [+] servicesHere > keeps each service with its definition, in the file's order
  - [+] servicesHere > shows everything when the core names nothing
  - [+] servicesHere > answers nothing for a missing configuration
  - [+] profilesHere > leaves out a profile that cannot run on this box
  - [+] profilesHere > keeps a profile the core says nothing about
  - [+] profilesHere > keeps an unavailable profile that can be made available
  - [+] profilesHere > answers nothing for a missing list

**js/core/stage-badge.test.js**

  - [+] stageOf > names "0.9.80" "BETA"
  - [+] stageOf > names "v0.9.80" "BETA"
  - [+] stageOf > names "1.0.0-rc.1" "1.0 RC"
  - [+] stageOf > names "1.0.0-rc.12" "1.0 RC"
  - [+] stageOf > names "v2.1.0-rc.3+build.7" "2.1 RC"
  - [+] stageOf > names "1.0.0" ""
  - [+] stageOf > names "1.0.0+build.7" ""
  - [+] stageOf > names "0.9.81-dev" ""
  - [+] stageOf > names "1.0.0-dev" ""
  - [+] stageOf > names "1.0.0-alpha.1" ""
  - [+] stageOf > names "" ""
  - [+] stageOf > names undefined ""
  - [+] stageOf > names "garbage" ""
  - [+] mountStageBadge > writes the stage the build names in a badge fixed to the page (0.05s)
  - [+] mountStageBadge > shows nothing when the build names no stage
  - [+] mountStageBadge > goes away when pressed
  - [+] common.js > mounts the badge with the stage the version names, in a production build only

**js/core/stale-chunk-reload.test.js**

  - [+] reloadIfStale > reloads when the box now serves another version (0.03s)
  - [+] reloadIfStale > asks the box itself, with a query no cached entry carries
  - [+] reloadIfStale > does not reload when the version in place is this one
  - [+] reloadIfStale > does not reload when the box does not answer, or answers an error
  - [+] reloadIfStale > reloads once a minute at most
  - [+] reloadIfStale > takes a reload dated in the future for a long past one
  - [+] reloadIfStale > does not reload without session storage to guard against a loop
  - [+] startBundle > reads the module script of a page, however its tag is written
  - [+] startBundle > finds none in a page without a module script
  - [+] watchStaleChunks > asks the box once for errors that come together (0.05s)
  - [+] watchStaleChunks > leaves Vite's error to go on

**js/core/stored-value.test.js**

  - [+] a stored value > comes back parsed when it was written as JSON
  - [+] a stored value > comes back as the string itself when it was written as one
  - [+] a stored value > reads a JSON string as its text, as before

**js/core/support-report-format.test.js**

  - [+] formatSupportReport > handles a missing or malformed report instead of throwing
  - [+] formatSupportReport > states when it was generated and which format it is
  - [+] formatSupportReport > says up front that secrets were removed
  - [+] formatSupportReport > gives the version and architecture
  - [+] formatSupportReport > gives each managed service its state and whether it starts at boot
  - [+] formatSupportReport > says whether each config is AG-managed or hand-written
  - [+] formatSupportReport > surfaces a failed unit outside the AG set
  - [+] formatSupportReport > reports a library path that exists but cannot be read
  - [+] formatSupportReport > says when MPD has never indexed
  - [+] formatSupportReport > includes the redacted config lines and what was removed
  - [+] formatSupportReport > prints a section the core could not collect rather than dropping it
  - [+] formatSupportReport > still renders every other section when one failed
  - [+] formatSupportReport > renders an empty report without throwing
  - [+] formatSupportReport > says a box has no local library rather than showing an empty list
  - [+] formatSupportReport > marks a config file that is missing
  - [+] formatSupportReport > rounds the load average
  - [+] formatSupportReport > keeps a space between a long label and its value
  - [+] formatSupportReport > marks a package unsupported on this architecture
  - [+] formatSupportReport — why a package cannot be installed > says a source that could not be asked could not be asked
  - [+] formatSupportReport — why a package cannot be installed > names the package in the way rather than the architecture
  - [+] formatSupportReport — why a package cannot be installed > gives the vendor's own no
  - [+] formatSupportReport — why a package cannot be installed > falls back to the card's words when the core sends no reason
  - [+] formatSupportReport — why a package cannot be installed > keeps the architecture sentence for the one case it describes
  - [+] formatSupportReport — why a package cannot be installed > says nothing about a package that can be installed
  - [+] formatSupportReport — v2 sections > reports NTP not synchronizing — the silent killer
  - [+] formatSupportReport — v2 sections > reports an unreachable licence server with its error
  - [+] formatSupportReport — v2 sections > gives the UI its own version line
  - [+] formatSupportReport — v2 sections > flags a certificate that does not name the current address
  - [+] formatSupportReport — v2 sections > says the CA signs the served certificate
  - [+] formatSupportReport — v2 sections > treats an absent download token as the normal public-releases state
  - [+] formatSupportReport — v2 sections > reports MEASURED access to the releases repo, with the latest version
  - [+] formatSupportReport — v2 sections > says when the box is up to date
  - [+] formatSupportReport — v2 sections > reports refused access as what breaks updates
  - [+] formatSupportReport — v2 sections > never converts a GitHub rate limit into a verdict
  - [+] formatSupportReport — v2 sections > warns on a world-readable .env and lists missing keys by name
  - [+] formatSupportReport — v2 sections > shows storage in terabytes when it is terabytes
  - [+] formatSupportReport — v2 sections > shows the live stream — the bit-perfect proof
  - [+] formatSupportReport — v2 sections > renders MPD stats even on a streaming-only box
  - [+] formatSupportReport — v2 sections > renders journal lines, and silence as a real answer
  - [+] formatSupportReport — v2 sections > renders an idle stream list as a statement, not an absence
  - [+] formatSupportReport — v2 sections > states when the .env does not exist at all
  - [+] formatSupportReport — v2 sections > a failed v2 section prints its error and sinks nothing
  - [+] formatSupportReport — AV network > lists each renderer with its host and marks this box
  - [+] formatSupportReport — AV network > lists media servers such as MinimServer
  - [+] formatSupportReport — AV network > reports HQPlayer reachable with its engine state
  - [+] formatSupportReport — AV network > reports an unreachable Roon Core as the diagnosis it is
  - [+] formatSupportReport — AV network > says none found rather than showing an empty list
  - [+] formatSupportReport — AV network > marks the interface carrying the default route
  - [+] formatSupportReport — links, USB speed, audio tuning > gives each wired link its negotiated speed — the 100 Mb gigabit port
  - [+] formatSupportReport — links, USB speed, audio tuning > says WHY the wifi rate is unknown instead of pretending
  - [+] formatSupportReport — links, USB speed, audio tuning > gives a measured wifi link its bitrate, signal and ssid
  - [+] formatSupportReport — links, USB speed, audio tuning > shows the local time next to the timezone
  - [+] formatSupportReport — links, USB speed, audio tuning > names the USB link speed of the DAC
  - [+] formatSupportReport — links, USB speed, audio tuning > shows the current CPU frequency with the governor
  - [+] formatSupportReport — links, USB speed, audio tuning > says a Raspberry Pi short of power is slowed down, where Linux would give the speed it asked for
  - [+] formatSupportReport — links, USB speed, audio tuning > renders live scheduling with accounting and drop-ins
  - [+] formatSupportReport — links, USB speed, audio tuning > flags a drop-in that did not apply — configured vs live
  - [+] formatSupportReport — kernel, boots, ro, restarts, backups, network finds > marks a read-only filesystem as the failure it is
  - [+] formatSupportReport — kernel, boots, ro, restarts, backups, network finds > unmasks a crash-looping unit hidden by Restart=always
  - [+] formatSupportReport — kernel, boots, ro, restarts, backups, network finds > reads what accounting counts — memory and cpu per unit
  - [+] formatSupportReport — kernel, boots, ro, restarts, backups, network finds > says an unconfigured HQPlayer was still FOUND on the network
  - [+] formatSupportReport — kernel, boots, ro, restarts, backups, network finds > names this box's own HQPlayer while it plays, with the card's choice alongside
  - [+] formatSupportReport — kernel, boots, ro, restarts, backups, network finds > says when the box's own runs with nothing chosen in the card
  - [+] formatSupportReport — kernel, boots, ro, restarts, backups, network finds > names the card's instance and whether the music goes to it
  - [+] formatSupportReport — kernel, boots, ro, restarts, backups, network finds > says the state could not be read rather than "not configured"
  - [+] formatSupportReport — kernel, boots, ro, restarts, backups, network finds > says an unconfigured Roon Core announces itself
  - [+] formatSupportReport — kernel, boots, ro, restarts, backups, network finds > counts the backups behind each config
  - [+] formatSupportReport — kernel, boots, ro, restarts, backups, network finds > surfaces hardware kernel warnings — the DAC reset
  - [+] formatSupportReport — kernel, boots, ro, restarts, backups, network finds > shows the boot history that reframes a ticket
  - [+] formatSupportReport — kernel, boots, ro, restarts, backups, network finds > states kernel silence as an answer
  - [+] formatSupportReport — post-review corrections > a box without Roon says "not in use", never a false UNREACHABLE
  - [+] formatSupportReport — post-review corrections > keys on code defaults read as inventory, not as an alarm
  - [+] formatSupportReport — a failed measurement is never a negative diagnosis > a v1 core: absent v2 sections are stated as absent, not fabricated
  - [+] formatSupportReport — a failed measurement is never a negative diagnosis > a failed gateway or DNS read is shown as a failed read
  - [+] formatSupportReport — a failed measurement is never a negative diagnosis > a failed live scheduling probe falls back to configured values and says so
  - [+] formatSupportReport — a failed measurement is never a negative diagnosis > a failed unit query still shows kernel warnings and boot history
  - [+] formatSupportReport — a failed measurement is never a negative diagnosis > kernel and boot read failures are rendered, not swallowed
  - [+] formatSupportReport — a failed measurement is never a negative diagnosis > an unreadable /proc/asound/cards is not "no DAC"
  - [+] formatSupportReport — a failed measurement is never a negative diagnosis > backups are shown even for a config file that is missing
  - [+] formatSupportReport — a probe that could not run never reads as a negative > a streaming account whose probe failed is unknown, not "not signed in"
  - [+] formatSupportReport — a probe that could not run never reads as a negative > renders a streaming service the core added that the UI never heard of
  - [+] formatSupportReport — a probe that could not run never reads as a negative > probe_errors is never rendered as if it were a streaming service
  - [+] formatSupportReport — a probe that could not run never reads as a negative > a masked unit is not called missing
  - [+] formatSupportReport — a probe that could not run never reads as a negative > an unknown load state is reported neutrally, never as absence
  - [+] formatSupportReport — a probe that could not run never reads as a negative > a unit that is not installed is said to be missing, not tuned
  - [+] formatSupportReport — what the box does, not only what AG believes > tells two outputs of the same card apart
  - [+] formatSupportReport — what the box does, not only what AG believes > never prints the same USB id twice on one line
  - [+] formatSupportReport — what the box does, not only what AG believes > still names the USB id when the label does not carry it
  - [+] formatSupportReport — what the box does, not only what AG believes > says nothing about the config device when the core did not send one
  - [+] formatSupportReport — what the box does, not only what AG believes > reports an unreadable config device as such, distinctly from an absent field
  - [+] formatSupportReport — what the box does, not only what AG believes > shows the device each config actually names
  - [+] formatSupportReport — what the box does, not only what AG believes > flags a config that plays somewhere other than the pinned output
  - [+] formatSupportReport — what the box does, not only what AG believes > says nothing about agreement when there is no pin to compare against
  - [+] formatSupportReport — the facts a certificate incident turns on > dates the served certificate, not only its expiry
  - [+] formatSupportReport — the facts a certificate incident turns on > dates and fingerprints the authority, which an upgrade never reissues
  - [+] formatSupportReport — the facts a certificate incident turns on > says a leased address is leased
  - [+] formatSupportReport — the facts a certificate incident turns on > reports the name the box announces, as avahi gives it
  - [+] formatSupportReport — the facts a certificate incident turns on > still says something on a box where nothing announces the name
  - [+] formatSupportReport — the facts a certificate incident turns on > does not turn "could not ask" into "announces nothing"
  - [+] formatSupportReport — the facts a certificate incident turns on > gives the address to type, the LAN one first
  - [+] formatSupportReport — the facts a certificate incident turns on > drops the port when it is the scheme default
  - [+] formatSupportReport — the facts a certificate incident turns on > drops a port that arrives as text just the same
  - [+] formatSupportReport — the facts a certificate incident turns on > gives no address where the interface did not answer
  - [+] formatSupportReport — the facts a certificate incident turns on > does not offer a name whose daemon is known to be down
  - [+] formatSupportReport — the facts a certificate incident turns on > keeps the name avahi itself returned when systemd could not be asked
  - [+] formatSupportReport — the facts a certificate incident turns on > still gives an address on a box that announces nothing
  - [+] formatSupportReport — the facts a certificate incident turns on > falls back to the name when the LAN address could not be read
  - [+] formatSupportReport — the facts a certificate incident turns on > prints no address line when it has neither half
  - [+] formatSupportReport — the facts a certificate incident turns on > omits the issue date rather than printing undefined
  - [+] formatSupportReport — the facts a certificate incident turns on > compares the announced name without case, as DNS does
  - [+] formatSupportReport — the facts a certificate incident turns on > flags an announced name the certificate does not carry
  - [+] formatSupportReport — the facts a certificate incident turns on > explains no_license instead of letting it read as a refusal
  - [+] formatSupportReport — the facts a certificate incident turns on > dates the self-update, so "done" says when
  - [+] formatSupportReport — the facts a certificate incident turns on > marks MPD's last error as undated, since MPD keeps it until cleared
  - [+] formatSupportReport — the journal says what it holds, and what it does not > announces errors and warnings, and shows the reason below the message
  - [+] formatSupportReport — the journal says what it holds, and what it does not > says a silence is only that of the week when the journal covers it
  - [+] formatSupportReport — the journal says what it holds, and what it does not > counts what did not fit, apart for the units and the kernel
  - [+] formatSupportReport — the journal says what it holds, and what it does not > says when there was too much to read, apart for the units and the kernel
  - [+] formatSupportReport — the journal says what it holds, and what it does not > shows what one reading brought when the other failed
  - [+] formatSupportReport — the journal says what it holds, and what it does not > does not lend an older core what it never read
  - [+] formatSupportReport — a library whose disk is not there > names what a folder in good order is served from
  - [+] formatSupportReport — a library whose disk is not there > says a share is not mounted, which "exists, readable" hid
  - [+] formatSupportReport — a library whose disk is not there > says a share does not answer, which is neither present nor missing
  - [+] formatSupportReport — a library whose disk is not there > gives the reason a folder could not be read
  - [+] formatSupportReport — a library whose disk is not there > gives the address of a share that would not mount, not the disk of the box: { no_answer: '5 s' }
  - [+] formatSupportReport — a library whose disk is not there > gives the address of a share that would not mount, not the disk of the box: { error: 'No such device' }
  - [+] formatSupportReport — a library whose disk is not there > does not name a disk for a folder that is not on it
  - [+] formatSupportReport — a library whose disk is not there > reads as before from a core that says no more
  - [+] formatSupportReport — a library whose disk is not there > gives MPD's state and its volume, zero included
  - [+] formatSupportReport — services and packages > marks a failed service, and says a masked one is
  - [+] formatSupportReport — services and packages > says what a failed unit is, once
  - [+] formatSupportReport — services and packages > says what systemd did not answer, and shows what it did
  - [+] formatSupportReport — services and packages > says a package installed and not running yet needs a restart
  - [+] formatSupportReport — an output that is not there > says the chosen DAC is not detected
  - [+] formatSupportReport — an output that is not there > says nothing of the kind when it is there, or when the core does not tell
  - [+] formatSupportReport — an output that is not there > calls a file Audiogravity never generates its vendor's, whatever its output
  - [+] formatSupportReport — an output that is not there > reads the service the selection comes from: AirPlay's when MPD has none
  - [+] formatSupportReport — an output that is not there > says a source of music is not mounted
  - [+] formatSupportReport — an output that is not there > does not present as running what a stopped service would run with
  - [+] formatSupportReport — where the music goes, and what answers on the network > names the output the library plays on
  - [+] formatSupportReport — where the music goes, and what answers on the network > lists the Cast and AirPlay speakers with their model
  - [+] formatSupportReport — where the music goes, and what answers on the network > tells none found, not searched and could not search apart
  - [+] formatSupportReport — where the music goes, and what answers on the network > gives Roon the state its card shows
  - [+] formatSupportReport — where the music goes, and what answers on the network > names the machine, its processor and its memory
  - [+] formatSupportReport — where the music goes, and what answers on the network > says which build of its version the core is, as for the interface
  - [+] formatSupportReport — where the music goes, and what answers on the network > says "no carrier" only when the box was asked and has none
  - [+] formatSupportReport — where the music goes, and what answers on the network > names the account that has no subscription, and lists it as nothing else
  - [+] formatSupportReport — which program has the sound card > names the one that plays
  - [+] formatSupportReport — which program has the sound card > names the one that keeps the card and plays nothing
  - [+] formatSupportReport — which program has the sound card > says when nobody can tell, and nothing for a core that was not asked

**js/core/sw-update.test.js**

  - [+] applyUpdates > tells a worker found while the page is open to take over, once it is installed
  - [+] applyUpdates > tells a worker already waiting when the page registers
  - [+] applyUpdates > tells a worker still installing when the page registers, once installed
  - [+] applyUpdates > tells it once only, should its updatefound come after all
  - [+] applyUpdates > tells nothing, and says nothing, on a first install
  - [+] applyUpdates > still tells the new worker after a hard reload, which leaves the page without a controller
  - [+] applyUpdates > leaves a worker whose install failed
  - [+] applyUpdates > tells each new worker, one after another
  - [+] a told worker that does not take over > reloads the page once the wait is over — a worker found while the page is open
  - [+] a told worker that does not take over > reloads the page once the wait is over — a worker already waiting
  - [+] a told worker that does not take over > leaves the page alone when the worker took over
  - [+] a told worker that does not take over > records the reload, so that the next one waits
  - [+] a told worker that does not take over > within five minutes of its last reload, tells the worker but announces and reloads nothing
  - [+] a told worker that does not take over > reloads again once those five minutes are over
  - [+] a told worker that does not take over > does not reload without session storage to guard against a loop
  - [+] the periodic check > tells a worker still waiting again, and reloads if the five minutes are over
  - [+] the periodic check > does nothing when no worker waits
  - [+] the page > hands its registration over once registered, and tells a waiting worker at each check
  - [+] SKIP_WAITING > is the message sw.js answers with skipWaiting()

**js/core/systemd-settings.test.js**

  - [+] sameSettings > says so of two readings of the same settings
  - [+] sameSettings > sees one field changed, set or removed
  - [+] sameSettings > sees a switch turned on or off
  - [+] sameSettings > takes unset, empty and switched off for the same, as the editor shows them
  - [+] sameSettings > takes a number and its text for the same, and 0 for a value
  - [+] sameSettings > sees a field that only one of them names, whichever it is
  - [+] withOwnChanges > keeps what changed elsewhere, with what the user changed on top
  - [+] withOwnChanges > shows the user's value for a field changed on both sides
  - [+] withOwnChanges > keeps a field the user emptied empty, though the box still has it
  - [+] withOwnChanges > keeps a box the user unticked unticked
  - [+] withOwnChanges > follows the box for a field the user left alone, removed there included
  - [+] withOwnChanges > changes neither set it is given

**js/core/versions.test.js**

  - [+] bareVersion > reads "0.9.65" as "0.9.65"
  - [+] bareVersion > reads "v0.9.65" as "0.9.65"
  - [+] bareVersion > reads "V1.0.0" as "1.0.0"
  - [+] bareVersion > reads "0.9.65-dev" as "0.9.65"
  - [+] bareVersion > reads "0.9.65+build.7" as "0.9.65"
  - [+] bareVersion > reads "v0.9.10-dev+abc" as "0.9.10"
  - [+] bareVersion > reads "  v0.9.65 " as "0.9.65"
  - [+] bareVersion > reads "1.0.0-rc.1" as "1.0.0-rc.1"
  - [+] bareVersion > reads "v1.0.0-rc.10+build.3" as "1.0.0-rc.10"
  - [+] bareVersion > keeps a release candidate apart from its final release
  - [+] bareVersion > is empty for null
  - [+] bareVersion > is empty for undefined
  - [+] bareVersion > is empty for ""

**js/components/atoms/ag-badge.test.js**

  - [+] a clickable badge > is a button of type "button", drawn as a badge, carrying its label (0.04s)
  - [+] a clickable badge > fires badge-click with its type and label
  - [+] a clickable badge > does not submit the form around it
  - [+] a badge that is not clickable > is plain text: no button, nothing fired
  - [+] a badge that is not clickable > becomes a button when it turns clickable

**js/components/atoms/ag-dsd-delivery.test.js**

  - [+] ag-dsd-delivery > says nothing when the DAC receives DSD
  - [+] ag-dsd-delivery > says nothing while the core cannot tell
  - [+] ag-dsd-delivery > tags DoP, neutrally
  - [+] ag-dsd-delivery > warns of a conversion to PCM
  - [+] ag-dsd-delivery > knows no other way

**js/components/atoms/ag-halloween-spiders.test.js**

  - [+] ag-halloween-spiders > draws nothing on another day (0.02s)
  - [+] ag-halloween-spiders > lets its spiders down on Halloween, out of reach of pointers and screen readers (0.04s)
  - [+] ag-halloween-spiders > lets them down when the day comes and takes them in when it ends, without a reload
  - [+] ag-halloween-spiders > draws, measures and watches nothing for a viewer who asks for less motion
  - [+] ag-halloween-spiders > lets its threads out below what is fixed at the top, measured, and again on a resize (0.01s)
  - [+] ag-halloween-spiders > measures again at the next frame: the bar is drawn by a component of its own, later
  - [+] ag-halloween-spiders > follows the offline banner as it comes and goes, and the tabs as they change shape
  - [+] ag-halloween-spiders > stops watching once the spiders are gone, and once removed
  - [+] ag-halloween-spiders > measures nothing while the app's Animations setting is off, and again once it is on
  - [+] ag-halloween-spiders > measures nothing and listens to no resize on another day
  - [+] ag-halloween-spiders — its stylesheet and its place > hangs from the top of the content, clipped there, at the page layer's lowest step, and takes no pointer
  - [+] ag-halloween-spiders — its stylesheet and its place > lives in the page's own layer: a window opened in a page covers it
  - [+] ag-halloween-spiders — its stylesheet and its place > shows no spider to a viewer who asks for less motion, nor on paper
  - [+] ag-halloween-spiders — its stylesheet and its place > draws in the page's ink, spins no web, and moves whole elements only
  - [+] ag-halloween-spiders — its stylesheet and its place > is loaded with the app

**js/components/atoms/ag-library-cover.test.js**

  - [+] ag-library-cover — deferred image loading > marks the cover image as lazy so off-screen rows cost nothing (0.04s)
  - [+] ag-library-cover — deferred image loading > still points at the requested cover
  - [+] ag-library-cover — deferred image loading > draws the note behind a row of the listening history (0.01s)
  - [+] ag-library-cover — deferred image loading > renders no image at all when there is no cover, so nothing is requested
  - [+] ag-library-cover — deferred image loading > drops the image once it has failed, instead of retrying on every render
  - [+] ag-library-cover — missing artwork > draws the music note behind a coverless album
  - [+] ag-library-cover — missing artwork > draws the music note behind a coverless playlist
  - [+] ag-library-cover — missing artwork > draws the music note behind a coverless track
  - [+] ag-library-cover — missing artwork > draws the music note behind a coverless note
  - [+] ag-library-cover — missing artwork > draws it too once a cover has failed to load
  - [+] ag-library-cover — missing artwork > keeps its own picture for a container, which is not artwork
  - [+] ag-library-cover — missing artwork > keeps its own picture for a radio, which is not artwork
  - [+] ag-library-cover — missing artwork > keeps its own picture for a list, which is not artwork
  - [+] ag-library-cover — missing artwork > keeps its own picture for a next, which is not artwork
  - [+] ag-library-cover — missing artwork > keeps its own picture for a queue, which is not artwork
  - [+] ag-library-cover — missing artwork > keeps its own picture for a play, which is not artwork
  - [+] ag-library-cover — banner artwork > is square by default: the height matches the width
  - [+] ag-library-cover — banner artwork > halves the height when the artwork is a banner
  - [+] ag-library-cover — banner artwork > recomputes the height when the size alone changes on a cell already wide
  - [+] ag-library-cover — banner artwork > restores a square cell when the artwork stops being a banner

**js/components/atoms/ag-library-playlist-btn.test.js**

  - [+] ag-library-playlist-btn > reports the tap as playlist-add, to a listener above it (0.04s)
  - [+] ag-library-playlist-btn > never lets the tap reach the card that plays the album
  - [+] ag-library-playlist-btn > draws the row variant with its own class
  - [+] ag-library-playlist-btn > draws the card variant with its own class
  - [+] ag-library-playlist-btn > draws the player variant with its own class
  - [+] ag-library-playlist-btn > falls back to the row look for an unknown variant
  - [+] ag-library-playlist-btn > is named for assistive technology, and the name can be changed
  - [+] ag-library-playlist-btn — its three modes > the add mode fires playlist-add and is named "Add to playlist"
  - [+] ag-library-playlist-btn — its three modes > the remove mode fires playlist-remove and is named "Remove from the playlist"
  - [+] ag-library-playlist-btn — its three modes > the open mode fires playlist-open and is named "Open the playlist"
  - [+] ag-library-playlist-btn — its three modes > takes the bottom-left corner of a cover to open a playlist, which has no ★ there
  - [+] ag-library-playlist-btn — its three modes > keeps the row look in every mode, beside the other row controls
  - [+] ag-library-playlist-btn — its three modes > falls back to "add" for an unknown mode
  - [+] ag-library-playlist-btn — its three modes > never lets an "open" reach the card that plays the playlist

**js/components/atoms/ag-license-badge.test.js**

  - [+] ag-license-badge > says Lifetime for a perpetual licence (0.03s)
  - [+] ag-license-badge > does not say Lifetime for a licence bought with an end date
  - [+] ag-license-badge > names an ended term instead of falling through to "No license"
  - [+] ag-license-badge > paints an ended term as a warning, never as critical (0.01s)
  - [+] ag-license-badge > still paints a tampered file as critical
  - [+] ag-license-badge > counts down the trial
  - [+] ag-license-badge > falls back to "No license" only for an unknown status

**js/components/atoms/ag-pipeline-link.test.js**

  - [+] what a link writes > is the format it carries (0.07s)
  - [+] what a link writes > is FULL RES above it when the cable carries it whole (0.01s)
  - [+] what a link writes > is nothing when no sound flows, or its format is not known
  - [+] what a link writes > leaves out the latency and the buffer fill an older core sends

**js/components/atoms/ag-pipeline-node.test.js**

  - [+] serviceFormatLabel > writes the bit depth of a lossless file
  - [+] serviceFormatLabel > writes the bitrate of a lossy stream, which has no bit depth
  - [+] serviceFormatLabel > keeps what it has when part of it is missing
  - [+] serviceFormatLabel > writes nothing when nothing is known
  - [+] serviceFormatLabel > writes the player's "ALAC | 16bit | 44.1kHz" as the other rows are written
  - [+] serviceFormatLabel > writes the player's "FLAC | 24bit | 96kHz" as the other rows are written
  - [+] serviceFormatLabel > writes the player's "MP3 | 44.1kHz" as the other rows are written
  - [+] serviceFormatLabel > writes the player's "AAC | 256kbps | 48kHz" as the other rows are written
  - [+] serviceFormatLabel > writes the player's "16bit | 44.1kHz" as the other rows are written
  - [+] serviceFormatLabel > writes the player's "44.1kHz" as the other rows are written
  - [+] serviceFormatLabel > writes the player's "ALAC" as the other rows are written
  - [+] serviceFormatLabel > writes the player's "DSD | DSD64" as the other rows are written
  - [+] serviceFormatLabel > writes the player's "DSD" as the other rows are written
  - [+] renderPipelineNode — the format a device node writes > writes Roon's track on the server with the player's format: 44.1kHz
  - [+] renderPipelineNode — the format a device node writes > writes Roon's track on the server with the player's format: 16bit | 44.1kHz
  - [+] renderPipelineNode — the format a device node writes > writes Roon's track on the server with the player's format: ALAC | 16bit | 44.1kHz
  - [+] renderPipelineNode — the format a device node writes > writes Roon's track on the server with the player's format: DSD | DSD64
  - [+] renderPipelineNode — the format a device node writes > writes the format of what the box's Roon Server plays in another room on its row
  - [+] renderPipelineNode — the format a device node writes > composes no format of its own for the server: a codec there was a guess
  - [+] renderPipelineNode — the format a device node writes > writes a lossy stream's bitrate on the service row that plays it
  - [+] renderPipelineNode — a track stops before the format of its line > on the row of a service: mpd (0.08s)
  - [+] renderPipelineNode — a track stops before the format of its line > on the row of a service: roonserver
  - [+] renderPipelineNode — a track stops before the format of its line > on the server, both its lines: 16bit | 44.1kHz (0.02s)
  - [+] renderPipelineNode — a track stops before the format of its line > on the server, both its lines: ALAC | 24bit | 192kHz
  - [+] renderPipelineNode — a track stops before the format of its line > is written whole when it fits, its artist known or not: Miles D.
  - [+] renderPipelineNode — a track stops before the format of its line > is written whole when it fits, its artist known or not: null

**js/components/atoms/ag-sparkline.test.js**

  - [+] placeOnSlots — a window with a width of its own > puts the newest measurement in the last slot
  - [+] placeOnSlots — a window with a width of its own > skips what was not measured but keeps its slot
  - [+] placeOnSlots — a window with a width of its own > keeps only the newest values when there are more than slots
  - [+] placeOnSlots — a window with a width of its own > uses one slot per value without a window
  - [+] placeOnSlots — a window with a width of its own > survives no data at all
  - [+] measuredRuns — a gap splits the line > cuts where a slot has no measurement
  - [+] monotonePath — smooth, never beyond a measurement > keeps every control point within the measured range
  - [+] monotonePath — smooth, never beyond a measurement > draws a straight segment between two points
  - [+] 'area' variant > draws the first measurements on the right, not across the chart (0.05s)
  - [+] 'area' variant > leaves a gap where a measurement is missing
  - [+] 'area' variant > starts its scale at zero: a stable value is a line high up, not mid-chart
  - [+] 'area' variant > draws the second series as a thin line in its own colour (0.02s)
  - [+] 'area' variant > takes its colours as CSS, so a var() resolves without JS
  - [+] 'area' variant > draws a measurement alone between two gaps as a point
  - [+] 'area' variant > draws a lone point of the second series too
  - [+] 'area' variant > marks no current value when the newest slot is empty
  - [+] 'area' variant > lines both series up on the right when no window is set
  - [+] 'area' variant > draws nothing but its base line before the first measurement
  - [+] 'bars' variant > draws one bar per measured value, the latest marked
  - [+] 'bars' variant > keeps a 1 px bar for a measured zero, and none for a gap
  - [+] 'bars' variant > marks no bar as current when the newest slot is empty
  - [+] 'bars' variant > places its bars from the right of the window
  - [+] 'bars' variant > prints its captions above the bars
  - [+] 'line' variant — unchanged for the charts that use it > keeps its 2px stroke and its gradient fill by default (0.15s)
  - [+] 'line' variant — unchanged for the charts that use it > still honours an explicit width
  - [+] 'line' variant — unchanged for the charts that use it > is what a sparkline without a variant draws

**js/components/atoms/ag-stat-box.test.js**

  - [+] a stat box > writes its unit after the value, not in the label (0.04s)
  - [+] the stat boxes of the app > never put "µ" in a label, which capitals turn into an M (0.03s)

**js/components/atoms/ag-switch-filter-bar.test.js**

  - [+] ag-switch > names its checkbox with its label (0.03s)
  - [+] ag-switch > adds no name when it has no label
  - [+] ag-filter-bar > says which option is chosen (0.02s)

**js/components/atoms/ag-theme-toggle.test.js**

  - [+] ag-theme-toggle > takes its initial state from the document, not from a default (0.04s)
  - [+] ag-theme-toggle > offers the appearance you are not in
  - [+] ag-theme-toggle > hands the click to the shared switch (0.02s)
  - [+] ag-theme-toggle > follows the page when Automatic turns it dark under the form
  - [+] ag-theme-toggle > stops following once gone
  - [+] ag-theme-toggle > stores a palette of its own choosing, which leaves Automatic
  - [+] ag-theme-toggle > announces the change to whoever is listening

**js/components/molecules/account-reload.test.js**

  - [+] accountKey — what tells one state of an account from another > is the same for every answer that is not signed in
  - [+] accountKey — what tells one state of an account from another > names the account: Qobuz and Tidal by user_id, HRA by username
  - [+] accountKey — what tells one state of an account from another > reads an unknown subscription as one, as the library does
  - [+] accountKey — what tells one state of an account from another > tells a plan that ended from a running one
  - [+] accountKey — what tells one state of an account from another > leaves out the plan name and the quality asked for: the library offers the same
  - [+] reloadAccount — read again, and tell the page of a change > reads quietly: the card keeps what it shows until the answer comes
  - [+] reloadAccount — read again, and tell the page of a change > tells the page nothing when nothing changed
  - [+] reloadAccount — read again, and tell the page of a change > tells the page when the account was signed out from another device
  - [+] reloadAccount — read again, and tell the page of a change > and when another account was signed in, or the plan ended
  - [+] reloadAccount — read again, and tell the page of a change > tells nothing on a failed read: the card kept what it showed
  - [+] reloadAccount — read again, and tell the page of a change > lets the card adopt the change before the page is told

**js/components/molecules/ag-airplay-access-dialog.test.js**

  - [+] a code > is asked for as the dialog opens, once, and never retried
  - [+] a code > typed and accepted, the box holds the pairing
  - [+] a code > nothing typed, nothing is sent
  - [+] a code > refused, the pairing has ended: the reason, and a new code on Try again
  - [+] a code > not a code, the speaker still waits for one: the field stays
  - [+] a code > a speaker that shows no code says why, and leaves nothing to end
  - [+] dismissing > ends the pairing under way, so that the code leaves the speaker's screen
  - [+] dismissing > drops the answer of an earlier opening
  - [+] dismissing > a new opening starts from nothing
  - [+] a password > is asked for with no request, then kept, never retried
  - [+] a password > refused, the field stays with the reason
  - [+] a password > a control character is said in words, not as the field list
  - [+] a password > on its way, it is waited for: the box would keep it unannounced
  - [+] render > a code: a numeric field, nothing to fill it from
  - [+] render > while the speaker is asked, it says so, with no field
  - [+] render > the code on its way: Pairing…
  - [+] render > a password: hidden, never filled with the box's own sign-in, the core's limit
  - [+] render > the main button waits for something typed
  - [+] render > an error is announced
  - [+] render > no speaker, nothing
  - [+] render > closed by a parent that clears its speaker, the modal stays drawn, closed (0)
  - [+] render > closed by a parent that clears its speaker, the modal stays drawn, closed (1)

**js/components/molecules/ag-airplay-renderer-card.test.js**

  - [+] what a speaker asks for > { access: 'open', access_granted: true } needs access: false
  - [+] what a speaker asks for > { access: 'pin', access_granted: false } needs access: true
  - [+] what a speaker asks for > { access: 'pin', access_granted: true } needs access: false
  - [+] what a speaker asks for > { access: 'password', access_granted: false } needs access: true
  - [+] what a speaker asks for > { access: 'password', access_granted: true } needs access: false
  - [+] what a speaker asks for > { access: 'unsupported', access_granted: false } needs access: false
  - [+] what a speaker asks for > null needs access: false
  - [+] what a speaker asks for > the line says its AirPlay, what it asks for that the box does not hold, then its address
  - [+] what a speaker asks for > says nothing of what the box already holds
  - [+] what a speaker asks for > a speaker's AirPlay: AirPlay 2, or the first version
  - [+] AgAirPlayRendererCard._load > keeps the AirPlay speakers, and reads the selected one
  - [+] AgAirPlayRendererCard._load > hears its own kind's status event
  - [+] AgAirPlayRendererCard selection > an open speaker: its id alone, then the change announced
  - [+] AgAirPlayRendererCard selection > the tracks that did not follow are told
  - [+] AgAirPlayRendererCard selection > the selected speaker: nothing sent
  - [+] AgAirPlayRendererCard selection > a code the box does not hold: asked for first
  - [+] AgAirPlayRendererCard selection > a password the box does not hold: asked for first
  - [+] AgAirPlayRendererCard selection > once given, the speaker is selected
  - [+] AgAirPlayRendererCard selection > given from the selected speaker's card, the list is read again, nothing selected
  - [+] AgAirPlayRendererCard selection > held already: selected straight away
  - [+] AgAirPlayRendererCard selection > a refusal is shown as the core words it, and announces nothing
  - [+] AgAirPlayRendererCard selection > disconnect deselects the speaker through its own route, and enables no output of the box
  - [+] AgAirPlayRendererCard render > nothing before the first load ends
  - [+] AgAirPlayRendererCard render > in the Outputs tab: the selected speaker shows Disconnect, a tap on another plays there
  - [+] AgAirPlayRendererCard render > in Manage: the selected speaker is only shown — no Pair there — the others are swipeable
  - [+] AgAirPlayRendererCard render > a speaker not selected says its AirPlay, what it asks for and its address, never that it is offline
  - [+] AgAirPlayRendererCard render > the selected speaker that has lost its pairing offers Pair, which asks for the code
  - [+] AgAirPlayRendererCard render > a paired one offers nothing more
  - [+] AgAirPlayRendererCard render > a password one always offers Password: a wrong one cannot be told from a busy receiver
  - [+] AgAirPlayRendererCard render > a search lists only the speakers not known yet, with what each is and asks for
  - [+] AgAirPlayRendererCard render > every speaker says its address: two of one name are told apart, and one alone says it too
  - [+] AgAirPlayRendererCard render > a search that found nothing new says so
  - [+] AgAirPlayRendererCard render > a search that failed says why, not that nothing was found
  - [+] AgAirPlayRendererCard render > the dialog opens for the speaker asked about, and closes when dismissed

**js/components/molecules/ag-announcement-banner.test.js**

  - [+] ag-announcement-banner — localStorage helpers > getDismissed returns empty Set when storage is empty
  - [+] ag-announcement-banner — localStorage helpers > getDismissed survives malformed JSON without throwing
  - [+] ag-announcement-banner — localStorage helpers > saveDismissed + getDismissed round-trip
  - [+] ag-announcement-banner — _icon > returns the matching Lucide icon for each known type
  - [+] ag-announcement-banner — _icon > falls back to the info icon for unknown type
  - [+] ag-announcement-banner — _emitBadge > emits count=0 when all announcements are dismissed
  - [+] ag-announcement-banner — _emitBadge > emits correct count with partial dismissals
  - [+] ag-announcement-banner — _emitBadge > emits count=N when nothing is dismissed

**js/components/molecules/ag-back-to-top.test.js**

  - [+] ag-back-to-top > is a real button with a name, hidden while it follows nothing (0.05s)
  - [+] ag-back-to-top > shows once the pane has scrolled by more than its own height, not before (0.01s)
  - [+] ag-back-to-top > draws the share of the pane read as the ring, out of 100
  - [+] ag-back-to-top > paints once per frame, however many scroll events arrive before it
  - [+] ag-back-to-top > keeps an empty ring and stays hidden on a pane with nothing to scroll
  - [+] ag-back-to-top > takes the pane back to its top, smoothly, and gives it the focus
  - [+] ag-back-to-top > makes the pane focusable, without a ring, for that one focus only
  - [+] ag-back-to-top > focuses a pane that has a tabindex of its own as it is, ring included
  - [+] ag-back-to-top > jumps instead of scrolling when animations are off in the settings
  - [+] ag-back-to-top > jumps too when the system asks for reduced motion
  - [+] ag-back-to-top > reads the pane again when it changes size, without a scroll
  - [+] ag-back-to-top > reads the length to read again when an image in the pane loads
  - [+] ag-back-to-top > does nothing when pressed while it follows no pane
  - [+] ag-back-to-top > stops following a pane it is moved away from, and any pane once off the page
  - [+] ag-back-to-top > follows its pane again when put back on the page
  - [+] ag-back-to-top stylesheet > takes the ring off the focused pane, after the base rule that draws it
  - [+] ag-back-to-top stylesheet > sits in its pane, held to the corner, and lets the pointer through while hidden
  - [+] ag-back-to-top stylesheet > stays round under the app's focus ring, which squares focused buttons
  - [+] ag-back-to-top stylesheet > keeps the pane's padding as its only offset, which the Manual pane gives the home bar

**js/components/molecules/ag-cast-renderer-card.test.js**

  - [+] AgCastRendererCard._load > keeps the Cast speakers, and reads the selected one
  - [+] AgCastRendererCard._load > forgets a stale status when no speaker is selected
  - [+] AgCastRendererCard._load > a failed load leaves empty lists
  - [+] AgCastRendererCard.reload — Manage shown again > reads the speakers again, the rows and the last search kept on screen
  - [+] AgCastRendererCard selection > selecting sends what the core connects with, and announces the change
  - [+] AgCastRendererCard selection > the tracks that did not follow are told
  - [+] AgCastRendererCard selection > selecting the selected speaker sends nothing
  - [+] AgCastRendererCard selection > a failed selection announces nothing
  - [+] AgCastRendererCard selection > a refusal is shown as the core words it: the music could not move there
  - [+] AgCastRendererCard selection > a refusal without words names the speaker
  - [+] AgCastRendererCard selection > disconnect deselects the speaker through its own route, and enables no output of the box
  - [+] AgCastRendererCard selection > disconnect reads the list again and tells the other cards
  - [+] AgCastRendererCard selection > a failed disconnect announces nothing, and lets the button go
  - [+] AgCastRendererCard selection > skips its own announcement, never the other card's
  - [+] AgCastRendererCard removal > a swipe removes nothing unless confirmed
  - [+] AgCastRendererCard removal > confirmed, the speaker is forgotten
  - [+] AgCastRendererCard removal > forgotten in Manage, the other cards are told: the Outputs tab drops it too
  - [+] AgCastRendererCard removal > refused by the core, tells no one and reads the list back
  - [+] AgCastRendererCard._onStatusEvent > keeps the state and the volume, and the reachability in the list
  - [+] AgCastRendererCard._onStatusEvent > a speaker selected from another phone becomes the selected one here
  - [+] AgCastRendererCard._onStatusEvent > a speaker it does not know yet reloads the list
  - [+] AgCastRendererCard._onStatusEvent > no speaker any more while one is shown selected reloads the list
  - [+] AgCastRendererCard._onStatusEvent > the volume slider sends the selected speaker its volume
  - [+] AgCastRendererCard render > nothing before the first load ends
  - [+] AgCastRendererCard render > a reload keeps the rows and, in Manage, the search button in place
  - [+] AgCastRendererCard render > in the Outputs tab: the selected speaker shows Disconnect, a tap on another plays there
  - [+] AgCastRendererCard render > the Outputs tab is the default, for a card mounted without a mode
  - [+] AgCastRendererCard render > in Manage: the selected speaker is only shown, the others are swipeable, and searched for
  - [+] AgCastRendererCard render > a search lists only the speakers not known yet
  - [+] AgCastRendererCard render > says "Google Cast" and its address under its name, selected or not, as the other speakers do
  - [+] AgCastRendererCard render > says of one found what it says of one known: "Google Cast" and its address, not its model
  - [+] AgCastRendererCard render > says "Google Cast" alone when the core holds no address for it
  - [+] AgCastRendererCard render > a search that found nothing new says so
  - [+] AgCastRendererCard render > a search that failed says why, not that nothing was found
  - [+] AgCastRendererCard render > a search that works again no longer shows the failure

**js/components/molecules/ag-chain-line.test.js**

  - [+] ag-chain-line > draws nothing before the first state: the chosen source, then the chain, would read as a change (0.02s)
  - [+] ag-chain-line > is a real button, naming both ends, the state and the format (0.04s)
  - [+] ag-chain-line > says Playing in green, the colour of the sound coming out
  - [+] ag-chain-line > says Paused while the player is paused, in grey
  - [+] ag-chain-line > with nothing in the player, names the source chosen and the queue's output, greyed
  - [+] ag-chain-line > names the Roon zone the page knows, at rest
  - [+] ag-chain-line > follows the source chosen while nothing plays
  - [+] ag-chain-line > says Unreachable in orange when the output chosen does not answer, the line greyed at rest
  - [+] ag-chain-line > says Unreachable in orange while something plays to an output that stopped answering
  - [+] ag-chain-line > does not say Unreachable of a Roon zone, at rest, for the queue's output
  - [+] ag-chain-line > keeps both ends whole and lets HQPlayer, in between, give way
  - [+] ag-chain-line > re-renders nothing for a tick that changes nothing it says
  - [+] ag-chain-line > takes a lossy stream's new bitrate: the line writes it
  - [+] ag-chain-line > takes a change of the source the player names
  - [+] ag-chain-line > takes a change of the output the player plays on
  - [+] ag-chain-line > takes a Roon zone of another room, the output named in the box's place
  - [+] ag-chain-line > opens the full-screen player on what plays now, on a tap
  - [+] ag-chain-line > leaves the shared stream when it leaves the page
  - [+] ag-chain-line > has a word for every state the line can be in

**js/components/molecules/ag-config-card.test.js**

  - [+] handleEdit > dispatches a bubbling edit-config event with the service id
  - [+] handleEdit > stops propagation so the tile click does not also fire
  - [+] provisioning state defaults > defaults provisionable and configured to false
  - [+] a Pro service on a Starter box (HQPlayer, its NAA) > shows the Pro padlock
  - [+] a Pro service on a Starter box (HQPlayer, its NAA) > leads EDIT CONFIG to the licence panel instead of a file the core refuses
  - [+] a Pro service on a Starter box (HQPlayer, its NAA) > leads the download there too, without asking for the file
  - [+] a Pro service on a Starter box (HQPlayer, its NAA) > fades both buttons, still tappable, as every locked control
  - [+] a Pro service on a Starter box (HQPlayer, its NAA) > wears the Pro tint, and a free service does not (0.02s)
  - [+] a Pro service on a Starter box (HQPlayer, its NAA) > shows no padlock and no fading on a free service
  - [+] a Pro service on a Starter box (HQPlayer, its NAA) > defaults to unlocked
  - [+] critical service > is tagged CRITICAL with a tint, not an outline shaped like EDIT CONFIG beside it
  - [+] critical service > is not tagged when the chain can do without it
  - [+] missing package > greys the tile out, like the Services and Profiles tabs do
  - [+] missing package > says the package is absent rather than leaving the tile blank
  - [+] missing package > points at the tab where the package is installed
  - [+] missing package > keeps the explanation out of the faded part of the tile
  - [+] missing package > drops the badges that would describe a service that is not there
  - [+] missing package > disables editing and downloading a file that is not there
  - [+] missing package > keeps the tile usable when the backend did not say either way
  - [+] package removed but its configuration file left behind > still says the package is gone
  - [+] package removed but its configuration file left behind > does not claim the file does not exist
  - [+] package removed but its configuration file left behind > keeps the file downloadable — it is on the box, whatever became of the package
  - [+] package removed but its configuration file left behind > still refuses to configure software that is not there
  - [+] package removed but its configuration file left behind > does not fade the buttons it deliberately left working
  - [+] installed service whose configuration file is missing > does not mark the tile unavailable
  - [+] installed service whose configuration file is missing > still reports what systemd says about the service
  - [+] installed service whose configuration file is missing > leaves the editor open so the file can be created
  - [+] installed service whose configuration file is missing > treats an unknown file state as present rather than disabling anything
  - [+] systemd state > shows a stopped service as stopped instead of showing nothing
  - [+] systemd state > shows a failed service as failed

**js/components/molecules/ag-format-strip.test.js**

  - [+] ag-format-strip — the hi-res highlight > highlights the format and the rate of a hi-res file (0.04s)
  - [+] ag-format-strip — the hi-res highlight > highlights nothing for a lossy stream, whatever its rate
  - [+] ag-format-strip — how a DSD track reaches the DAC > says nothing more when the DAC receives DSD (0.04s)
  - [+] ag-format-strip — how a DSD track reaches the DAC > warns under the format when the DSD was converted to PCM (0.06s)
  - [+] ag-format-strip — how a DSD track reaches the DAC > tags DoP under the format
  - [+] ag-format-strip — from one track to the next > is drawn for a format alone (0.03s)
  - [+] ag-format-strip — from one track to the next > is drawn for a sample_rate alone
  - [+] ag-format-strip — from one track to the next > is drawn for a bitrate alone
  - [+] ag-format-strip — from one track to the next > is drawn for a codec alone
  - [+] ag-format-strip — from one track to the next > keeps its place while the format of the next track is not known yet
  - [+] ag-format-strip — from one track to the next > is not drawn for a source that has named no format
  - [+] ag-format-strip — from one track to the next > is not drawn once nothing plays
  - [+] ag-format-strip — from one track to the next > goes by the format alone when it is told no source

**js/components/molecules/ag-governor-card.test.js**

  - [+] the THROTTLED badge > shows when the core says the core was throttled (0.05s)
  - [+] the THROTTLED badge > stays away otherwise, whatever the count (0.01s)
  - [+] the frequency > gives the speed the box reported
  - [+] the frequency > says "Slowed down" on a Raspberry Pi short of power, not the speed Linux asked for
  - [+] the frequency > keeps an Intel core's measured speed while it is throttled for heat
  - [+] the header > holds the CPU number and its socket and core on one line, the badge after the number
  - [+] the load chart > draws bars on a 0–100 % scale shared by every core, over the page window
  - [+] the load chart > writes the time the bars cover beside "Load"
  - [+] the load chart > writes no time before two samples are known

**js/components/molecules/ag-highresaudio-connection.test.js**

  - [+] AgHighresaudioConnection render > shows the login form when disconnected
  - [+] AgHighresaudioConnection render > shows connected card with name and username when connected
  - [+] AgHighresaudioConnection render > says next to the account that it can play its purchases only
  - [+] AgHighresaudioConnection render > reads an absent flag as a subscription — a core that predates the field
  - [+] AgHighresaudioConnection render > says "Signed in" of the account signed in
  - [+] AgHighresaudioConnection render > offers "Sign in", and says it is signing in once pressed
  - [+] AgHighresaudioConnection keeps the store honest about the account > a sign-in seeds the store with the POST body — the GET the browse would pay is already answered
  - [+] AgHighresaudioConnection keeps the store honest about the account > not after a sign-in that failed — nothing changed
  - [+] AgHighresaudioConnection keeps the store honest about the account > a sign-out forgets the whole account, not just the connection
  - [+] AgHighresaudioConnection._connect > sets an error when fields are empty (no API call)
  - [+] AgHighresaudioConnection._connect > posts credentials and fires event on success
  - [+] AgHighresaudioConnection._connect > surfaces the error message on failed login
  - [+] AgHighresaudioConnection.reload — Manage shown again > reads the connection again, without the Loading… placeholder
  - [+] AgHighresaudioConnection.reload — Manage shown again > signed out from another device: the store forgets the account, then the page is told
  - [+] AgHighresaudioConnection.reload — Manage shown again > another account signed in: the store takes it, as after a sign-in here
  - [+] AgHighresaudioConnection.reload — Manage shown again > nothing changed: neither the store nor the page is touched

**js/components/molecules/ag-hqplayer-connection.test.js**

  - [+] AgHqplayerConnection._scan > lists what the network answered
  - [+] AgHqplayerConnection._scan > says that no HQPlayer was found when none answers
  - [+] AgHqplayerConnection._scan > says that the scan failed, not that no HQPlayer was found, until the next one
  - [+] AgHqplayerConnection._scan > runs one scan at a time
  - [+] AgHqplayerConnection._connect > sends the address, shows what the core took, and tells the other card and the page
  - [+] AgHqplayerConnection._connect > says why when the core refuses, and changes nothing
  - [+] AgHqplayerConnection._connect > sends nothing while a choice or a Forget is under way
  - [+] AgHqplayerConnection._connectManual — an address the scan cannot reach > sends the address typed, on HQPlayer's port, and empties the field once taken
  - [+] AgHqplayerConnection._connectManual — an address the scan cannot reach > keeps the address for a correction when the core refuses it
  - [+] AgHqplayerConnection._connectManual — an address the scan cannot reach > sends nothing for an empty field
  - [+] AgHqplayerConnection._forget — what forgetting leaves > keeps showing this box's HQPlayer, which the core still plays through
  - [+] AgHqplayerConnection._forget — what forgetting leaves > clears the card when nothing remains, back to the search
  - [+] AgHqplayerConnection._forget — what forgetting leaves > shows what the core kept when the call fails, rather than a card cleared on a guess
  - [+] AgHqplayerConnection._forget — what forgetting leaves > sends nothing while a choice or a Forget is under way
  - [+] AgHqplayerConnection render > says it is loading until the connection is read
  - [+] AgHqplayerConnection render > with none chosen: the search, an address field, and why one would type it
  - [+] AgHqplayerConnection render > lists what the search found, with what each instance is
  - [+] AgHqplayerConnection render > keeps Connect pressable only with an address, and not while busy
  - [+] AgHqplayerConnection render > an HQPlayer on the network: its name, its address, and Forget
  - [+] AgHqplayerConnection render > this box's own: shown as this box, and not forgotten — it is the one while it runs
  - [+] AgHqplayerConnection render > this box's own hiding another: names it, and offers to forget that one
  - [+] AgHqplayerConnection — this box's own settings page > is built on the host the browser reached this box with
  - [+] AgHqplayerConnection — this box's own settings page > is offered on the card, in a new tab
  - [+] AgHqplayerConnection — this box's own settings page > is still offered while HQPlayer does not answer
  - [+] AgHqplayerConnection — this box's own settings page > is not offered for an HQPlayer on the network
  - [+] AgHqplayerConnection — this box's own settings page > is not offered when the instance declares none

**js/components/molecules/ag-hqplayer-left-off.test.js**

  - [+] ag-hqplayer-left-off — shown only when there is something to turn back on > says that it runs without a sound, and what turning it back on does (0.04s)
  - [+] ag-hqplayer-left-off — shown only when there is something to turn back on > shows nothing when none runs on this box
  - [+] ag-hqplayer-left-off — shown only when there is something to turn back on > shows nothing when it is the output
  - [+] ag-hqplayer-left-off — shown only when there is something to turn back on > shows nothing when another, on the network, was chosen
  - [+] ag-hqplayer-left-off — shown only when there is something to turn back on > shows nothing when the core does not answer, nor before it does
  - [+] ag-hqplayer-left-off — shown only when there is something to turn back on > asks the core the one route it answers without Pro
  - [+] ag-hqplayer-left-off — turned back on > says so while it goes, takes one tap, then is gone
  - [+] ag-hqplayer-left-off — turned back on > refused, stays and says why (0.01s)
  - [+] ag-hqplayer-left-off — turned back on > done but wanting something, is gone and says what
  - [+] ag-hqplayer-left-off — turned back on > from another device, or before the app was opened again: says so until it is
  - [+] ag-hqplayer-left-off — HQPlayer stopping, and starting > is read again then

**js/components/molecules/ag-hqplayer-marker.test.js**

  - [+] ag-hqplayer-marker > shows HQPlayer's logo while it is the output, and says so to who cannot see it (0.03s)
  - [+] ag-hqplayer-marker > opens the library's Outputs on HQPlayer's card at a tap
  - [+] ag-hqplayer-marker > goes and comes with the switch
  - [+] ag-hqplayer-marker > draws nothing before the first state
  - [+] ag-hqplayer-marker > draws nothing for a core that does not know the field
  - [+] ag-hqplayer-marker > draws nothing when there is no state
  - [+] ag-hqplayer-marker > joins the shared player stream once, and leaves it once removed

**js/components/molecules/ag-hqplayer-output.test.js**

  - [+] AgHqplayerOutput._renderCard — connection state display > fully connected (available + naa_available) > adds "connected" CSS class to the card
  - [+] AgHqplayerOutput._renderCard — connection state display > fully connected (available + naa_available) > says nothing at rest — it said "Connected", playing or not
  - [+] AgHqplayerOutput._renderCard — connection state display > fully connected (available + naa_available) > says "Playing" while HQPlayer plays, and "Paused" while it is paused
  - [+] AgHqplayerOutput._renderCard — connection state display > fully connected (available + naa_available) > says "Applying…" while a setting goes to HQPlayer, whatever it plays
  - [+] AgHqplayerOutput._renderCard — connection state display > fully connected (available + naa_available) > renders the "Use as output" toggle
  - [+] AgHqplayerOutput._renderCard — connection state display > HQPlayer reachable but NAA offline (available + !naa_available) > does not add "connected" CSS class
  - [+] AgHqplayerOutput._renderCard — connection state display > HQPlayer reachable but NAA offline (available + !naa_available) > shows "NAA offline" status label
  - [+] AgHqplayerOutput._renderCard — connection state display > HQPlayer reachable but NAA offline (available + !naa_available) > says it in the steady orange of what blocks the sound, as "Unreachable"
  - [+] AgHqplayerOutput._renderCard — connection state display > HQPlayer reachable but NAA offline (available + !naa_available) > hides the "Use as output" toggle
  - [+] AgHqplayerOutput._renderCard — connection state display > HQPlayer offline (!available) > does not add "connected" CSS class
  - [+] AgHqplayerOutput._renderCard — connection state display > HQPlayer offline (!available) > says "Unreachable", the word of the line and the full-screen player, in steady orange
  - [+] AgHqplayerOutput._renderCard — connection state display > HQPlayer offline (!available) > says it whatever a stale player state says it plays
  - [+] AgHqplayerOutput._renderCard — connection state display > HQPlayer offline (!available) > hides the "Use as output" toggle
  - [+] AgHqplayerOutput._renderCard — connection state display > setting is ON but HQPlayer cannot be reached > keeps the toggle visible when HQPlayer is offline
  - [+] AgHqplayerOutput._renderCard — connection state display > setting is ON but HQPlayer cannot be reached > keeps the toggle visible when the NAA is offline
  - [+] AgHqplayerOutput._renderCard — connection state display > setting is ON but HQPlayer cannot be reached > still reports the connection as unreachable — visibility is not connectivity
  - [+] AgHqplayerOutput — a view must not mutate the shared setting > no longer defines an updated() hook that writes the setting
  - [+] AgHqplayerOutput — a view must not mutate the shared setting > keeps the setting untouched when the NAA goes offline
  - [+] AgHqplayerOutput — a view must not mutate the shared setting > leaves the toggle reachable so the user can turn it off themselves
  - [+] AgHqplayerOutput._handleNaaMetrics() — SSE real-time update > updates naa_available to false when the naa service goes inactive
  - [+] AgHqplayerOutput._handleNaaMetrics() — SSE real-time update > updates naa_available to true when the naa service becomes active
  - [+] AgHqplayerOutput._handleNaaMetrics() — SSE real-time update > ignores events for other services
  - [+] AgHqplayerOutput._handleNaaMetrics() — SSE real-time update > does nothing when _connection is null
  - [+] AgHqplayerOutput._handleNaaMetrics() — SSE real-time update > does not mutate _connection when state is unchanged
  - [+] AgHqplayerOutput._toggleOutput — server-side setting > switching ON persists the choice on the backend
  - [+] AgHqplayerOutput._toggleOutput — server-side setting > never overwrites _connection with the toggle response
  - [+] AgHqplayerOutput._toggleOutput — server-side setting > switching OFF persists it too — the backend releases the sound card
  - [+] AgHqplayerOutput._toggleOutput — server-side setting > adopts the server answer even if it differs from the request
  - [+] AgHqplayerOutput._toggleOutput — server-side setting > reverts the switch when the call fails (0.02s)
  - [+] AgHqplayerOutput._toggleOutput — one write at a time > ignores a second flip while the first is still in flight
  - [+] AgHqplayerOutput._toggleOutput — one write at a time > accepts the next flip once the first has settled
  - [+] AgHqplayerOutput._toggleOutput — one write at a time > releases the lock even when the call fails
  - [+] AgHqplayerOutput._renderVolume — what the face shows > prints the volume rounded to the slider step, not the float32 artifact
  - [+] AgHqplayerOutput._renderVolume — what the face shows > spreads the slider over the range set in HQPlayer
  - [+] AgHqplayerOutput._renderVolume — what the face shows > uses the range the core gives, its own fallback included, and makes none up
  - [+] AgHqplayerOutput._renderVolume — what the face shows > shows a dash, not 0.0 dB, when the volume is not known — and no slider
  - [+] AgHqplayerOutput._renderVolume — what the face shows > offers no slider for a volume fixed in HQPlayer, and says why
  - [+] AgHqplayerOutput._renderVolume — what the face shows > shows the value under the finger while the slider moves
  - [+] AgHqplayerOutput._renderVolume — what the face shows > is on the face of a card whose HQPlayer answers, and not in the DSP menu
  - [+] AgHqplayerOutput._renderVolume — what the face shows > is on this box's own HQPlayer card too
  - [+] AgHqplayerOutput._renderVolume — what the face shows > is not shown while HQPlayer does not answer
  - [+] AgHqplayerOutput._setVolume — sent when the slider is let go > shows the dragged value without sending anything
  - [+] AgHqplayerOutput._setVolume — sent when the slider is let go > sends the value let go on, then shows what HQPlayer took
  - [+] AgHqplayerOutput._setVolume — sent when the slider is let go > goes back to the volume HQPlayer has when the change is refused
  - [+] AgHqplayerOutput._endDrag — a slider let go where it started > releases the value under the finger when nothing was sent
  - [+] AgHqplayerOutput._endDrag — a slider let go where it started > keeps it while the value let go on is being sent
  - [+] AgHqplayerOutput._endDrag — a slider let go where it started > waits from the last time the finger let go
  - [+] AgHqplayerOutput._endDrag — a slider let go where it started > listens on the slider for the finger letting go, or the gesture taken back
  - [+] AgHqplayerOutput — the volume follows HQPlayer while the card is on screen > reads the status at once and every few seconds once the card is on screen
  - [+] AgHqplayerOutput — the volume follows HQPlayer while the card is on screen > asks nothing while the card is out of sight
  - [+] AgHqplayerOutput — the volume follows HQPlayer while the card is on screen > asks nothing of an HQPlayer that does not answer
  - [+] AgHqplayerOutput — the volume follows HQPlayer while the card is on screen > stops when the card leaves the screen, and starts once only
  - [+] AgHqplayerOutput — the volume follows HQPlayer while the card is on screen > stops when the card goes away
  - [+] AgHqplayerOutput — the volume follows HQPlayer while the card is on screen > skips a read while a change is applied, the slider moves, or a read is out
  - [+] AgHqplayerOutput._loadStatus — only the latest read is kept > drops an answer that lands after a later read
  - [+] AgHqplayerOutput — another HQPlayer shown, nothing of the first kept > drops the Mac's volume and lists when this box's own HQPlayer starts
  - [+] AgHqplayerOutput — another HQPlayer shown, nothing of the first kept > keeps them when the card still shows the same HQPlayer
  - [+] AgHqplayerOutput — another HQPlayer shown, nothing of the first kept > reads the new lists at once when the DSP menu is open
  - [+] AgHqplayerOutput — another HQPlayer shown, nothing of the first kept > reads the new one at once even while a read of the one left is out
  - [+] AgHqplayerOutput — whether the card is on screen > goes by the latest entry when several queued up
  - [+] AgHqplayerOutput — which HQPlayer this is, and whether it pairs > trims the vendor prefix so the useful word is what shows
  - [+] AgHqplayerOutput — which HQPlayer this is, and whether it pairs > shows an unexpected product whole rather than trimming it on a guess
  - [+] AgHqplayerOutput — which HQPlayer this is, and whether it pairs > says nothing when the instance has not answered
  - [+] AgHqplayerOutput — which HQPlayer this is, and whether it pairs > puts the engine version beside the name on the connected card
  - [+] AgHqplayerOutput — which HQPlayer this is, and whether it pairs > names a network HQPlayer Desktop or Embedded, as the card of this box does
  - [+] AgHqplayerOutput — which HQPlayer this is, and whether it pairs > keeps the plain name when the instance has not said what it is
  - [+] AgHqplayerOutput — which HQPlayer this is, and whether it pairs > does not name HQPlayer twice when the product already says it
  - [+] AgHqplayerOutput — which HQPlayer this is, and whether it pairs > warns when the two major lines do not match, naming both
  - [+] AgHqplayerOutput — which HQPlayer this is, and whether it pairs > stays quiet when the pairing is fine
  - [+] AgHqplayerOutput — which HQPlayer this is, and whether it pairs > stays quiet when the pairing is unknown — unknown is not broken
  - [+] AgHqplayerOutput._renderCard — the box's own HQPlayer with no output yet > says it has no output, and where to choose one
  - [+] AgHqplayerOutput._renderCard — the box's own HQPlayer with no output yet > does not call it connected
  - [+] AgHqplayerOutput._renderCard — the box's own HQPlayer with no output yet > says "No output" in the steady orange of what blocks the sound, as "Unreachable"
  - [+] AgHqplayerOutput._renderCard — the box's own HQPlayer with no output yet > stays as before once an output is chosen
  - [+] AgHqplayerOutput._renderCard — the box's own HQPlayer with no output yet > never says it of an HQPlayer on the network
  - [+] AgHqplayerOutput._renderCard — the box's own HQPlayer with no output yet > takes a core from before the field for one with an output
  - [+] the HQPlayer card's warnings — read in the text's own colour > .lib-hqp-pairing
  - [+] the HQPlayer card's warnings — read in the text's own colour > .lib-hqp-no-output
  - [+] AgHqplayerOutput._renderCard — this box's own HQPlayer > shows it as this box, by the name it reports
  - [+] AgHqplayerOutput._renderCard — this box's own HQPlayer > is connected with no NAA — it plays straight to the DAC
  - [+] AgHqplayerOutput._renderCard — this box's own HQPlayer > says unreachable when it runs without answering
  - [+] AgHqplayerOutput._renderCard — this box's own HQPlayer > offers its switch, on, and says where the music plays
  - [+] AgHqplayerOutput._renderCard — this box's own HQPlayer > off, says it runs on without a sound, Roon included, and where the music plays
  - [+] AgHqplayerOutput._renderCard — this box's own HQPlayer > off, gives no rate: the one it plays to nothing at is no DAC's
  - [+] AgHqplayerOutput._renderCard — this box's own HQPlayer > off while MPD is stopped, says nothing plays on the DAC and what to do
  - [+] AgHqplayerOutput._renderCard — this box's own HQPlayer > keeps the switch while it does not answer (on: true)
  - [+] AgHqplayerOutput._renderCard — this box's own HQPlayer > keeps the switch while it does not answer (on: false)
  - [+] AgHqplayerOutput._renderCard — this box's own HQPlayer > names the instance chosen in Manage, which comes back when it stops (on: true)
  - [+] AgHqplayerOutput._renderCard — this box's own HQPlayer > names the instance chosen in Manage, which comes back when it stops (on: false) (0.01s)
  - [+] AgHqplayerOutput._renderCard — this box's own HQPlayer > says nothing of a return when no other instance was chosen
  - [+] AgHqplayerOutput._renderCard — this box's own HQPlayer > forgets nothing itself, whichever HQPlayer it shows: that is Manage's
  - [+] AgHqplayerOutput._renderCard — this box's own HQPlayer > leaves the card of another HQPlayer as it was
  - [+] AgHqplayerOutput._toggleOutput — this box's own HQPlayer > says "Applying…" and takes nothing else until it is done
  - [+] AgHqplayerOutput._toggleOutput — this box's own HQPlayer > shows the switch as it was put at once, and the note once it is so
  - [+] AgHqplayerOutput._toggleOutput — this box's own HQPlayer > reads the connection again, the card kept on screen, and the volume
  - [+] AgHqplayerOutput._toggleOutput — this box's own HQPlayer > refused, goes back and says why
  - [+] AgHqplayerOutput._toggleOutput — this box's own HQPlayer > done but wanting something, stays as it was put and says what
  - [+] AgHqplayerOutput._toggleOutput — this box's own HQPlayer > keeps what the core answered when it cannot be read again
  - [+] AgHqplayerOutput._toggleOutput — this box's own HQPlayer > is not flipped back by a connection read meanwhile
  - [+] AgHqplayerOutput._toggleOutput — this box's own HQPlayer > does not follow the service meanwhile: the core may restart it
  - [+] AgHqplayerOutput._toggleOutput — this box's own HQPlayer > asks nothing more of an HQPlayer on the network, and follows this box's own meanwhile
  - [+] AgHqplayerOutput._toggleOutput — this box's own HQPlayer > its answer lost with the network, or switched from another device > keeps saying "Applying…" until the core is done, then shows what it did
  - [+] AgHqplayerOutput._toggleOutput — this box's own HQPlayer > its answer lost with the network, or switched from another device > opened while the core switches it: says so, takes nothing, then how it ended
  - [+] AgHqplayerOutput._toggleOutput — this box's own HQPlayer > its answer lost with the network, or switched from another device > follows a second switch, begun elsewhere as its own ended
  - [+] AgHqplayerOutput._renderDsp — this box's own HQPlayer > offers no reset while it runs
  - [+] AgHqplayerOutput._renderDsp — this box's own HQPlayer > keeps the reset for the HQPlayer chosen in the card
  - [+] AgHqplayerOutput — what Manage chose or forgot > keeps showing this box's HQPlayer, which the core still plays through, switch on
  - [+] AgHqplayerOutput — what Manage chose or forgot > with none chosen any more, closes the DSP menu and turns the switch off
  - [+] AgHqplayerOutput — following this box's HQPlayer as it starts and stops > reloads the connection when it starts
  - [+] AgHqplayerOutput — following this box's HQPlayer as it starts and stops > reloads the connection when it stops
  - [+] AgHqplayerOutput — following this box's HQPlayer as it starts and stops > with nothing loaded, takes the first event as where it stands
  - [+] AgHqplayerOutput — following this box's HQPlayer as it starts and stops > sees a start that comes between its load and the first event
  - [+] AgHqplayerOutput — following this box's HQPlayer as it starts and stops > sees a stop that comes between its load and the first event
  - [+] AgHqplayerOutput — following this box's HQPlayer as it starts and stops > asks nothing when the first event says what it loaded
  - [+] AgHqplayerOutput — following this box's HQPlayer as it starts and stops > asks once, not on every event, when the core does not see it running
  - [+] AgHqplayerOutput — following this box's HQPlayer as it starts and stops > asks nothing while its state stays put
  - [+] AgHqplayerOutput — following this box's HQPlayer as it starts and stops > ignores the other services
  - [+] AgHqplayerOutput — following this box's HQPlayer as it starts and stops > listens from the moment it is shown, and stops when it goes
  - [+] AgHqplayerOutput._setMode — the lists follow the mode > re-reads the filters and shapers after the mode changed
  - [+] AgHqplayerOutput._setMode — the lists follow the mode > does not re-read them for a filter, a shaper or the volume
  - [+] AgHqplayerOutput — the box's own settings page is Manage's > is not offered on this card
  - [+] AgHqplayerOutput — none chosen > says so, and leads to Manage where one is found
  - [+] AgHqplayerOutput — action row > wraps its buttons rather than letting the card cut the last one
  - [+] AgHqplayerOutput — action row > is never told not to wrap by a later rule

**js/components/molecules/ag-hra-search-filters.test.js**

  - [+] ag-hra-search-filters > carries the seven criteria HRA takes, under their own parameter names
  - [+] ag-hra-search-filters > reads as empty until something is set
  - [+] ag-hra-search-filters > does not count a field holding only spaces
  - [+] ag-hra-search-filters > says nothing while the form is being filled in
  - [+] ag-hra-search-filters > announces the whole form when it is applied
  - [+] ag-hra-search-filters > counts what was applied, not what is typed
  - [+] ag-hra-search-filters > clearing announces itself too, so the results stop being narrowed
  - [+] ag-hra-search-filters > keeps Clear reachable once fields are emptied by hand after a search
  - [+] ag-hra-search-filters > clearing an untouched form says nothing
  - [+] ag-hra-search-filters > clearing a form emptied by hand still announces, the search still being narrowed
  - [+] ag-hra-search-filters > fetches the option lists on the first opening, and only then
  - [+] ag-hra-search-filters > never asks at all for someone who does not open the form
  - [+] ag-hra-search-filters > asks again after an answer that came back empty
  - [+] ag-hra-search-filters > offers format, mood and order — the fields their own application offers
  - [+] ag-hra-search-filters > lists an option carrying no family alongside the ones that do
  - [+] ag-hra-search-filters > offers neither album nor genre
  - [+] ag-hra-search-filters > shows nothing but the toggle until it is opened
  - [+] ag-hra-search-filters > draws its lists as its fields, the one row they share

**js/components/molecules/ag-lib-tabbar.test.js**

  - [+] ag-lib-tabbar — a source is only offered what it can serve > shows the seven tabs when no restriction is given (0.07s)
  - [+] ag-lib-tabbar — a source is only offered what it can serve > drops the tabs a radio cannot answer (0.01s)
  - [+] ag-lib-tabbar — a source is only offered what it can serve > keeps the declared order, not the order it was asked in
  - [+] ag-lib-tabbar — a bar whose tabs ran onto a new line says so > marks the bar when its last tab sits below its first (0.01s)
  - [+] ag-lib-tabbar — a bar whose tabs ran onto a new line says so > leaves a bar that fits on one line unmarked, and unmarks one that fits again (0.01s)
  - [+] ag-lib-tabbar — a bar whose tabs ran onto a new line says so > only the copy in the tab menu watches its size: the page's bars never wrap (0.02s)
  - [+] ag-lib-tabbar — a bar whose tabs ran onto a new line says so > looks again when its tabs change — the radio offers five (0.03s)
  - [+] ag-lib-tabbar > renders one labelled tab per destination, radio and the history included (0.01s)
  - [+] ag-lib-tabbar > names the sources view Sources — Library is the tab it lives in (0.01s)
  - [+] ag-lib-tabbar > sizes its icons by attributes, which a stylesheet can override (0.01s)
  - [+] ag-lib-tabbar > tells a screen reader which view is shown, and only that one (0.02s)
  - [+] ag-lib-tabbar > marks only the active tab (0.01s)
  - [+] ag-lib-tabbar > announces every tap, including one on the tab already highlighted (0.01s)
  - [+] ag-lib-tabbar > keeps the newly active tab in view, animated after the first render (0.01s)
  - [+] ag-lib-tabbar > does not scroll when a re-render is not a tab change (0.02s)
  - [+] ag-lib-tabbar > syncScroll repositions instantly — for a bar that just became visible (0.01s)
  - [+] ag-lib-tabbar > is wired: the page resyncs the visible bar on every view switch
  - [+] ag-lib-tabbar > gives the custom element itself the flex properties, not just .lib-nav

**js/components/molecules/ag-library-browser-topbar.test.js**

  - [+] AgLibraryBrowserTopbar > offers back, the level, and refresh — a browser reads its level again
  - [+] AgLibraryBrowserTopbar > offers no refresh with no-refresh: Manage has nothing to read again, its cards do
  - [+] AgLibraryBrowserTopbar > takes no-refresh from its attribute, and refreshes by default

**js/components/molecules/ag-library-list-row.test.js**

  - [+] ag-library-list-row — the cover cell > keeps the row height and doubles the width for a banner (0.05s)
  - [+] ag-library-list-row — the cover cell > is a square cell of the usual size otherwise
  - [+] ag-library-list-row — the cover cell > gives the cover column no width of its own, so the cell decides
  - [+] ag-library-list-row — the trailing controls > puts the star and the + in one cell, so the row stays on three items (0.03s)
  - [+] ag-library-list-row — the trailing controls > adds no empty cell to a row that carries neither
  - [+] ag-library-list-row — the trailing controls > keeps the grid at three columns
  - [+] ag-library-list-row — "Add to playlist" > sits between the ★ and the "+ add" when asked for (0.02s)
  - [+] ag-library-list-row — "Add to playlist" > is absent unless asked for
  - [+] ag-library-list-row — "Add to playlist" > opens the action cell on its own, for a row with nothing else to offer
  - [+] ag-library-list-row — "Add to playlist" > reports playlist-add to the row's owner, and never plays the row
  - [+] ag-library-list-row — a playlist's buttons > opens a playlist from its row, ahead of the "+ add" (0.01s)
  - [+] ag-library-list-row — a playlist's buttons > reports playlist-open to the row's owner, and never plays the row (0.01s)
  - [+] ag-library-list-row — a playlist's buttons > takes a track out of a playlist, without playing it
  - [+] ag-library-list-row — a playlist's buttons > offers neither unless asked for
  - [+] ag-library-list-row — a track of a playlist page > shows its position ahead of the cover, and its duration ahead of the controls
  - [+] ag-library-list-row — a track of a playlist page > opens the trailing cell for a duration alone
  - [+] ag-library-list-row — a track of a playlist page > shows neither on an ordinary row
  - [+] ag-library-list-row — a track of a playlist page > gives the numbered row one column per item, the position's ahead of the cover's

**js/components/molecules/ag-library-scan-indicator.test.js**

  - [+] ag-library-scan-indicator > renders nothing while idle (0.02s)
  - [+] ag-library-scan-indicator > shows the indexing row once a scan is observed (0.03s)
  - [+] ag-library-scan-indicator > flashes "indexed" then hides when the scan completes
  - [+] ag-library-scan-indicator > gives up quietly when no scan is ever caught (too fast)
  - [+] ag-library-scan-indicator > tolerates a failing status endpoint without throwing
  - [+] ag-library-scan-indicator > stops polling once disconnected
  - [+] ag-library-scan-indicator > resumes the indicator on mount when a scan is already running

**js/components/molecules/ag-library-source-card.test.js**

  - [+] AgLibrarySourceCard — who names the source > shows the name the core sends
  - [+] AgLibrarySourceCard — who names the source > does not substitute a name of its own for a known id
  - [+] AgLibrarySourceCard — who names the source > shows a name for a source the interface has never heard of
  - [+] AgLibrarySourceCard — an input switched off says so > reads "Off" when its software is stopped, with an empty ring and a faded tile
  - [+] AgLibrarySourceCard — an input switched off says so > reads "On" at rest while its software runs, in the filled grey dot, unfaded
  - [+] AgLibrarySourceCard — an input switched off says so > says nothing when state unknown, and nothing is faded
  - [+] AgLibrarySourceCard — an input switched off says so > says nothing when a core that does not send it, and nothing is faded
  - [+] AgLibrarySourceCard — an input switched off says so > never says "On" of a catalogue, nor of an input that diffuses
  - [+] AgLibrarySourceCard — an input switched off says so > reads "Playing" while it plays, whatever an old reading says, and is framed
  - [+] AgLibrarySourceCard — an input switched off says so > reads "Paused" in grey while it is paused: the green dot is the sound coming out
  - [+] AgLibrarySourceCard — an input switched off says so > never says "Off" of a catalogue
  - [+] AgLibrarySourceCard — an input, a tile under "Received by the box" > is a real button, not a card with a header
  - [+] AgLibrarySourceCard — an input, a tile under "Received by the box" > switched off, leads to the Services tab on the tile of its service
  - [+] AgLibrarySourceCard — an input, a tile under "Received by the box" > names the unit after the input's id, the UPnP Bridge too
  - [+] AgLibrarySourceCard — an input, a tile under "Received by the box" > switched off, leads nowhere for a guest, whose tile has no START
  - [+] AgLibrarySourceCard — an input, a tile under "Received by the box" > at rest and on, a tap has nothing to answer
  - [+] AgLibrarySourceCard — an input, a tile under "Received by the box" > while it diffuses (active), a tap opens the player on it
  - [+] AgLibrarySourceCard — an input, a tile under "Received by the box" > while it diffuses (paused), a tap opens the player on it
  - [+] AgLibrarySourceCard — a catalogue says a word only while it diffuses > says nothing at rest: the frame of the card chosen says it is chosen
  - [+] AgLibrarySourceCard — a catalogue says a word only while it diffuses > says "Playing" while it plays, "Paused" in grey while it is paused
  - [+] AgLibrarySourceCard — how "Off" is drawn > fades the icon and the name as an unavailable tile, the state left out
  - [+] AgLibrarySourceCard — how "Off" is drawn > hands the row's height down to each tile, whatever lines it has
  - [+] AgLibrarySourceCard — how "Off" is drawn > cuts a long name short rather than push its tile out of its cell
  - [+] AgLibrarySourceCard — how "Off" is drawn > draws an empty ring in the grey of the filled dot at rest
  - [+] AgLibrarySourceCard — a Pro source on a Starter box > shows the Pro padlock in place of its state
  - [+] AgLibrarySourceCard — a Pro source on a Starter box > shows its state when it is not locked, while it plays
  - [+] AgLibrarySourceCard — a Pro source on a Starter box > wears the Pro tint when locked, and only then
  - [+] AgLibrarySourceCard — a Pro source on a Starter box > opens the licence panel on a tap, and selects nothing (0.01s)
  - [+] AgLibrarySourceCard — a Pro source on a Starter box > selects nothing of Roon either: Roon is Pro
  - [+] AgLibrarySourceCard — Roon is selected straight away > a tap selects Roon, without a zone
  - [+] AgLibrarySourceCard — Roon is selected straight away > unfolds nothing: no chevron, no zone
  - [+] AgLibrarySourceCard — Roon is selected straight away > names the zone the player shows under the active card, the source until it is known
  - [+] AgLibrarySourceCard — a streaming service not signed in yet > says "Sign in" in place of its state
  - [+] AgLibrarySourceCard — a streaming service not signed in yet > opens Manage on its account on a tap, and selects nothing
  - [+] AgLibrarySourceCard — a streaming service not signed in yet > keeps its padlock on a Starter box, which leads to the licence and not to Manage
  - [+] AgLibrarySourceCard — a streaming service not signed in yet > is never said of a source the box lists

**js/components/molecules/ag-license-activation.test.js**

  - [+] the pending key survives a transient licence-server failure > keeps the key on 503 — License server unreachable.
  - [+] the pending key survives a transient licence-server failure > keeps the key on 502 — License server error.
  - [+] the pending key survives a transient licence-server failure > keeps the key on 502 — License server returned no license content.
  - [+] the pending key survives a transient licence-server failure > keeps the key on 502 — License server returned malformed license content.
  - [+] the pending key survives a transient licence-server failure > does NOT keep the key when the licence is already used elsewhere
  - [+] the pending key survives a transient licence-server failure > clears the key once the activation succeeds
  - [+] step 1 says what the licence server said > relays the reason rather than claiming it could not be reached
  - [+] step 1 says what the licence server said > says who moves a key tied to another box
  - [+] step 1 says what the licence server said > still says "could not reach" when nothing answered
  - [+] the stepper > marks the step in progress, the ones before it done
  - [+] the stepper > marks all three done once the licence is active
  - [+] the activated licence's certificate (system.css) > lets the Device ID break inside it

**js/components/molecules/ag-license-status.test.js**

  - [+] _portalUrl safety validation > accepts https:// URLs
  - [+] _portalUrl safety validation > accepts http:// URLs
  - [+] _portalUrl safety validation > rejects javascript: URLs
  - [+] _portalUrl safety validation > rejects data: URLs
  - [+] _portalUrl safety validation > rejects empty string
  - [+] _portalUrl safety validation > rejects null / undefined
  - [+] _portalUrl safety validation > rejects protocol-relative URLs
  - [+] _priceDisplay — price formatting > formats a valid numeric price
  - [+] _priceDisplay — price formatting > hands back a non-numeric price verbatim — it does not sanitise
  - [+] _priceDisplay — price formatting > hands back null unchanged
  - [+] the purchase sentence — price as text node > embeds a valid price string correctly
  - [+] the purchase sentence when the licence server gives no price > keeps a whole sentence — no dangling comma (0.10s)
  - [+] the purchase sentence when the licence server gives no price > states the price when there is one (0.02s)
  - [+] the purchase sentence when the licence server gives no price > states the price once, not again in the steps (0.02s)
  - [+] the purchase sentence when the licence server gives no price > renders a hostile price as inert text (0.04s)
  - [+] the purchase sentence when the licence server gives no price > states the price in the steps once the trial has ended (0.01s)
  - [+] the purchase sentence on a Starter box > says a licence brings the Pro features back, not that the box stops (0.02s)
  - [+] the panel's header > offers the licence key alone on a running trial (0.02s)
  - [+] the panel's header > offers the licence key alone on Starter (0.01s)
  - [+] the panel's header > offers the licence key alone on a lifetime licence (0.01s)
  - [+] the button that deletes the licence > is orange on a lifetime licence (0.01s)
  - [+] the button that deletes the licence > is orange on a licence that has ended (0.04s)
  - [+] deleting the licence > names the key tied to this box, then the ways back and who moves it
  - [+] deleting the licence > keeps a whole sentence for a licence the core gives no order id for
  - [+] deleting the licence > names support without an address when the licence server gave none
  - [+] deleting the licence > does not promise that an ended licence comes back (0.01s)
  - [+] deleting the licence > says what the box became: trial
  - [+] deleting the licence > says what the box became: starter
  - [+] deleting the licence > asks nothing of the core when the window is cancelled
  - [+] the trial tile says the day count once > keeps the badge and the bar caption, drops the relayed sentence
  - [+] the trial tile says the day count once > still relays the message for a state the tile does not otherwise explain
  - [+] the portal link > is offered for an https address (0.02s)
  - [+] the portal link > is dropped for a javascript: address (0.01s)
  - [+] importing a licence file > tells the app the licence changed, so the padlocks follow without a reload
  - [+] importing a licence file > says nothing when the file is refused
  - [+] restoring the licence tied to this box > is offered on a running trial
  - [+] restoring the licence tied to this box > is offered on Starter
  - [+] restoring the licence tied to this box > is offered on a trial file that was altered (0.01s)
  - [+] restoring the licence tied to this box > is not offered over a licence: lifetime
  - [+] restoring the licence tied to this box > is not offered over a licence: expired (0.02s)
  - [+] restoring the licence tied to this box > is not offered over a licence: version_expired (0.02s)
  - [+] restoring the licence tied to this box > asks the core, shows the licence that came back and tells the app (0.03s)
  - [+] restoring the licence tied to this box > says until when a licence with a term runs (0.07s)
  - [+] restoring the licence tied to this box > shows the core's own words for a refusal: 404 (0.02s)
  - [+] restoring the licence tied to this box > shows the core's own words for a refusal: 403 (0.01s)
  - [+] restoring the licence tied to this box > shows the core's own words for a refusal: 503 (0.01s)
  - [+] restoring the licence tied to this box > uses the app's own line when nothing answered (0.01s)
  - [+] restoring the licence tied to this box > cannot be clicked twice while the answer is on its way (0.03s)

**js/components/molecules/ag-license-verify.test.js**

  - [+] a key the licence server does not know for this box > gets the sentence of the activation window: only support moves a licence

**js/components/molecules/ag-metric-detail.test.js**

  - [+] the expanded chart > draws its history in bars, through the small chart, on the same window (0.06s)
  - [+] the expanded chart > draws a lone first measurement: one bar, not an empty chart (0.02s)
  - [+] the expanded chart > writes its highest measurement above the bars, in the unit of the figure — the scale tops out 15 % higher
  - [+] the expanded chart > writes its figure in the text colour: in a status colour it read 2.0 to 3.8:1 in the light themes
  - [+] the expanded chart > shows the newest value when it was measured
  - [+] the expanded chart > shows a dash, not an older value, when the newest one is missing
  - [+] the expanded chart > shows nothing before the first measurement
  - [+] the header of an expanded chart > sets label and figure on one line, the figure wrapping under rather than overlapping (2026-10-13)
  - [+] the header of an expanded chart > is styled from one sheet: three copies once overrode one another (2026-10-14) (0.03s)
  - [+] the header of an expanded chart > has no rule in a component or a page either, where a copy would win the same way (0.03s)
  - [+] the header of an expanded chart > states each of its rules once in that sheet
  - [+] the header of an expanded chart > keeps the label above where two charts share the width, so a pair stays level

**js/components/molecules/ag-network-mount-form.test.js**

  - [+] ag-network-mount-form > validates required fields and credential pairing (0.04s)
  - [+] ag-network-mount-form > asks for the admin password transiently and submits a trimmed payload
  - [+] ag-network-mount-form > does nothing when the password prompt is cancelled
  - [+] ag-network-mount-form > surfaces the core mount error and keeps the form
  - [+] ag-network-mount-form > does not prompt nor call the API when client validation fails
  - [+] ag-network-mount-form > removes a share after showConfirm, clearing any stale error
  - [+] ag-network-mount-form > does not delete when the confirm is declined
  - [+] ag-network-mount-form > deletes with force directly when the share is the active library
  - [+] ag-network-mount-form > offers a forced retry on a 409 busy and honors the second confirm
  - [+] ag-network-mount-form > keeps the 409 error when the forced retry is declined
  - [+] ag-network-mount-form > puts the share label raw in the removal question
  - [+] ag-network-mount-form > puts the core's busy message raw in the forced-retry question
  - [+] ag-network-mount-form > loads the existing AG mounts when opened (0.03s)

**js/components/molecules/ag-package-card.test.js**

  - [+] ag-package-card — availability > says nothing when the package is available (0.06s)
  - [+] ag-package-card — availability > stays silent for a core that does not send the field yet
  - [+] ag-package-card — availability > explains a package blocked by a conflicting one (0.01s)
  - [+] ag-package-card — availability > marks an unreachable source as unknown, not as incompatible
  - [+] ag-package-card — availability > marks a genuinely unsupported package as an error
  - [+] ag-package-card — availability > does not repeat itself: no bare "Not Supported" badge next to the banner (0.01s)
  - [+] ag-package-card — availability > keeps the plain badge when the architecture alone is the reason
  - [+] ag-package-card — availability > draws Not Supported as a tint, beside the buttons of the same row (0.01s)
  - [+] ag-package-card — availability > falls back to a generic sentence when the core sends no reason
  - [+] ag-package-card — availability > does not blame the vendor for a local conflict with no reason attached (0.01s)
  - [+] ag-package-card — availability > stays neutral for a state it does not know yet
  - [+] ag-package-card — availability > keeps a compact signal on an installed package the box cannot install (0.02s)
  - [+] ag-package-card — availability > says nothing on an installed package, whatever the verdict (0.03s)
  - [+] ag-package-card — availability > never calls a source that could not be asked "Not Supported" (0.06s)
  - [+] ag-package-card — availability > lists no architecture as Unknown rather than as nothing
  - [+] ag-package-card — availability > lists the architectures it knows
  - [+] ag-package-card — actions > offers a disabled INSTALL for something unavailable and not installed
  - [+] ag-package-card — actions > offers no UNINSTALL on a package the box cannot work without
  - [+] ag-package-card — actions > offers REPAIR when a required package failed while installed
  - [+] ag-package-card — actions > offers no REPAIR on a required package that is simply installed
  - [+] ag-package-card — actions > still offers UNINSTALL on everything else
  - [+] ag-package-card — actions > keeps UPDATE and UNINSTALL on an installed package the core marks unavailable
  - [+] ag-package-card — actions > offers a retry after a failed install, not actions on absent software
  - [+] ag-package-card — actions > leaves a way out after a failed operation
  - [+] ag-package-card — actions > still offers INSTALL normally when everything is fine
  - [+] ag-package-card — UPDATE only when it would do something > is not offered on a package already at the version available
  - [+] ag-package-card — UPDATE only when it would do something > is offered when a newer version exists
  - [+] ag-package-card — UPDATE only when it would do something > is offered for the older version the core proposes, to bring a held package back in line
  - [+] ag-package-card — UPDATE only when it would do something > waits for a check when the version available is not known yet (0.01s)
  - [+] ag-package-card — UPDATE only when it would do something > stays for a vendor that publishes no version — its installer is run again
  - [+] ag-package-card — UPDATE only when it would do something > leaves a required package that is up to date with no action at all
  - [+] ag-package-card — configuration state > says so when AG has not written the configuration
  - [+] ag-package-card — configuration state > says it as a tint, unlike the badges beside it that are buttons (0.01s)
  - [+] ag-package-card — configuration state > says nothing once it is configured
  - [+] ag-package-card — configuration state > says nothing when the state could not be read (0.02s)
  - [+] ag-package-card — configuration state > says nothing about a package that is not installed
  - [+] ag-package-card — configuration state > says nothing about a package AG does not drive
  - [+] ag-package-card — Restart required > asks to restart the unit, not the package's key (0.01s)
  - [+] ag-package-card — Restart required > is not offered without a unit to restart
  - [+] ag-package-card — Restart required > is not offered while no restart is owed
  - [+] ag-package-card — which way the offered version goes > calls a newer version an update
  - [+] ag-package-card — which way the offered version goes > does not call an older version an update
  - [+] ag-package-card — which way the offered version goes > says nothing at all when the two versions match
  - [+] ag-package-card — which way the offered version goes > falls back to "update" for a core that does not send the field yet
  - [+] ag-package-card — a failed operation that left the software in place > installed with version 1.0: on the box = true
  - [+] ag-package-card — a failed operation that left the software in place > error with version 1.0: on the box = true
  - [+] ag-package-card — a failed operation that left the software in place > error with version null: on the box = false
  - [+] ag-package-card — a failed operation that left the software in place > not_installed with version null: on the box = false
  - [+] ag-package-card — a failed operation that left the software in place > updating with version 1.0: on the box = false
  - [+] ag-package-card — a failed operation that left the software in place > still says it is not configured
  - [+] ag-package-card — a failed operation that left the software in place > still offers to set the web password
  - [+] ag-package-card — a web interface with no password > offers to set it
  - [+] ag-package-card — a web interface with no password > offers nothing once one is set
  - [+] ag-package-card — a web interface with no password > offers nothing before the package is installed
  - [+] ag-package-card — a web interface with no password > offers nothing for a package without a web interface
  - [+] ag-package-card — a web interface with no password > offers nothing to a guest
  - [+] ag-package-card — a vendor trial limit > says what the vendor limits, once it is installed (0.01s)
  - [+] ag-package-card — a vendor trial limit > carries no badge asserting a trial
  - [+] ag-package-card — a vendor trial limit > keeps saying it while the package is updating
  - [+] ag-package-card — a vendor trial limit > leaves it to the install dialog before then
  - [+] ag-package-card — a vendor trial limit > says nothing for a package the vendor does not limit

**js/components/molecules/ag-package-install-dialog.test.js**

  - [+] ag-package-install-dialog > what it asks the core for > reads the notices of any package (0.05s)
  - [+] ag-package-install-dialog > what it asks the core for > does not ask for versions when the package offers no choice (0.01s)
  - [+] ag-package-install-dialog > what it asks the core for > asks for versions when the package offers the choice (0.02s)
  - [+] ag-package-install-dialog > accepting the licence > keeps Install out of reach until the terms are accepted (0.02s)
  - [+] ag-package-install-dialog > accepting the licence > allows Install once they are (0.02s)
  - [+] ag-package-install-dialog > accepting the licence > asks for nothing when the package ships no notice (0.01s)
  - [+] ag-package-install-dialog > accepting the licence > shows the licence text it was given
  - [+] ag-package-install-dialog > accepting the licence > forgets an acceptance when it closes (0.01s)
  - [+] ag-package-install-dialog > choosing a version > preselects the newest line when nothing is installed (0.02s)
  - [+] ag-package-install-dialog > choosing a version > preselects the line already installed
  - [+] ag-package-install-dialog > choosing a version > reads the major through a Debian epoch
  - [+] ag-package-install-dialog > choosing a version > falls back to the newest when the installed line is gone (0.01s)
  - [+] ag-package-install-dialog > choosing a version > sends the version that is selected (0.02s)
  - [+] ag-package-install-dialog > choosing a version > sends no version for a package that offers no choice
  - [+] ag-package-install-dialog > choosing a version > names the chosen version on the button
  - [+] ag-package-install-dialog > when the terms cannot be read > says the terms could not be read
  - [+] ag-package-install-dialog > when the terms cannot be read > still asks for acceptance before Install
  - [+] ag-package-install-dialog > when the terms cannot be read > treats a request that failed outright the same way
  - [+] ag-package-install-dialog > when the terms cannot be read > points at where the vendor publishes them (0.01s)
  - [+] ag-package-install-dialog > lines this box cannot install > names them with what they lack (0.02s)
  - [+] ag-package-install-dialog > lines this box cannot install > does not offer them as a choice
  - [+] ag-package-install-dialog > lines this box cannot install > sits in the version section, under the choices (0.02s)
  - [+] ag-package-install-dialog > lines this box cannot install > keeps a section of its own when no line can be installed (0.02s)
  - [+] ag-package-install-dialog > when the version list cannot be fetched > says so
  - [+] ag-package-install-dialog > dismisses without installing (0.01s)
  - [+] ag-package-install-dialog > the web interface password > comes prefilled with a random password, shown in clear (0.02s)
  - [+] ag-package-install-dialog > the web interface password > names the user and where to sign in (0.01s)
  - [+] ag-package-install-dialog > the web interface password > sends the password that is in the field (0.01s)
  - [+] ag-package-install-dialog > the web interface password > keeps Install out of reach while the password is unusable, and says why (0.01s)
  - [+] ag-package-install-dialog > the web interface password > asks for nothing when the box already has credentials
  - [+] ag-package-install-dialog > the web interface password > draws a new one each time it opens (0.02s)
  - [+] ag-package-install-dialog > the web interface password > is not asked for a package without a web interface
  - [+] ag-package-install-dialog > keeps its buttons in the footer, out of the part that scrolls
  - [+] ag-package-install-dialog — a vendor trial limit > says it before anything is installed
  - [+] ag-package-install-dialog — a vendor trial limit > says nothing for a package the vendor does not limit
  - [+] ag-package-install-dialog — a vendor trial limit > still says nothing is configured by installing it
  - [+] ag-package-install-dialog — what an install over a package interrupts > says it when the page gives it
  - [+] ag-package-install-dialog — what an install over a package interrupts > says nothing of the kind otherwise

**js/components/molecules/ag-package-uninstall-dialog.test.js**

  - [+] ag-package-uninstall-dialog > asks the question and says what the uninstall interrupts (0.05s)
  - [+] ag-package-uninstall-dialog > offers to delete the settings, unticked, and says they are kept otherwise (0.02s)
  - [+] ag-package-uninstall-dialog > makes Uninstall orange, as the tile's UNINSTALL and every confirmation that deletes (0.01s)
  - [+] ag-package-uninstall-dialog > a plain confirmation keeps the settings (0.01s)
  - [+] ag-package-uninstall-dialog > ticked, it asks for the deletion and says what it costs (0.01s)
  - [+] ag-package-uninstall-dialog > never carries the choice over to the next package (0.01s)
  - [+] ag-package-uninstall-dialog > offers nothing for a package whose uninstall already deletes everything
  - [+] ag-package-uninstall-dialog > cancelling asks to close and confirms nothing
  - [+] ag-package-uninstall-dialog > shows a label as text, never as markup

**js/components/molecules/ag-package-web-password-dialog.test.js**

  - [+] ag-package-web-password-dialog > opens with a usable random password, in clear (0.07s)
  - [+] ag-package-web-password-dialog > says the service restarts to use it (0.01s)
  - [+] ag-package-web-password-dialog > sets that explanation apart from the field, as a section of its own (0.02s)
  - [+] ag-package-web-password-dialog > sends the password that is in the field (0.02s)
  - [+] ag-package-web-password-dialog > keeps the button out of reach while the password is unusable (0.01s)
  - [+] ag-package-web-password-dialog > forgets the password when it closes
  - [+] ag-package-web-password-dialog > dismisses without sending anything
  - [+] ag-package-web-password-dialog > shows nothing for a package without a web interface

**js/components/molecules/ag-passkey-manager.test.js**

  - [+] removing a passkey > shows the device name as text in the question (0.02s)
  - [+] removing a passkey > removes nothing when the question is declined

**js/components/molecules/ag-playback-controls.test.js**

  - [+] a track > offers the five buttons (0.06s)
  - [+] a track > greys Previous and Next when unavailable, and only them
  - [+] a live broadcast > played alone, greys everything but Play / Pause
  - [+] a live broadcast > played alone, keeps a mode left on live, so it can be turned off (0.02s)
  - [+] a live broadcast > played alone, greys a mode once it is off
  - [+] a live broadcast > with entries behind it, lights the modes that act on them
  - [+] a live broadcast > last in the queue, lights the modes too: Repeat would go round
  - [+] a source that takes no Repeat or Shuffle > greys both, and nothing else
  - [+] a source that takes no Repeat or Shuffle > greys Repeat alone when it takes the other
  - [+] a source that takes no Repeat or Shuffle > greys Shuffle alone when it takes the other
  - [+] a source that takes no Repeat or Shuffle > lights them once it does
  - [+] the row never changes, whatever plays > a track: the same five buttons, in the same order (0.01s)
  - [+] the row never changes, whatever plays > a network speaker: the same five buttons, in the same order
  - [+] the row never changes, whatever plays > the last track: the same five buttons, in the same order
  - [+] the row never changes, whatever plays > a station alone: the same five buttons, in the same order
  - [+] the row never changes, whatever plays > a station with tracks behind: the same five buttons, in the same order
  - [+] the row never changes, whatever plays > draws a greyed button as inert, its hover included
  - [+] what the buttons send > emits the action of the button pressed
  - [+] what the buttons send > sends the mode to set from Repeat and Shuffle
  - [+] what the buttons send > sends nothing from a greyed button, on a station alone
  - [+] what the buttons send > sends nothing from a greyed button, where the source takes neither mode

**js/components/molecules/ag-playlist-details.test.js**

  - [+] ag-playlist-details — a new playlist > asks for a name and an optional description, and says it starts empty (0.09s)
  - [+] ag-playlist-details — a new playlist > creates it with both fields, never retried, and says where it is (0.03s)
  - [+] ag-playlist-details — a new playlist > creates on Enter, from either field (0.02s)
  - [+] ag-playlist-details — a new playlist > stays open on a failure, with the core's reason, and can be tried again (0.02s)
  - [+] ag-playlist-details — a new playlist > belongs to its write until the service has answered (0.03s)
  - [+] ag-playlist-details — renaming > opens on the playlist's name and description (0.01s)
  - [+] ag-playlist-details — renaming > sends the description back with the new name, since the service replaces both (0.02s)
  - [+] ag-playlist-details — renaming > says "saved" when only the description changed (0.02s)
  - [+] ag-playlist-details — renaming > writes nothing when nothing changed (0.02s)
  - [+] ag-playlist-details — renaming > forgets what was typed and cancelled: it reopens on the playlist (0.03s)
  - [+] ag-playlist-details — renaming > never gives two dialogs on one screen the same field ids (0.03s)

**js/components/molecules/ag-playlist-page.test.js**

  - [+] describeTracks / describeDeletion > counts the tracks and sums their minutes
  - [+] describeTracks / describeDeletion > leaves the duration out when no track carries one, and never says 0 min
  - [+] describeTracks / describeDeletion > says what a deletion takes and what it leaves
  - [+] ag-playlist-page — what it shows > reads the tracks of its playlist and numbers them, with their durations (0.16s)
  - [+] ag-playlist-page — what it shows > draws the music note at its head when the playlist has no artwork (0.05s)
  - [+] ag-playlist-page — what it shows > heads the page with the playlist, counted from its tracks (0.06s)
  - [+] ag-playlist-page — what it shows > names a track's album, unless it is only the playlist's own name (0.05s)
  - [+] ag-playlist-page — what it shows > says the playlist is being read, then why it could not be, with a retry (0.06s)
  - [+] ag-playlist-page — what it shows > says an empty playlist is empty, and offers nothing to play (0.02s)
  - [+] ag-playlist-page — what it shows > goes back when asked (0.04s)
  - [+] ag-playlist-page — playing > plays the playlist from the track tapped, and opens the player (0.05s)
  - [+] ag-playlist-page — playing > plays the whole of it from Play, and queues the whole of it from Queue (0.11s)
  - [+] ag-playlist-page — playing > does not open the player when the play was refused (0.07s)
  - [+] ag-playlist-page — the account's own playlist > renders its dialogs on <body>, where the tab's stacking cannot bury them (0.03s)
  - [+] ag-playlist-page — the account's own playlist > offers Rename, Delete, and a removal on every track (0.04s)
  - [+] ag-playlist-page — the account's own playlist > takes a track out at once — every copy of it, as the service does (0.05s)
  - [+] ag-playlist-page — the account's own playlist > says so when the track had already gone, and takes it off the page all the same (0.03s)
  - [+] ag-playlist-page — the account's own playlist > keeps the track when the removal failed, and says why (0.05s)
  - [+] ag-playlist-page — the account's own playlist > sends one removal for a track tapped twice while the first is on its way (0.05s)
  - [+] ag-playlist-page — the account's own playlist > opens the rename dialog on the playlist, and shows the new name once saved (0.05s)
  - [+] ag-playlist-page — the account's own playlist > asks with an orange Delete, like every button that deletes (0.03s)
  - [+] ag-playlist-page — the account's own playlist > deletes it once confirmed, never retried, and goes back (0.05s)
  - [+] ag-playlist-page — the account's own playlist > stays on the page when the deletion failed, with the reason (0.05s)
  - [+] ag-playlist-page — the service's own selection > offers no writes of its own, and each track to one of the account's playlists (0.03s)
  - [+] ag-playlist-page — the service's own selection > hands a track to the picker, with what it shows (0.03s)
  - [+] ag-playlist-page — changes made elsewhere > reads its tracks again, without blanking them, after a change to its playlist (0.03s)
  - [+] ag-playlist-page — changes made elsewhere > ignores a change to another playlist, or on another source (0.03s)
  - [+] ag-playlist-page — changes made elsewhere > stops listening once it is gone (0.03s)

**js/components/molecules/ag-playlist-picker.test.js**

  - [+] ag-playlist-picker — the list > opens on request and lists the account playlists of the item's source (0.09s)
  - [+] ag-playlist-picker — the list > draws the music note behind a playlist without artwork, as for any missing cover (0.02s)
  - [+] ag-playlist-picker — the list > says when the account has no playlist yet (0.01s)
  - [+] ag-playlist-picker — the list > says why the list could not be read, and reads it again on Retry (0.03s)
  - [+] ag-playlist-picker — the list > never shows the list answered for a previous item (0.03s)
  - [+] ag-playlist-picker — adding > adds to the playlist picked, never retried behind the person's back, and says so (0.02s)
  - [+] ag-playlist-picker — adding > says when the track was already there (0.02s)
  - [+] ag-playlist-picker — adding > announces an add that changed the playlist, and only that one (0.03s)
  - [+] ag-playlist-picker — adding > keeps the dialog open on a failure, with the core's reason (0.03s)
  - [+] ag-playlist-picker — adding > belongs to its item until the service has answered (0.03s)
  - [+] ag-playlist-picker — a new playlist > offers "Create and add" only once a name is typed (0.03s)
  - [+] ag-playlist-picker — a new playlist > creates the playlist, then adds the item to it — neither retried automatically (0.03s)
  - [+] ag-playlist-picker — a new playlist > shows the core's list as it is, in its order — no copy of its own (0.02s)
  - [+] ag-playlist-picker — a new playlist > writes nothing else when the creation fails (0.03s)
  - [+] ag-playlist-picker — a new playlist > lists the new playlist when the add after it fails, so one tap retries (0.04s)
  - [+] describeAdd — the words for what the core answered > track { added: 1, already: +0 } → success
  - [+] describeAdd — the words for what the core answered > track { added: +0, already: 1 } → info
  - [+] describeAdd — the words for what the core answered > album { added: 8, already: +0 } → success
  - [+] describeAdd — the words for what the core answered > album { added: 5, already: 3 } → success
  - [+] describeAdd — the words for what the core answered > album { added: 1, already: 1 } → success
  - [+] describeAdd — the words for what the core answered > album { added: +0, already: 8 } → info

**js/components/molecules/ag-pro-lock-card.test.js**

  - [+] ag-pro-lock-card > is a real button naming the feature, with the padlock (0.05s)
  - [+] ag-pro-lock-card > holds phrasing content only, as a button must
  - [+] ag-pro-lock-card > draws a mark it is handed, as the source cards draw it
  - [+] ag-pro-lock-card > shows the initials of a feature without a logo
  - [+] ag-pro-lock-card > leads to the licence panel on a tap (0.01s)

**js/components/molecules/ag-profile-card.test.js**

  - [+] profileStatus > reads FAILED, in red, for a profile in error
  - [+] profileStatus > reads ACTIVE, PENDING or IDLE for the others
  - [+] profileStatus > names the profile in use and the others as the filter above the tiles does
  - [+] the badges beside ACTIVATE > says UNAVAILABLE as a tint
  - [+] the badges beside ACTIVATE > counts the failed services as a tint
  - [+] the badges beside ACTIVATE > shows neither for an available profile with nothing failed

**js/components/molecules/ag-progress-bar.test.js**

  - [+] a live broadcast > shows a Live marker instead of the track and the times (0.03s)
  - [+] a live broadcast > dims the marker while paused
  - [+] a live broadcast > greys out paused in the shade of the greyed transport buttons
  - [+] a live broadcast > ticks nothing
  - [+] back to a track > brings the bar, its times and its ticker back (0.02s)
  - [+] back to a track > ticks for a track that starts playing as its title changes
  - [+] when the source goes back > follows a seek made from another controller
  - [+] when the source goes back > follows the track restarting
  - [+] when the source goes back > takes a restart reported as 0 from the report after it
  - [+] when the source goes back > keeps counting through a 0 from a source that gives no position
  - [+] when the source goes back > does not step back to a report that lags without going back
  - [+] when the source goes back > does not step back to a report a little behind the previous one
  - [+] when the source goes back > starts the next track of the same name at its beginning
  - [+] when the source goes back > leaves the bar where the finger put it until the source gives a position
  - [+] a new track > starts a track replayed with Previous at its beginning, not where it was left
  - [+] a new track > judges the new track's reports against its own, not the last track's
  - [+] a new track > does so straight back from the next one too
  - [+] a new track > picks another source's track up where a bar last saw it, when the source gives no position
  - [+] a new track > does not lend one source's position to another source's track of the same name
  - [+] a new track > sees a source it turns back to went back, when the source gives a position again
  - [+] a new track > keeps the track through a title blank for a moment
  - [+] a new track > takes a title after a blank for the new track it is
  - [+] a new track > takes a new length under the same title for a new track, on a source with no position
  - [+] a new track > keeps the track when its length is the same, or when the source gives positions
  - [+] a new track > does not resume a source's former track on its new one (0.01s)
  - [+] a bar created again > picks the track up where the last bar left it
  - [+] a bar created again > sees that the source went back while no bar showed it
  - [+] a bar created again > remembers one track per source: the one it played last
  - [+] the knob held > asks once for where it is let go
  - [+] the knob held > does not move in the next track
  - [+] the knob held > stays under the finger when the source reports where the music is
  - [+] the knob held > is no longer held once the bar is gone

**js/components/molecules/ag-prov-dop-switch.test.js**

  - [+] ag-prov-dop-switch > shows what MPD applies
  - [+] ag-prov-dop-switch > names the switch the same for the eye and for assistive technology
  - [+] ag-prov-dop-switch > says what the switch does when MPD says what it applies
  - [+] ag-prov-dop-switch > is disabled, and says why, when MPD cannot say
  - [+] ag-prov-dop-switch > is disabled while the parent applies a change
  - [+] ag-prov-dop-switch > is off and disabled, and says why, while another output is chosen
  - [+] ag-prov-dop-switch > relays a flip to the parent, which owns the value

**js/components/molecules/ag-prov-dsd-volume-switch.test.js**

  - [+] ag-prov-dsd-volume-switch > shows the DAC's setting
  - [+] ag-prov-dsd-volume-switch > is named for what it does
  - [+] ag-prov-dsd-volume-switch > says what it does, for any player, when the setting is read
  - [+] ag-prov-dsd-volume-switch > is disabled, and says why, when the setting cannot be read
  - [+] ag-prov-dsd-volume-switch > is off and disabled, and says why, while another output is chosen
  - [+] ag-prov-dsd-volume-switch > is disabled while the parent applies a change
  - [+] ag-prov-dsd-volume-switch > relays a flip to the parent, which owns the value

**js/components/molecules/ag-prov-library-picker.test.js**

  - [+] payloadFor > manual path → music_directory
  - [+] payloadFor > manual empty/whitespace → null
  - [+] payloadFor > usb source → library_usb_uuid + fstype
  - [+] payloadFor > mount source → music_directory
  - [+] payloadFor > no choice → null
  - [+] payloadFor > out-of-range source index → null
  - [+] the deliberate "no library" choice > sends an EMPTY path, not an absent field
  - [+] the deliberate "no library" choice > is usable, unlike "nothing chosen yet"
  - [+] the deliberate "no library" choice > reaches the request as an explicit empty path
  - [+] the deliberate "no library" choice > ignores a manual path left behind in the field
  - [+] _emit > updates state and emits library-change with the resolved payload (usb)
  - [+] _emit > emits null payload for an empty manual path
  - [+] reindexChoice > passes manual and null choices through unchanged
  - [+] reindexChoice > re-anchors a card selection to its new index by identity
  - [+] reindexChoice > keeps the index when nothing before it changed
  - [+] reindexChoice > clears the selection when its source is gone
  - [+] reindexChoice > matches USB sources by uuid, not path
  - [+] reindexChoice > clears when the previous index is out of range
  - [+] clearRemovedManual > clears a manual selection pointing at the removed mountpoint
  - [+] clearRemovedManual > keeps a manual selection pointing elsewhere
  - [+] clearRemovedManual > leaves a card (src:) or empty selection untouched

**js/components/molecules/ag-prov-output-picker.test.js**

  - [+] _select > sets selected to the candidate hw and emits output-select with the candidate

**js/components/molecules/ag-qobuz-connection.test.js**

  - [+] AgQobuzConnection connected description > shows the plan and the format on a subscribed account
  - [+] AgQobuzConnection connected description > replaces the whole line when the plan has ended
  - [+] AgQobuzConnection connected description > reads an unknown answer as subscribed
  - [+] AgQobuzConnection connected description > falls back to Active when the plan carries no name
  - [+] AgQobuzConnection connected description > names an unknown format id rather than hiding it
  - [+] AgQobuzConnection words > says "Signed in" of the account signed in
  - [+] AgQobuzConnection words > offers "Sign in", and says it is waiting once pressed
  - [+] AgQobuzConnection sign-in window > opens the window on the click, before the box has answered
  - [+] AgQobuzConnection sign-in window > closes the window and says why, in the core's words, when the sign-in cannot start
  - [+] AgQobuzConnection sign-in window > reads an answer without an address as a failure, not as a wait
  - [+] AgQobuzConnection sign-in window > falls back to a tab when the window was blocked even on the click
  - [+] AgQobuzConnection sign-in window > stops when the window was closed while the box was answering
  - [+] AgQobuzConnection.reload — Manage shown again > reads the connection again, without the Loading… placeholder
  - [+] AgQobuzConnection.reload — Manage shown again > leaves a sign-in under way to its polling
  - [+] AgQobuzConnection.reload — Manage shown again > tells the page when the account was signed out from another device

**js/components/molecules/ag-radio-card.test.js**

  - [+] a tap on a radio card > plays the station (0.06s)
  - [+] a tap on a radio card > on the star toggles the favourite, and plays nothing (0.01s)
  - [+] a tap on a radio card > on the plus adds the station to My Live Radio, and plays nothing
  - [+] a tap on a radio card > on "more" unfolds the actions, and plays nothing (0.01s)
  - [+] the actions a row shows > in My Live Radio: star and more, no plus and no check mark
  - [+] the actions a row shows > a search result not saved yet: plus and star, nothing to fold
  - [+] the actions a row shows > a search result already in My Live Radio: more offers only the removal (0.02s)
  - [+] the actions a row shows > a favourite outside My Live Radio: plus, and more offers only Edit (0.01s)
  - [+] the unfolded actions > say whether they are open, and point at them only while they exist (0.02s)
  - [+] the unfolded actions > can be shown open from the first render
  - [+] the unfolded actions > fold when "more" has nothing left to offer, and do not unfold on their own (0.01s)
  - [+] the unfolded actions > fold back on a second tap on "more"
  - [+] the unfolded actions > Edit asks to edit the station, folds the actions, and plays nothing (0.01s)
  - [+] the unfolded actions > Remove is orange, like every button that deletes
  - [+] the unfolded actions > Edit and Remove are compact buttons, as a tile's actions: at 44px they were the view's only large buttons
  - [+] the unfolded actions > Remove takes the station out of My Live Radio, folds the actions, and plays nothing (0.01s)
  - [+] the unfolded actions > fold when the row starts showing another station
  - [+] the unfolded actions > stay open when the same station is handed again
  - [+] what a row says of the stream > gives the catalogue codec and bitrate when nothing was read in the stream
  - [+] what a row says of the stream > gives what the stream says where the catalogue lists FLAC as OGG, and its resolution
  - [+] what a row says of the stream > keeps the catalogue bitrate for a lossy stream found in an Ogg wrapper

**js/components/molecules/ag-roon-status.test.js**

  - [+] what each state says > names the missing endpoint and where to install it
  - [+] what each state says > tells the owner to check their Core when nothing answers
  - [+] what each state says > says where to click, and under which name, while waiting
  - [+] what each state says > carries the name the box reports, not one written into the interface
  - [+] what each state says > counts the zones once connected, in the singular when there is one
  - [+] what it refuses to say > never leaves the panel blank on a state it does know
  - [+] what it refuses to say > says nothing about a state it does not recognise
  - [+] what it refuses to say > says nothing when the box could not be reached at all
  - [+] what it refuses to say > shows a checking line only while the first answer is pending
  - [+] refresh > keeps the last known state when a request fails
  - [+] refresh > tells the card when a session comes up, so it can load the zones
  - [+] refresh > bypasses the cache when the owner says they have just enabled it
  - [+] while the box is still trying > shows the checking state the box reports
  - [+] while the box is still trying > looks again by itself, once, rather than staying on "Checking" for good
  - [+] while the box is still trying > gives up looking on its own rather than polling the box for ever
  - [+] while the box is still trying > starts looking again when the owner asks
  - [+] while the box is still trying > arms nothing once the card has been collapsed mid-request
  - [+] while the box is still trying > stops looking when the card goes away

**js/components/molecules/ag-roon-zone-list.test.js**

  - [+] the zones > checks the zone chosen, and only it
  - [+] the zones > says the state of each zone in the library's words
  - [+] the zones > marks only the zone the sound goes through as playing, for its green
  - [+] the zones > says nothing of a stopped zone: the check mark says which one is chosen
  - [+] the zones > paints Playing green and leaves the other words grey
  - [+] the zones > draws each zone as a real button
  - [+] the zones > names the zone tapped, by id and name
  - [+] the zones > names the zone already chosen too: the player may show another since
  - [+] Move here: the music goes on in another zone > stands on every zone but the one the music is in, beside the button that chooses it
  - [+] Move here: the music goes on in another zone > is on none when there is no music to move
  - [+] Move here: the music goes on in another zone > asks the box, then chooses the zone: the check mark and the player go with the music
  - [+] Move here: the music goes on in another zone > says "Moving…" meanwhile, whatever Roon says of the two zones, and nothing else can be asked
  - [+] Move here: the music goes on in another zone > chooses the zone all the same when the check mark came to it first
  - [+] Move here: the music goes on in another zone > leaves the player where the reader has gone meanwhile: tapped here, the box not having heard of it yet
  - [+] Move here: the music goes on in another zone > leaves the player where the reader has gone meanwhile: on another screen, as the box says
  - [+] Move here: the music goes on in another zone > leaves the player where the reader has gone meanwhile: tapped here, as the box says too
  - [+] Move here: the music goes on in another zone > asks first when the zone plays music of its own, and once
  - [+] Move here: the music goes on in another zone > tells why the music did not move, chooses nothing, and can be pressed again
  - [+] zoneToMove: the music that is heard > the one chosen, while it plays
  - [+] zoneToMove: the music that is heard > the only one that plays, when it is not the one chosen
  - [+] zoneToMove: the music that is heard > one about to play
  - [+] zoneToMove: the music that is heard > the one chosen, paused, when nothing plays
  - [+] zoneToMove: the music that is heard > none when several play, and not the one chosen
  - [+] zoneToMove: the music that is heard > none when nothing plays and the one chosen is stopped
  - [+] zoneToMove: the music that is heard > none when nothing plays and none is chosen
  - [+] zoneToMove: the music that is heard > Roon's word whatever its case
  - [+] zoneToMove: the music that is heard > none without zones
  - [+] no zone > says "Loading zones…" while the first reading runs
  - [+] no zone > gives the Roon status panel the place, not a dead end
  - [+] no zone > keeps the status panel in place while the zones are read again
  - [+] no zone > keeps the zones on screen while they are read again
  - [+] no zone > answers a status panel that says "connected" by reading the zones past the cache
  - [+] reading them > takes what Roon lists, and nothing from a failed reading
  - [+] reading them > counts a failed first reading as read: the status panel says why
  - [+] reading them > reads past the cache when the list comes back on screen, not at its first render
  - [+] reading them > reads them on mount
  - [+] what the box sends > puts a zone started since on "Playing", with no question (0.05s)
  - [+] what the box sends > gives the place to the status panel once Roon is gone, and back to the zones (0.05s)
  - [+] what the box sends > stands for the first reading, when it comes first
  - [+] what the box sends > is left while the list is hidden: the status panel would look for Roon for nobody (0.05s)
  - [+] what the box sends > is no longer followed once the list has left the page (0.05s)
  - [+] zoneStateWord > playing reads as "Playing"
  - [+] zoneStateWord > paused reads as "Paused"
  - [+] zoneStateWord > loading reads as "Loading…"
  - [+] zoneStateWord > PLAYING reads as "Playing"
  - [+] zoneStateWord > stopped reads as ""
  - [+] zoneStateWord > unknown reads as ""
  - [+] zoneStateWord > buffering reads as ""
  - [+] zoneStateWord > null reads as ""
  - [+] zoneStateWord > undefined reads as ""
  - [+] zoneStateWord >  reads as ""

**js/components/molecules/ag-rt-monitor.test.js**

  - [+] ag-rt-monitor — _load array coercion > keeps an array response as-is
  - [+] ag-rt-monitor — _load array coercion > coerces an undefined response to [] (no .map crash)
  - [+] ag-rt-monitor — _load array coercion > coerces a non-array object response to []
  - [+] ag-rt-monitor — _load array coercion > leaves _processes an array and records the error when apiGet throws
  - [+] ag-rt-monitor — MPD read on its sound threads > says which threads the reading comes from
  - [+] ag-rt-monitor — MPD read on its sound threads > a program read on its main thread carries no such line
  - [+] ag-rt-monitor — MPD read on its sound threads > a sound outranked by the rest of MPD shows OUTRANKED, not a green badge
  - [+] ag-rt-monitor — MPD read on its sound threads > sound threads MPD could not raise still read NON-RT
  - [+] ag-rt-monitor — MPD read on its sound threads > explains OUTRANKED only when a program is

**js/components/molecules/ag-service-card.test.js**

  - [+] a figure nobody measured > is a dash on the tile
  - [+] a figure nobody measured > never says 0.0 MB/s for it, anywhere on the card
  - [+] a figure nobody measured > draws no sparkline for it — while CPU keeps its own
  - [+] a figure nobody measured > opens no expanded chart for it, even when everything is expanded
  - [+] a figure that was measured > is printed, with its sparkline
  - [+] a figure that was measured > still expands
  - [+] a figure that was measured > keeps a genuine zero as a zero — an idle service reads nothing
  - [+] the expanded charts > take the theme's chart colours — never a status colour (2026-10-13)
  - [+] a critical service > is tagged CRITICAL with a tint, the same tag as on the Config and Systemd cards
  - [+] a critical service > is not tagged when the chain can do without it
  - [+] the badges beside START and RESTART > says FAILED as a tint
  - [+] the badges beside START and RESTART > says NOT INSTALLED as a tint
  - [+] a failed service > reads FAILED in red, as a failed profile does
  - [+] a failed service > leaves RUNNING, STOPPED and PENDING to the others
  - [+] a failed service > is named as the filter above the tiles names it, as running and stopped ones are
  - [+] a service on its way from one state to another > reads PENDING while activating, and its buttons wait
  - [+] a service on its way from one state to another > reads PENDING while deactivating, and its buttons wait
  - [+] a service on its way from one state to another > reads PENDING while reloading, and its buttons wait
  - [+] for how long a service has run > 45 s reads 45s
  - [+] for how long a service has run > 8700 s reads 2h 25m
  - [+] for how long a service has run > 266400 s reads 3d 2h
  - [+] for how long a service has run > never reads the date the box gives, which is on another clock
  - [+] for how long a service has run > is not written under a service that does not run
  - [+] CRITICAL sits at the right edge of the tile > is pushed to the end of the row of actions
  - [+] CRITICAL sits at the right edge of the tile > in a row that takes the footer's width
  - [+] CRITICAL sits at the right edge of the tile > is the last of the row, after the buttons and the other tags

**js/components/molecules/ag-service-detail-modal.test.js**

  - [+] a figure nobody measured > is a dash for memory, not a zero
  - [+] a figure nobody measured > is a dash for the network rates too
  - [+] a figure that is genuinely zero > stays a zero — a stopped service reads nothing, and says so
  - [+] a figure that is genuinely zero > prints real figures unchanged

**js/components/molecules/ag-sleep-timer.test.js**

  - [+] the header button > shows the clock alone while no timer is set (0.04s)
  - [+] the header button > keeps the clock and shows the time left beside it while counting
  - [+] the header button > counts the time left down
  - [+] the header button > goes back to the clock alone once the timer is cleared
  - [+] the popover > offers the presets and sends the one chosen (0.02s)
  - [+] the popover > offers Cancel only while counting (0.01s)
  - [+] its style > spaces the clock and the time left with a step of the scale

**js/components/molecules/ag-stats-charts.test.js**

  - [+] ag-stats-bars > draws a bar per day, as tall as its time against a round top (0.08s)
  - [+] ag-stats-bars > each bar is a button saying its day and its time (0.02s)
  - [+] ag-stats-bars > a tap puts the bar in the readout and fades the others (0.02s)
  - [+] ag-stats-bars > the keyboard reads a bar as a tap does (0.02s)
  - [+] ag-stats-bars > another period picks nothing (0.03s)
  - [+] ag-stats-bars > draws nothing without bars
  - [+] ag-stats-shares > writes each row's time and share, its bar against the largest (0.01s)
  - [+] ag-stats-shares > greys a row said to name nothing
  - [+] ag-stats-quality > cuts the bar in the classes heard, best first, and names them all in the legend (0.02s)
  - [+] ag-stats-quality > draws nothing when nothing was heard
  - [+] ag-stats-headline > leads with the time, then the listens, albums and days with music (0.01s)
  - [+] ag-stats-top > ranks the artists first, and switches to albums and tracks (0.02s)
  - [+] ag-stats-top > the selector is the system's filter bar
  - [+] ag-stats-top > says when there is nothing to rank
  - [+] ag-stats-top > reads each kind's lines
  - [+] ag-stats-top > shows each row's cover, the note when the core knows none (0.01s)
  - [+] ag-stats-recent > a station is its name, live; a track its title, artist and album
  - [+] ag-stats-recent > lists the listens with where they came from and came out (0.01s)
  - [+] ag-stats-recent > says when nothing played
  - [+] ag-stats-recent > a track shows its cover, a station its logo, else the note or the radio (0.02s)
  - [+] ag-stats-recent > marks a listen still going where the others say when they started (0.02s)
  - [+] ag-stats-hours > draws seven rows of 24 squares, each a button saying its day, hour and time (0.10s)
  - [+] ag-stats-hours > the busiest hour is the strongest step, any time at all at least the first, nothing the pale tint (0.08s)
  - [+] ag-stats-hours > a tap puts the square in the readout, a new week clears it (0.08s)
  - [+] ag-stats-hours > the keyboard reaches a square as a tap does (0.05s)
  - [+] ag-stats-hours > a week of nothing, or none at all, draws nothing
  - [+] ag-stats-hours > a short or damaged week reads its missing hours as nothing (0.04s)
  - [+] ag-stats-hours > its legend runs from nothing to the strongest step (0.06s)

**js/components/molecules/ag-system-actions.test.js**

  - [+] reconnect polling after a restart > asks the core for /health and reloads once it answers (0.07s)
  - [+] reconnect polling after a restart > keeps polling while the core is away (0.01s)

**js/components/molecules/ag-system-tile.test.js**

  - [+] the reading > puts a percent sign against the number, on its line (0.04s)
  - [+] the reading > puts any other unit after a space, on its line
  - [+] the reading > writes no unit when the tile has none
  - [+] the max caption > names the highest measurement with a percent sign glued on
  - [+] the max caption > spaces any other unit
  - [+] the max caption > ignores what was not measured
  - [+] the max caption > says nothing before the first measurement
  - [+] the duration caption > reads the span of the held measurements
  - [+] the duration caption > does not print "0m" under a minute
  - [+] the duration caption > says nothing below two measurements
  - [+] the chart it draws > is the bars variant, on the window the dashboard keeps (0.03s)
  - [+] the connection tile > reads "Live updates: Connected" — "SSE stream" is a word only a developer knows
  - [+] the connection tile > says when the updates are not coming

**js/components/molecules/ag-systemd-card.test.js**

  - [+] critical service > is tagged CRITICAL with a tint, the same tag as on the Services and Config cards
  - [+] critical service > is not tagged when the chain can do without it
  - [+] removing an override > is orange, like every button that deletes
  - [+] the I/O and IP accounting tags > are green and beat while the accounting is on
  - [+] the I/O and IP accounting tags > are grey and still while it is off: an option turned off is no failure, so not red (2026-10-13)

**js/components/molecules/ag-tabs-layout.test.js**

  - [+] ag-tabs — the layout the screen gives > gives a computer the bar (0.10s)
  - [+] ag-tabs — the layout the screen gives > gives a computer the bar even where the column had been chosen (0.01s)
  - [+] ag-tabs — the layout the screen gives > gives a phone the column, in either orientation (0.02s)
  - [+] ag-tabs — the layout the screen gives > counts a screen whose short side is 768 px as a phone (0.01s)
  - [+] ag-tabs — the layout the screen gives > ends the bar on Manual, so its automatic margin pushes Manual alone to the right (0.01s)
  - [+] ag-tabs — the layout the screen gives > offers no Switch button, on a computer or a phone (0.03s)
  - [+] ag-tabs — the layout follows the screen > goes to the column on a small screen, and back to the bar on a large one (0.01s)
  - [+] ag-tabs — the layout follows the screen > shows the bar it comes back to, though the column had been closed (0.01s)
  - [+] ag-tabs — the layout follows the screen > stops following once gone (0.01s)
  - [+] ag-tabs — the layout follows the screen > brings the column back as it was left: closed (0.01s)
  - [+] ag-tabs — the layout follows the screen > brings the column back as it was left: open, when it was left open (0.01s)
  - [+] ag-tabs — the layout follows the screen > keeps an open column open through a resize that keeps the screen a phone
  - [+] ag-tabs — the layout follows the screen > keeps a column set on a computer through a resize that keeps the screen a computer
  - [+] ag-tabs — the layout follows the screen > drops an auto-close pending when the layout changes: the bar is not marked hidden (0.04s)

**js/components/molecules/ag-tabs-library-row.test.js**

  - [+] ag-tabs — the library's tab bar in the column > sits right under the Library entry, once a tap has unfolded it (0.13s)
  - [+] ag-tabs — the library's tab bar in the column > is folded until Library is tapped — even with Library shown (0.02s)
  - [+] ag-tabs — the library's tab bar in the column > a tap on Library unfolds it, without opening the page nor closing the column (0.05s)
  - [+] ag-tabs — the library's tab bar in the column > a second tap folds it (0.03s)
  - [+] ag-tabs — the library's tab bar in the column > folds whenever the column closes, so the column opens on Library folded (0.03s)
  - [+] ag-tabs — the library's tab bar in the column > folds by every path that closes the column: a tab chosen, the toggle, the pointer leaving (0.09s)
  - [+] ag-tabs — the library's tab bar in the column > folds when the tabs change layout, and comes back folded (0.03s)
  - [+] ag-tabs — the library's tab bar in the column > folds while Library cannot unfold, and does not come back unfolded with no tap (0.02s)
  - [+] ag-tabs — the library's tab bar in the column > keeps a state set before its first render: that render is no change of layout (0.03s)
  - [+] ag-tabs — the library's tab bar in the column > brings the unfolded views into view: Library is the last tab, on a short screen they land below (0.02s)
  - [+] ag-tabs — the library's tab bar in the column > says what it unfolds to a screen reader (0.02s)
  - [+] ag-tabs — the library's tab bar in the column > from another tab, the view the page was left on brings the page back as it was left (0.03s)
  - [+] ag-tabs — the library's tab bar in the column > another view from another tab, or the same view with Library shown, goes to the page as a tab (0.13s)
  - [+] ag-tabs — the library's tab bar in the column > offers the seven tabs before the page has said anything (0.03s)
  - [+] ag-tabs — the library's tab bar in the column > leaves the horizontal bar alone — the page's own bar sits under the Library tab there (0.02s)
  - [+] ag-tabs — the library's tab bar in the column > is offered on a Starter box: Library is open on every edition (0.03s)
  - [+] ag-tabs — the library's tab bar in the column > nor when the Library tab is hidden, even left unfolded (0.01s)
  - [+] ag-tabs — the library's tab bar in the column > shows what the page's bar shows: five tabs for the radio (0.02s)
  - [+] ag-tabs — the library's tab bar in the column > highlights nothing while another tab is shown (0.02s)
  - [+] ag-tabs — the library's tab bar in the column > reads the page's bar on connecting, when the page was there first (0.01s)
  - [+] ag-tabs — the library's tab bar in the column > a tap hands the page a tab, not a view (0.02s)
  - [+] ag-tabs — the library's tab bar in the column > and closes the column, even with Library already shown — folded for next time (0.02s)
  - [+] ag-tabs — the library's tab bar in the column > an arrow key moves the app nowhere, wherever it is pressed (0.04s)
  - [+] ag-tabs — the library's tab bar in the column > stops listening to the page once removed
  - [+] ag-tabs — what a screen reader is told > is a navigation named Main navigation, with no tablist nor tab inside — the column, Library unfolded (0.02s)
  - [+] ag-tabs — what a screen reader is told > is a navigation named Main navigation, with no tablist nor tab inside — the horizontal bar
  - [+] ag-tabs — what a screen reader is told > marks the page shown, and only it (0.02s)
  - [+] ag-tabs — what a screen reader is told > lets Tab reach every entry, not the page shown alone (0.03s)

**js/components/molecules/ag-tabs.test.js**

  - [+] ag-tabs — drag transform cleanup > _clearDragTransform > removes the inline transform from the sidebar and the toggle button
  - [+] ag-tabs — drag transform cleanup > _clearDragTransform > also resets the config modal when present
  - [+] ag-tabs — drag transform cleanup > _clearDragTransform > is safe when the toggle button is not present
  - [+] ag-tabs — drag transform cleanup > _handleTouchMove — edge-swipe turned vertical > clears the inline transform instead of leaving it stuck
  - [+] ag-tabs — drag transform cleanup > _handleTouchEnd — ends with no active/opening drag > clears any orphaned transform before the early return
  - [+] ag-tabs — licence gating > blocks the Pro tabs on Starter
  - [+] ag-tabs — licence gating > opens the library on every edition — its padlocks are on the Pro sources inside
  - [+] ag-tabs — licence gating > leaves the config tab open on Starter
  - [+] ag-tabs — licence gating > follows the core's verdict, so a tampered box is locked like the core locks it
  - [+] ag-tabs — licence gating > blocks nothing with Pro
  - [+] ag-tabs — licence gating > blocks nothing before the licence is read
  - [+] ag-tabs — reading the licence > shares the verdict, and leaves a tab it locks that opened before it arrived
  - [+] ag-tabs — reading the licence > asks once for triggers that arrive together
  - [+] ag-tabs — reading the licence > reads it again when the core comes back, not while it stays reachable
  - [+] ag-tabs — reading the licence > opens the licence panel for a locked tab, as every padlock does
  - [+] ag-tabs — reading the licence > takes an answer that names no status for no verdict, and locks nothing on it
  - [+] ag-tabs — reading the licence > stays on a tab the verdict leaves open
  - [+] ag-tabs — no connected-users counter > ignores an "admin" entry served by an older core, and keeps the others
  - [+] ag-tabs — Manual at the foot of the column > takes the foot, on a phone and on a computer alike
  - [+] ag-tabs — Manual at the foot of the column > takes the right-hand end of the horizontal bar, and only there
  - [+] ag-tabs — Manual at the foot of the column > keeps no style for the Switch button, gone with the choice of layout
  - [+] ag-tabs — the raw bar index.html writes > stays hidden until the component is defined, keeping its place
  - [+] ag-tabs — the raw bar index.html writes > is the markup the component reads: the plain buttons are still in the page
  - [+] ag-tabs — the mark at the head of the column > stands at the lg step, the largest that keeps its row on one line
  - [+] ag-tabs — the order of the tabs > ends on Library, after Admin

**js/components/molecules/ag-terminal.test.js**

  - [+] what the terminal says when the core closes it > an open terminal whose session ended
  - [+] what the terminal says when the core closes it > code 4001, open false
  - [+] what the terminal says when the core closes it > code 4003, open false
  - [+] what the terminal says when the core closes it > code 4003, open true
  - [+] what the terminal says when the core closes it > code 1000, open true
  - [+] where the terminal library comes from > loads xterm.js and the fit addon from the npm packages (0.19s)
  - [+] where the terminal library comes from > gives every terminal the same classes
  - [+] a library that could not be loaded > sends the user to a reload, and opens no connection
  - [+] a terminal left while its library loads > opens no connection once the panel is gone
  - [+] a terminal left while its library loads > still connects while the panel is there
  - [+] the events of a socket the terminal has moved on from > leaves the panel idle once disconnected
  - [+] the events of a socket the terminal has moved on from > leaves a new session alone
  - [+] the events of a socket the terminal has moved on from > still reports the close of the current socket
  - [+] reconnecting after a closed session > releases the terminal still on screen before opening a new one

**js/components/molecules/ag-tidal-connection.test.js**

  - [+] AgTidalConnection connected description > shows the asked-for tier and country on a subscribed account
  - [+] AgTidalConnection connected description > replaces the tier when the plan has ended
  - [+] AgTidalConnection connected description > says it without a country when the core reports none
  - [+] AgTidalConnection connected description > reads an unknown answer as subscribed
  - [+] AgTidalConnection words > says "Signed in" of the account signed in
  - [+] AgTidalConnection words > offers "Sign in"
  - [+] tidalSignInCode — the rule of the core > reads the code of Tidal's return address
  - [+] tidalSignInCode — the rule of the core > accepts a bare code, as the core does
  - [+] tidalSignInCode — the rule of the core > does not mistake the sign-in page for the return page
  - [+] tidalSignInCode — the rule of the core > finds nothing in an empty or short value
  - [+] tidalSignInCode — the rule of the core > finds nothing in an address without a code, or with an empty one
  - [+] tidalSignInCode — the rule of the core > ignores surrounding blanks and a fragment, like the core
  - [+] tidalSignInCode — the rule of the core > does not take a pasted sentence for a bare code
  - [+] tidalReturnCode — Tidal's own return address, and nothing else > reads the code of Tidal's return address
  - [+] tidalReturnCode — Tidal's own return address, and nothing else > takes no bare code: a password copied to sign in looks like one
  - [+] tidalReturnCode — Tidal's own return address, and nothing else > takes no other site's address, even one carrying a code
  - [+] tidalReturnCode — Tidal's own return address, and nothing else > finds nothing on the sign-in page, or on a return address without a code
  - [+] clipboardReadAllowed — Chromium, over https, until refused > says yes before the user is asked, and once allowed
  - [+] clipboardReadAllowed — Chromium, over https, until refused > says no once the user has refused, so the prompt never comes back
  - [+] clipboardReadAllowed — Chromium, over https, until refused > says no where the permission does not exist — Firefox, Safari
  - [+] clipboardReadAllowed — Chromium, over https, until refused > says no over plain http, without asking anything
  - [+] clipboardReadAllowed — Chromium, over https, until refused > says no without the clipboard or the permissions API
  - [+] AgTidalConnection sign-in step > completes the login from the paste alone
  - [+] AgTidalConnection sign-in step > replaces what the field held instead of gluing the paste to it
  - [+] AgTidalConnection sign-in step > says why nothing happens when the paste has no code, and sends nothing
  - [+] AgTidalConnection sign-in step > lets the browser insert when the paste carries no text, then reads the field
  - [+] AgTidalConnection sign-in step > never submits while typing, even once the address is whole
  - [+] AgTidalConnection sign-in step > takes a chunk inserted in one go for a paste — a drop, a keyboard suggestion
  - [+] AgTidalConnection sign-in step > sends whatever the field holds on Enter, and nothing on other keys
  - [+] AgTidalConnection sign-in step > lets the Enter that ends a composition only end it
  - [+] AgTidalConnection sign-in step > sends one request at a time
  - [+] AgTidalConnection sign-in step > sends nothing while a new sign-in is starting — the address belongs to the old one
  - [+] AgTidalConnection sign-in step > keeps waiting and points to Reopen when the core refuses
  - [+] AgTidalConnection sign-in step > says the same when the core answers without connecting
  - [+] AgTidalConnection sign-in step > asks to retry, not to reopen, when the box does not answer
  - [+] AgTidalConnection — back in the app, the copied address is picked up > completes the login with nothing to paste
  - [+] AgTidalConnection — back in the app, the copied address is picked up > leaves anything else alone, without a word
  - [+] AgTidalConnection — back in the app, the copied address is picked up > never takes a password, or another site's address, from the clipboard
  - [+] AgTidalConnection — back in the app, the copied address is picked up > reads nothing unless the card waits for Tidal
  - [+] AgTidalConnection — back in the app, the copied address is picked up > reads nothing once the account is connected some other way
  - [+] AgTidalConnection — back in the app, the copied address is picked up > stops waiting when a refresh finds the account connected
  - [+] AgTidalConnection — back in the app, the copied address is picked up > reads nothing until the page has the focus — Chromium refuses a read without it
  - [+] AgTidalConnection — back in the app, the copied address is picked up > reads nothing while a paste is being sent, or a new sign-in starts
  - [+] AgTidalConnection — back in the app, the copied address is picked up > never sends a code twice on its own — a refused code stays refused
  - [+] AgTidalConnection — back in the app, the copied address is picked up > does not resend a code the user pasted, but takes a new one
  - [+] AgTidalConnection — back in the app, the copied address is picked up > does not resend after a reload a code refused before it, and keeps no code
  - [+] AgTidalConnection — back in the app, the copied address is picked up > sends again, on the next return, a code that never reached the box
  - [+] AgTidalConnection — back in the app, the copied address is picked up > turns the hint back to the paste when the user refuses the prompt
  - [+] AgTidalConnection — back in the app, the copied address is picked up > reads nothing where the browser does not offer it — the hint asks for a paste
  - [+] AgTidalConnection — back in the app, the copied address is picked up > listens from connection to removal, on focus and on visibility
  - [+] AgTidalConnection — Reopen Tidal page > is at hand while the card waits, and starts the sign-in afresh
  - [+] AgTidalConnection — Reopen Tidal page > waits while an address is being sent, and shows it
  - [+] AgTidalConnection — Reopen Tidal page > cuts the Tidal tab's handle on the app, so Tidal's page cannot send it elsewhere
  - [+] AgTidalConnection — Reopen Tidal page > still waits for Tidal when the handle cannot be cut
  - [+] AgTidalConnection — Reopen Tidal page > offers the page as a link when the browser refuses to open it
  - [+] AgTidalConnection — Reopen Tidal page > stops saying the page did not open once the link has opened it
  - [+] AgTidalConnection — Reopen Tidal page > drops the link once a page did open
  - [+] AgTidalConnection — Reopen Tidal page > starts one sign-in at a time
  - [+] AgTidalConnection — Reopen Tidal page > keeps the card waiting, and a new try possible, when the start fails
  - [+] AgTidalConnection — Reopen Tidal page > tells the hint whether the browser will pick the address up
  - [+] AgTidalConnection waiting card > has no Finish button: the connection completes on its own
  - [+] AgTidalConnection waiting card > says it is connecting while the request runs
  - [+] AgTidalConnection.reload — Manage shown again > reads the connection again, without the Loading… placeholder
  - [+] AgTidalConnection.reload — Manage shown again > keeps a sign-in under way, and the address pasted with it
  - [+] AgTidalConnection.reload — Manage shown again > ends the wait when the account turns out connected, and tells the page
  - [+] AgTidalConnection.reload — Manage shown again > tells the page nothing while it is still waiting

**js/components/molecules/ag-toast-notification.test.js**

  - [+] the close button > is a real button, named for a screen reader (0.05s)
  - [+] the close button > closes the toast once, and takes it off the page after its animation (0.01s)
  - [+] the time a toast stays > — success — leaves after its duration
  - [+] the time a toast stays > — info — leaves after its duration
  - [+] the time a toast stays > — error — stays until it is closed, whatever duration it was given
  - [+] the time a toast stays > — warning — stays until it is closed, whatever duration it was given
  - [+] the time a toast stays > — an info of duration 0, an operation in progress — stays until it is updated or closed
  - [+] a pointer, a finger or the focus on the toast > holds it past its time, and leaving gives it its full time again
  - [+] a pointer, a finger or the focus on the toast > holds it while the focus is inside, moving within it included
  - [+] a pointer, a finger or the focus on the toast > stays while the focus is in it, a pointer passing over it and leaving
  - [+] a pointer, a finger or the focus on the toast > stays while a pointer rests on it, the focus leaving
  - [+] setMessage — an operation's result in place of its notice > keeps the same toast and shows the new words and type
  - [+] setMessage — an operation's result in place of its notice > gives the result its own time: a success leaves, an error stays
  - [+] setMessage — an operation's result in place of its notice > keeps its own duration when the update names none
  - [+] the words of a toast > are written once: no hidden copy for screen readers, no live region of its own (0.01s)
  - [+] the words of a toast > are said with their type, for what the colour and the icon show
  - [+] the words of a toast > show an error with a circled X, not the bare X of the close button
  - [+] the stylesheet > starts the toasts of a computer below the tab bar, or the title bar beside a column of tabs
  - [+] the stylesheet > starts the toasts of a phone below the top bar and its notch, the offline banner and a tab bar
  - [+] the stylesheet > gives the X a finger's 44px, as the app's touch size, and keeps its drawing
  - [+] the stylesheet > gives a phone's toast the whole width between even margins
  - [+] the stylesheet > draws the card with the page's hairline, the type on its left edge and its icon
  - [+] the stylesheet > leaves the toasts no colours of their own in the themes — Minimal's information is its black

**js/components/molecules/ag-update-banner.test.js**

  - [+] ag-update-banner — isUpdateAvailable > is false for null / undefined / empty
  - [+] ag-update-banner — isUpdateAvailable > is false when available is false
  - [+] ag-update-banner — isUpdateAvailable > is false when available but latest is missing
  - [+] ag-update-banner — isUpdateAvailable > is true when available with a latest version
  - [+] ag-update-banner — updatePhaseLabel > maps known phases to human labels
  - [+] ag-update-banner — updatePhaseLabel > falls back to a generic label for unknown/empty phases
  - [+] ag-update-banner — updateFailureText > follows the label with the reason the box gave
  - [+] ag-update-banner — updateFailureText > is the label alone when the box gave no reason
  - [+] ag-update-banner — mounted > puts the offered version raw in the confirm question (0.09s)
  - [+] ag-update-banner — mounted > the Admin-tab badge (update-badge event) > says an update is available (0.02s)
  - [+] ag-update-banner — mounted > the Admin-tab badge (update-badge event) > clears when there is none
  - [+] ag-update-banner — mounted > the Admin-tab badge (update-badge event) > flags a mandatory update (0.01s)
  - [+] ag-update-banner — mounted > the Admin-tab badge (update-badge event) > says none when available but latest is missing
  - [+] ag-update-banner — mounted > the progress polling > keeps polling while the update is starting (0.02s)
  - [+] ag-update-banner — mounted > the progress polling > keeps polling while the update is downloading (0.02s)
  - [+] ag-update-banner — mounted > the progress polling > keeps polling while the update is installing (0.02s)
  - [+] ag-update-banner — mounted > the progress polling > keeps polling while the update is verifying (0.04s)
  - [+] ag-update-banner — mounted > the progress polling > stops at rolled_back and offers the update again (0.03s)
  - [+] ag-update-banner — mounted > the progress polling > stops at failed and offers the update again (0.03s)
  - [+] ag-update-banner — mounted > the progress polling > stops at done and says so before reloading (0.02s)
  - [+] ag-update-banner — mounted > an update that does not go through says why > says nothing before an attempt (0.02s)
  - [+] ag-update-banner — mounted > an update that does not go through says why > leaves the reason under the banner, which still offers the update (0.02s)
  - [+] ag-update-banner — mounted > an update that does not go through says why > sets the brand in the reason as the interface sets it (0.03s)
  - [+] ag-update-banner — mounted > an update that does not go through says why > says only what happened when the box gave no reason (0.03s)
  - [+] ag-update-banner — mounted > an update that does not go through says why > gives the next failure its own words, not the previous reason (0.03s)
  - [+] ag-update-banner — mounted > an update that does not go through says why > does not show the previous reason after an attempt that never ended (0.03s)
  - [+] ag-update-banner — mounted > opened after an attempt > reads back why the last attempt at this version did not go through
  - [+] ag-update-banner — mounted > opened after an attempt > takes "v0.9.65" on offer and "0.9.65" attempted for the same version
  - [+] ag-update-banner — mounted > opened after an attempt > takes "0.9.65" on offer and "v0.9.65-dev" attempted for the same version
  - [+] ag-update-banner — mounted > opened after an attempt > takes "0.9.65" on offer and "0.9.65+build.7" attempted for the same version
  - [+] ag-update-banner — mounted > opened after an attempt > neither asks the box nor shows a reason to a user who is not an admin
  - [+] ag-update-banner — mounted > opened after an attempt > says nothing of an attempt at another version (0.01s)
  - [+] ag-update-banner — mounted > opened after an attempt > says nothing of a release candidate attempted when "1.0.0" is on offer
  - [+] ag-update-banner — mounted > opened after an attempt > says nothing of a release candidate attempted when "1.0.0-rc.2" is on offer
  - [+] ag-update-banner — mounted > opened after an attempt > reads back a failed attempt at the release candidate on offer
  - [+] ag-update-banner — mounted > opened after an attempt > says nothing after {"phase":"done","to":"0.9.65"} (0.01s)
  - [+] ag-update-banner — mounted > opened after an attempt > says nothing after {"phase":"idle"}
  - [+] ag-update-banner — mounted > opened after an attempt > says nothing after null
  - [+] ag-update-banner — mounted > opened after an attempt > does not ask when no update is on offer
  - [+] ag-update-banner — mounted > opened after an attempt > writes nothing once unmounted while the offer is on its way
  - [+] ag-update-banner — mounted > opened after an attempt > writes no reason once unmounted while the last attempt is read
  - [+] ag-update-banner — mounted > opened after an attempt > is not hurt by a box that cannot answer

**js/components/molecules/ag-upnp-item.test.js**

  - [+] upnpFallback — the kind of entry named to the cover > names a track a track
  - [+] upnpFallback — the kind of entry named to the cover > names an album an album, so a coverless one gets the note and not the folder
  - [+] upnpFallback — the kind of entry named to the cover > keeps a photo album a folder: it holds no music
  - [+] upnpFallback — the kind of entry named to the cover > names a playlist a playlist
  - [+] upnpFallback — the kind of entry named to the cover > keeps the folder for what is opened rather than played
  - [+] upnpFallback — the kind of entry named to the cover > keeps the folder for a container whose class the server left out
  - [+] upnpFallback — the kind of entry named to the cover > goes by the hint first: an entry that is not a container is a track
  - [+] ag-upnp-item — a row on screen > draws the music note behind a track sent without artwork (0.06s)
  - [+] ag-upnp-item — a row on screen > draws the music note behind an album sent without artwork
  - [+] ag-upnp-item — a row on screen > offers Play, then Add to queue drawn as the library's "+" (0.02s)
  - [+] isPlayableContainer — what plays whole from its row > is an album or a playlist of the server
  - [+] isPlayableContainer — what plays whole from its row > is never a folder, an artist, a genre, a photo album, nor a track
  - [+] ag-upnp-item — an album or a playlist of the server > carries Play and "+" instead of the chevron
  - [+] ag-upnp-item — an album or a playlist of the server > plays or queues it whole from those buttons
  - [+] ag-upnp-item — an album or a playlist of the server > still opens on a tap of the row, to pick a track in it
  - [+] ag-upnp-item — an album or a playlist of the server > gives the same buttons to a playlist of the server
  - [+] ag-upnp-item — an album or a playlist of the server > leaves a folder with its chevron alone: it opens, it does not play
  - [+] ag-upnp-item — the space between Play and "+" > puts the other library rows' gap between the buttons of a row

**js/components/molecules/ag-upnp-renderer-card.test.js**

  - [+] AgUpnpRendererCard._activeId > returns null when no renderer is active
  - [+] AgUpnpRendererCard._activeId > returns the UDN of the active renderer
  - [+] AgUpnpRendererCard._activeId > returns null when _known is empty
  - [+] AgUpnpRendererCard._onStatusEvent() > updates _status from SSE event
  - [+] AgUpnpRendererCard._onStatusEvent() > does not update _volume when volume is null in event
  - [+] AgUpnpRendererCard._onStatusEvent() > ignores null payload
  - [+] AgUpnpRendererCard._onStatusEvent() > syncs reachable in _known list
  - [+] AgUpnpRendererCard._onStatusEvent() > clears active flag in _known when connected=false
  - [+] AgUpnpRendererCard._onStatusEvent() > does not change other renderers reachable when connected=false
  - [+] AgUpnpRendererCard._onStatusEvent() > clears active on all other renderers when connected=true (prevents double-active)
  - [+] AgUpnpRendererCard — the box is not one of its rows > lists the renderers, and no MPD output
  - [+] AgUpnpRendererCard — the Outputs tab chooses, Manage finds and forgets > in the Outputs tab: no search and nothing to swipe; a tap on a renderer plays there
  - [+] AgUpnpRendererCard — the Outputs tab chooses, Manage finds and forgets > in the Outputs tab: a renderer being switched to takes no second tap
  - [+] AgUpnpRendererCard — the Outputs tab chooses, Manage finds and forgets > in Manage: the search, and the renderers swiped away; a tap on one sends nothing there
  - [+] AgUpnpRendererCard — Disconnect > deselects the renderer through its own route, and enables no output of the box
  - [+] AgUpnpRendererCard — Disconnect > is what the selected renderer's Disconnect button calls
  - [+] AgUpnpRendererCard._renderRendererRow() > shows renderer name
  - [+] AgUpnpRendererCard._renderRendererRow() > says Playing, or Paused, while the selected renderer plays or is paused
  - [+] AgUpnpRendererCard._renderRendererRow() > says nothing of the selected renderer at rest: its frame says it is chosen
  - [+] AgUpnpRendererCard._renderRendererRow() > says Unreachable of the selected renderer the box no longer joins, in steady orange
  - [+] AgUpnpRendererCard._renderRendererRow() > says nothing of a renderer not selected
  - [+] AgUpnpRendererCard._renderRendererRow() > says nothing of whether a renderer not selected is on: the box does not know
  - [+] AgUpnpRendererCard._renderRendererRow() > shows Disconnect button when active
  - [+] AgUpnpRendererCard._renderRendererRow() > does not show Disconnect button when idle
  - [+] AgUpnpRendererCard._renderRendererRow() > shows volume popover when active and volume available
  - [+] AgUpnpRendererCard._renderRendererRow() > does not show volume popover when volume is null
  - [+] AgUpnpRendererCard._renderRendererRow() > shows Switching label while switching
  - [+] AgUpnpRendererCard._renderRendererRow() > no longer writes its transport under the name: the word says it
  - [+] AgUpnpRendererCard._renderRendererRow() > says "UPnP" and its address under its name, selected or not, as the other speakers do
  - [+] AgUpnpRendererCard._renderRendererRow() > says "UPnP" alone when the core holds no address for it
  - [+] AgUpnpRendererCard._renderScanSection() > shows Scan renderers button when not scanning
  - [+] AgUpnpRendererCard._renderScanSection() > shows Scanning… while scanning
  - [+] AgUpnpRendererCard._renderScanSection() > shows discovered renderers not in known list
  - [+] AgUpnpRendererCard._renderScanSection() > says of one found what it says of one known: "UPnP" and its address, not its maker and model
  - [+] AgUpnpRendererCard._renderScanSection() > filters out renderers already in known list
  - [+] AgUpnpRendererCard._renderScanSection() > shows "No new renderer found" when all discovered are already known
  - [+] AgUpnpRendererCard._renderScanSection() > shows "No UPnP renderer found" when known list is empty and nothing discovered
  - [+] AgUpnpRendererCard._renderScanSection() > shows nothing when discovered is null (before first scan)
  - [+] AgUpnpRendererCard._renderScanSection() > says that the search failed, not that no renderer was found
  - [+] AgUpnpRendererCard._renderScanSection() > renders a co-located (is_local) renderer as a non-selectable info row
  - [+] AgUpnpRendererCard._renderScanSection() > says what the box's own renderer is even when the search brought no address for it
  - [+] AgUpnpRendererCard._renderScanSection() > still offers remote renderers as selectable alongside a local one
  - [+] AgUpnpRendererCard — a swiped renderer is removed only once confirmed > asks by the name the row shows, under the section the screen names
  - [+] AgUpnpRendererCard — a swiped renderer is removed only once confirmed > keeps the renderer when the user cancels
  - [+] AgUpnpRendererCard — a swiped renderer is removed only once confirmed > removes it once confirmed, and only it
  - [+] AgUpnpRendererCard — a swiped renderer is removed only once confirmed > finishes only once the removal has
  - [+] AgUpnpRendererCard — a swiped renderer is removed only once confirmed > asks nothing for a renderer no longer listed
  - [+] AgUpnpRendererCard — a swiped renderer is removed only once confirmed > wires the swipe to the question, not straight to the removal
  - [+] AgUpnpRendererCard selected > a known renderer: the change announced, the tracks that did not follow told
  - [+] AgUpnpRendererCard selected > one the search found: the change announced, the tracks that did not follow told
  - [+] AgUpnpRendererCard selection refused > a known renderer: the core's reason shown, nothing announced
  - [+] AgUpnpRendererCard selection refused > a renderer the search found: the same

**js/components/molecules/ag-upnp-servers-card.test.js**

  - [+] AgUpnpServersCard._load > lists the servers the box knows
  - [+] AgUpnpServersCard._load > keeps what is shown when the read fails
  - [+] AgUpnpServersCard.reload — Manage shown again > reads the servers again, and keeps what the last search said
  - [+] AgUpnpServersCard.reload — Manage shown again > tells the page when the list changed meanwhile: Sources lists the servers
  - [+] AgUpnpServersCard.reload — Manage shown again > tells it when a server answers at another address: Sources would keep the old one
  - [+] AgUpnpServersCard.reload — Manage shown again > tells it when a server has another name: Sources would keep the old one
  - [+] AgUpnpServersCard.reload — Manage shown again > tells it nothing when the list is the same, in another order too
  - [+] AgUpnpServersCard._scan > sends the address typed with the search, as the core reads it
  - [+] AgUpnpServersCard._scan > sends no address when none is typed
  - [+] AgUpnpServersCard._scan > reads back what the core kept, and tells the page when that moved
  - [+] AgUpnpServersCard._scan > says when it found nothing new, and tells the page nothing when nothing moved
  - [+] AgUpnpServersCard._scan > tells the page when a server it knew has moved, though none is new
  - [+] AgUpnpServersCard._scan > says when it found nothing at all
  - [+] AgUpnpServersCard._scan > says that the search failed, not that nothing was found, and lets the button go (0.01s)
  - [+] AgUpnpServersCard._scan > forgets the failure at the next search
  - [+] AgUpnpServersCard._scan > runs one search at a time
  - [+] a swiped UPnP server is removed only once confirmed > asks by the name the row shows, under the list the screen names
  - [+] a swiped UPnP server is removed only once confirmed > keeps the server when the user cancels
  - [+] a swiped UPnP server is removed only once confirmed > removes it once confirmed, and only it
  - [+] a swiped UPnP server is removed only once confirmed > finishes only once the removal has, then tells the page
  - [+] a swiped UPnP server is removed only once confirmed > reads the list back when the core refused, and tells the page nothing
  - [+] a swiped UPnP server is removed only once confirmed > names a server that announced no name by its id, so the question still says which
  - [+] a swiped UPnP server is removed only once confirmed > asks nothing for a server no longer listed
  - [+] a swiped UPnP server is removed only once confirmed > wires the swipe to the question, not straight to the removal
  - [+] AgUpnpServersCard render > says it is loading until the first read ends
  - [+] AgUpnpServersCard render > lists each server by its name and the host it answers on, to be swiped away
  - [+] AgUpnpServersCard render > offers the search, with a field for an address the network search does not reach
  - [+] AgUpnpServersCard render > keeps the button from a second search while one runs

**js/components/molecules/ag-user-card.test.js**

  - [+] the status badge > the system account: locked = true
  - [+] the status badge > your own card: locked = true
  - [+] the status badge > someone else: locked = false

**js/components/molecules/ag-validation-results.test.js**

  - [+] the counts of ag-validation-results > are an error tag and a warning tag (0.06s)
  - [+] the counts of ag-validation-results > sit on the card's ground, not on a second tint over their header's

**js/components/molecules/ag-version-skew-banner.test.js**

  - [+] ag-version-skew-banner — versionsMatch > matches on identical major.minor (patch/pre-release differences ignored)
  - [+] ag-version-skew-banner — versionsMatch > flags a minor-level difference (0.x treats minor as breaking)
  - [+] ag-version-skew-banner — versionsMatch > flags a major-level difference
  - [+] ag-version-skew-banner — versionsMatch > treats unknown versions as compatible (no false warning)

**js/components/molecules/ag-volume-popover.test.js**

  - [+] ag-volume-popover live-value release > shows the dragged value while the hold lasts (0.13s)
  - [+] ag-volume-popover live-value release > falls back to the prop after the hold — a refused volume snaps back (0.01s)
  - [+] ag-volume-popover live-value release > is invisible when the change was confirmed before the release
  - [+] ag-volume-popover live-value release > rearms on every interaction — no snap-back mid-drag
  - [+] ag-volume-popover live-value release > step buttons hold and release the same way
  - [+] ag-volume-popover live-value release > closing releases immediately and cancels the timer
  - [+] ag-volume-popover volume-change damping > sends the first value of a drag at once
  - [+] ag-volume-popover volume-change damping > sends one value per interval while the slider moves — the latest (0.02s)
  - [+] ag-volume-popover volume-change damping > lifting the finger sends the value it stops on at once, and nothing after (0.02s)
  - [+] ag-volume-popover volume-change damping > a touch ending inside the popover is seen, though the popover stops touch events
  - [+] ag-volume-popover volume-change damping > a touch the browser takes back sends the value reached
  - [+] ag-volume-popover volume-change damping > a touch cancelled sends the value reached
  - [+] ag-volume-popover volume-change damping > a tap on the track sends its value once
  - [+] ag-volume-popover volume-change damping > a drag down to 0 ends on 0 (0.01s)
  - [+] ag-volume-popover volume-change damping > the keyboard sends each step at once, as before
  - [+] ag-volume-popover volume-change damping > a pointer pressed without a release leaves nothing held — a right click
  - [+] ag-volume-popover volume-change damping > step buttons send each tap at once
  - [+] ag-volume-popover volume-change damping > nothing is sent once a gesture has ended — it could reach another source
  - [+] ag-volume-popover volume-change damping > closing the popover mid-drag sends the value reached at once
  - [+] ag-volume-popover volume-change damping > listens on the window only while open
  - [+] ag-volume-popover volume-change damping > a value still waiting when the popover goes away is dropped, not sent later

**js/components/molecules/ag-vu-meter.test.js**

  - [+] the needle's law > rests at silence and reads 0 VU at the reference
  - [+] the needle's law > sweeps 90 degrees from rest to +3 VU, and pins a little past it
  - [+] the needle's law > reaches 99 % of a step in about 300 ms, without overshoot
  - [+] the needle's law > takes a long pause between frames as 50 ms
  - [+] ag-vu-meter > draws a left and a right dial (0.07s)
  - [+] ag-vu-meter > says its layout to the stylesheet (0.01s)
  - [+] ag-vu-meter > says when its dials must fit the box it is given (0.03s)
  - [+] ag-vu-meter > hands the stylesheet its drawing's proportions, from the drawing itself (0.03s)
  - [+] ag-vu-meter > follows the stream while it is in the page, and leaves it when it goes (0.01s)
  - [+] ag-vu-meter > leaves the stream while the page is hidden: the box turns the copy off (0.01s)
  - [+] ag-vu-meter > fed by hand, follows nothing (0.01s)
  - [+] ag-vu-meter > turns its needles with the levels, without rendering (0.02s)
  - [+] ag-vu-meter > turns its needles without looking for them in the page at each frame (0.01s)
  - [+] ag-vu-meter > draws nothing through digital silence once its needles rest (0.01s)
  - [+] ag-vu-meter > lets its needles fall when the levels stop, then asks for no more frames (0.02s)
  - [+] ag-vu-meter > lights its peak lamp when a level goes into the red (0.01s)
  - [+] ag-vu-meter > says why when the box cannot measure (0.02s)
  - [+] ag-vu-meter — the dials' layout > gives a dial no flex basis of its own: stacked, it takes its drawing's height
  - [+] ag-vu-meter — the dials' layout > shares the width between the dials side by side
  - [+] ag-vu-meter — the dials' layout > fitted, sizes each dial by the box's height as well as its width
  - [+] ag-vu-meter — the dials' layout > fitted, subtracts the very gap its own rule sets
  - [+] ag-vu-meter — the dials' layout > stacks the showcase's dials in portrait, at their full height

**js/components/molecules/ag-web-password-field.test.js**

  - [+] ag-web-password-field > shows the password in clear and says where to sign in, as whom (0.04s)
  - [+] ag-web-password-field > hands each keystroke to its host
  - [+] ag-web-password-field > says what is wrong with an unusable password
  - [+] ag-web-password-field > never gives two fields the same id
  - [+] ag-web-password-field > shows nothing without credentials
  - [+] generateWebPassword > draws sixteen letters and digits
  - [+] generateWebPassword > draws a different one each time
  - [+] webPasswordProblem > refuses "short"
  - [+] webPasswordProblem > refuses "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
  - [+] webPasswordProblem > refuses "has a space"
  - [+] webPasswordProblem > refuses "accentué12"
  - [+] webPasswordProblem > refuses "-sneaky123"
  - [+] webPasswordProblem > accepts "xxxxxxxx"
  - [+] webPasswordProblem > accepts "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
  - [+] webPasswordProblem > accepts "a!b#c$d%e&f*g"

**js/components/molecules/hqplayer-card.test.js**

  - [+] HqplayerCard — each card follows the other > reads the connection on mount, and again when the other card changed it
  - [+] HqplayerCard — each card follows the other > does not read it again for its own change: it already shows it
  - [+] HqplayerCard — each card follows the other > stops listening when it goes
  - [+] HqplayerCard — each card follows the other > announces a change to the other card, naming itself, and to the page
  - [+] HqplayerCard._loadConnection — what the card did show > hands the card the instance it showed before the read
  - [+] HqplayerCard._loadConnection — what the card did show > names no instance before any was read
  - [+] HqplayerCard._loadConnection — what the card did show > does nothing more by default once it is read
  - [+] HqplayerCard.reload — a view shown again > reads the connection again, without the Loading… placeholder, and the card adopts it
  - [+] HqplayerCard.reload — a view shown again > tells of another HQPlayer as of one chosen here: the other card, and the page
  - [+] HqplayerCard.reload — a view shown again > tells nothing when it is the same one
  - [+] HqplayerCard — the core switching this box's own HQPlayer > is waited for once a second, by requests that are not sent twice
  - [+] HqplayerCard — the core switching this box's own HQPlayer > is waited for through a network that is not back yet
  - [+] HqplayerCard — the core switching this box's own HQPlayer > is not waited for more than a minute: a core that does not answer any more (0.01s)
  - [+] HqplayerCard — the core switching this box's own HQPlayer > is not waited for more than a minute: one that never ends
  - [+] HqplayerCard — the core switching this box's own HQPlayer > is waited for no longer once the card is gone
  - [+] HqplayerCard — the core switching this box's own HQPlayer > is followed when another device asked for it: the card reads how it ended
  - [+] HqplayerCard — the core switching this box's own HQPlayer > is followed again when a second one began as the first ended
  - [+] HqplayerCard — the core switching this box's own HQPlayer > is not asked about for ever once the box is off (0.01s)
  - [+] HqplayerCard — the core switching this box's own HQPlayer > is left alone by a card gone from the page, and followed again when it is back
  - [+] HqplayerCard — the core switching this box's own HQPlayer > asks nothing when there is none to follow, and follows it once
  - [+] HqplayerCard — the core switching this box's own HQPlayer > done though its answer was lost: shown so, and nothing said (0.02s)
  - [+] HqplayerCard — the core switching this box's own HQPlayer > never got, the box answering again: says it is unchanged, and to try again
  - [+] HqplayerCard — the core switching this box's own HQPlayer > with no word of the box since: does not say it is unchanged (0.01s)
  - [+] HqplayerCard — the core switching this box's own HQPlayer > answered for by the relay, the core gone on: waited for as well
  - [+] HqplayerCard — the core switching this box's own HQPlayer > refused in the core's words: they are shown at once
  - [+] HqplayerCard — the core switching this box's own HQPlayer > refused by a core that broke on it: no number is shown at once
  - [+] HqplayerCard — the core switching this box's own HQPlayer > is not waited for when the HQPlayer is one on the network

**js/components/molecules/manage-link.test.js**

  - [+] openManage > asks the page for Manage on a section, from where the request starts
  - [+] openManage > asks for the top of the screen when no section is named
  - [+] openManage > is named as the page listens for it
  - [+] manageLink > says what is missing, then where it is done
  - [+] manageLink > is a real button, its icon hidden from a screen reader
  - [+] manageLink > opens Manage on its section when pressed

**js/components/molecules/network-speaker-rows.test.js**

  - [+] speakerRowState > { active: true, reachable: true, transportState: 'PLAYING' } reads as { state: 'up', label: 'Playing' }
  - [+] speakerRowState > { active: true, reachable: true, transportState: 'PAUSED_PLAYBACK' } reads as { state: 'down', label: 'Paused' }
  - [+] speakerRowState > { active: true, reachable: true, transportState: 'TRANSITIONING' } reads as { state: 'up', label: 'Playing' }
  - [+] speakerRowState > { active: true, reachable: true, transportState: 'STOPPED' } reads as { state: '', label: '' }
  - [+] speakerRowState > { active: true, reachable: true, transportState: 'NO_MEDIA_PRESENT' } reads as { state: '', label: '' }
  - [+] speakerRowState > { active: true, reachable: true, transportState: null } reads as { state: '', label: '' }
  - [+] speakerRowState > { active: true, reachable: false, transportState: 'PLAYING' } reads as { state: 'warning', label: 'Unreachable' }
  - [+] speakerRowState > { active: false, reachable: true, transportState: null } reads as { state: '', label: '' }
  - [+] speakerRowState > { active: false, reachable: false, transportState: 'PLAYING' } reads as { state: '', label: '' }
  - [+] speakerLine > says what the speaker is, then its address
  - [+] speakerLine > puts what a card adds between the two
  - [+] speakerLine > holds each dot to the part before it, so a line that wraps never starts with one
  - [+] speakerLine > leaves out a part it does not have, with its separator: [ 'Google Cast', '' ]
  - [+] speakerLine > leaves out a part it does not have, with its separator: [ 'Google Cast', undefined ]
  - [+] speakerLine > leaves out a part it does not have, with its separator: [ 'AirPlay', '', '192.0.2.88' ]
  - [+] speakerLine > leaves out a part it does not have, with its separator: [ 'AirPlay', 'not supported', null ]
  - [+] the rows > a header names the speaker, or says it is switching
  - [+] the rows > a header has the line under the name only when there is something to say
  - [+] the rows > a header has a status only when there is a word to say
  - [+] the rows > a speaker a search found carries no word: the list is the result of the search
  - [+] the rows > the volume shows only for a reachable speaker that has one
  - [+] the rows > Disconnect does not reach the card under it
  - [+] the rows > the selected speaker in Manage is shown, and offers nothing: Disconnect is the Outputs tab's
  - [+] the rows > a known speaker in the Outputs tab is a row a tap selects, with nothing to swipe
  - [+] the rows > a speaker being switched to takes no second tap
  - [+] the rows > a known speaker in Manage is swiped away, and a tap sends nothing there
  - [+] the rows > the end of a swipe is not taken for a tap
  - [+] the rows > the search button says what it searches, or that it is searching
  - [+] the rows > a search that lists no speaker leaves one line
  - [+] announceOutputChange > dispatches the event both cards listen to

**js/components/molecules/upnp-server-rows.test.js**

  - [+] upnpServerHeader > names the server, and the host it answers on
  - [+] upnpServerHeader > shows MinimServer's mark, and two letters for any other server
  - [+] upnpServerHeader > names a server that announced no name by its id
  - [+] upnpServerHeader > ends on what the screen says of it, and on nothing by default

**js/components/organisms/ag-admin-page.test.js**

  - [+] ag-admin-page — no connected-users counter > loads the users without emitting "users-stats"
  - [+] ag-admin-page — no connected-users counter > leaves activeUsers an array when the viewer is not an admin
  - [+] ag-admin-page — no connected-users counter > applies an active_users SSE update without emitting "users-stats"
  - [+] deleting a user — the question > is a template, with the user name as a value Lit shows as text

**js/components/organisms/ag-audio-pipeline-events.test.js**

  - [+] a player that plays > is a service the core reports playing
  - [+] a player that plays > is not a paused service still holding the sound card
  - [+] a player that plays > is not a stopped service
  - [+] a player that plays > is, for a service that reports no state, one the core marks active
  - [+] a player that plays > is never a device, even one the sound flows through
  - [+] a player that plays > is not a node that is not there
  - [+] the lines a change records > none for devices that appear — the twelve fake playbacks
  - [+] the lines a change records > a start, then the track, when a player starts on a new track
  - [+] the lines a change records > only the start when a player resumes the same track
  - [+] the lines a change records > a stop when a player pauses
  - [+] the lines a change records > only the track when a playing player moves on
  - [+] the lines a change records > nothing when the track changes on a paused player
  - [+] the lines a change records > an unknown artist as such
  - [+] the lines a change records > a stop when a playing player leaves the pipeline, nothing when an idle one does
  - [+] the lines a change records > nothing when the same pipeline comes again
  - [+] the lines a change records > nothing when either side carries no node list
  - [+] the lines a change records > nothing when a paused player does not answer once, then answers again
  - [+] the lines a change records > nothing either when a playing one does
  - [+] the lines a change records > a start for a player that appears playing, its report or not
  - [+] the lines a change records > still a start and a stop for a player that never reports — the NAA
  - [+] the diagram records > nothing on its first pipeline, its own reading having failed (0.01s)
  - [+] the diagram records > the changes after that first pipeline
  - [+] the diagram records > nothing for its own first reading, and the changes from it
  - [+] the diagram records > nothing for an older pipeline — the offline replay of a saved one — and keeps the newer
  - [+] the diagram records > keeps a live update that arrived while its own reading was on its way, if newer
  - [+] the diagram records > draws the last update of a burst too, once the 500 ms are up

**js/components/organisms/ag-audio-pipeline-render.test.js**

  - [+] the steering pop-up renders > with a service on this port — the branch that threw
  - [+] the steering pop-up renders > with a service on another port
  - [+] the steering pop-up renders > while a service is being steered
  - [+] the steering pop-up renders > with no service at all
  - [+] the steering pop-up renders > when the node has gone from the pipeline since the pop-up opened
  - [+] the steering pop-up moves a service > back on the box from a speaker: the tracks that did not follow are told
  - [+] the steering pop-up moves a service > refused by the box: the pop-up says why, and nothing else does
  - [+] the steering pop-up moves a service > left while the box answers > closed, it stays closed (0.13s)
  - [+] the steering pop-up moves a service > left while the box answers > opened for another output, it is not touched (0.10s)
  - [+] the steering pop-up moves a service > AirPlay, asked first > says nothing to the core until the answer, then moves it once
  - [+] the steering pop-up moves a service > AirPlay, asked first > declined: nothing is sent, and the pop-up is as it was
  - [+] the steering pop-up moves a service > without a question where it cuts nothing: AirPlay stopped
  - [+] the steering pop-up moves a service > without a question where it cuts nothing: HQPlayer stopped
  - [+] the steering pop-up moves a service > without a question where it cuts nothing: HQPlayer off as the output: its file names no sound card
  - [+] the steering pop-up moves a service > HQPlayer on a sound card no port of the chain stands for is asked first
  - [+] the steering pop-up moves a service > onto the output it is on already > nothing is asked nor sent, and the pop-up says why
  - [+] the steering pop-up moves a service > onto the output it is on already > one that is on another is asked, and sent
  - [+] the steering pop-up moves a service > onto the output it is on already > MPD is sent all the same: it takes the music back from a network speaker
  - [+] the steering pop-up lists the services the core can move > leaves out a service whose output AG cannot change — the NAA
  - [+] the steering pop-up lists the services the core can move > lists every service when the core does not say (an older core)
  - [+] the steering pop-up lists the services the core can move > renders without the NAA
  - [+] the node detail panel renders > for an active node — the branch that threw
  - [+] the node detail panel renders > for an inactive node
  - [+] the node detail panel renders > for a node with no manufacturer or model
  - [+] the node detail panel renders > writes Roon's track on the server in the player's own words
  - [+] the node detail panel renders > writes the format of what the box's Roon Server plays in another room beside its track
  - [+] the node detail panel renders > writes a resolution as the signal path does, its decimal kept
  - [+] a network connection's figures, at the click > are read again over Wi-Fi: the core sends no pipeline for a rate that fell (0.05s)
  - [+] a network connection's figures, at the click > are read again for the device's panel too, as it opens and not as it closes (0.05s)
  - [+] a network connection's figures, at the click > are those held for a wired one: the core sends the pipeline when its speed changes
  - [+] a network connection's figures, at the click > stay as clicked when the connection has gone since (0.05s)
  - [+] a network connection's figures, at the click > stay as they were when the core cannot be read (0.05s)
  - [+] the window that moves a service can be read in every theme > takes every one of its colours from the theme
  - [+] the window that moves a service can be read in every theme > and the dot of a service, but for the colour of its own that the core gives it
  - [+] the window that moves a service can be read in every theme > says how it went in the app's own colours: success
  - [+] the window that moves a service can be read in every theme > says how it went in the app's own colours: error
  - [+] the press on a touch screen reaches the diagram's buttons > carries css/components/press.css as is
  - [+] the small buttons' box reaches the diagram's buttons > carries css/components/compact-box.css as is, before its own rules, so its corners win
  - [+] an output outside your chain in the diagram: a network speaker, a Roon zone > is told apart by the mark the core puts on it
  - [+] an output outside your chain in the diagram: a network speaker, a Roon zone > sits under the converters, apart from the chain you described (network_speaker)
  - [+] an output outside your chain in the diagram: a network speaker, a Roon zone > sits under the converters, apart from the chain you described (roon_zone)
  - [+] an output outside your chain in the diagram: a network speaker, a Roon zone > leaves room for both: Roon in another room, a speaker chosen for the queue

**js/components/organisms/ag-audio-software-logs.test.js**

  - [+] live log events > advances the cursor so a later catch-up cannot duplicate the line
  - [+] live log events > ignores lines from a package the modal is not showing
  - [+] opening the modal > does not fetch the log before the operation has started
  - [+] catch-up after missed events > asks only for what is missing and appends it in order
  - [+] catch-up after missed events > recovers the closing burst when the stream comes back (0.05s)
  - [+] catch-up after missed events > does nothing while the stream is still down
  - [+] catch-up after missed events > skips the request when no operation is being watched
  - [+] catch-up after missed events > skips the request when the modal is closed
  - [+] catch-up after missed events > leaves the modal usable when the catch-up request fails
  - [+] catch-up after missed events > does not duplicate lines when two catch-ups overlap
  - [+] catch-up after missed events > never moves the cursor backwards when a live line overtook the fetch
  - [+] catch-up after missed events > leaves the cursor alone when the server has nothing new

**js/components/organisms/ag-audio-software-page.animations.test.js**

  - [+] the audio software page and the Animations switch > redraws when animations are switched (0.05s)
  - [+] the audio software page and the Animations switch > no longer listens once removed

**js/components/organisms/ag-audio-software-page.cards.test.js**

  - [+] the restart badge a card is handed > is the one the core gives with the package (0.06s)
  - [+] the restart badge a card is handed > is none when the core gives none (0.02s)

**js/components/organisms/ag-audio-software-page.dialog.test.js**

  - [+] the install dialog of the audio software page > lives on <body>, outside the content area (0.06s)
  - [+] the install dialog of the audio software page > opens on the package whose install was asked for
  - [+] the install dialog of the audio software page > is told what a REPAIR interrupts: the install of a package still there
  - [+] the install dialog of the audio software page > closes when the dialog is dismissed
  - [+] the install dialog of the audio software page > installs what the dialog confirmed, with the terms accepted
  - [+] the install dialog of the audio software page > takes the dialog away with the page
  - [+] the install dialog of the audio software page > never leaves two dialogs behind when the page is put back
  - [+] the uninstall dialog of the audio software page > lives on <body>, outside the content area
  - [+] the uninstall dialog of the audio software page > opens on the package, told what the uninstall interrupts
  - [+] the uninstall dialog of the audio software page > uninstalls what the dialog confirmed, deleting the settings when ticked
  - [+] the uninstall dialog of the audio software page > closes when the dialog is dismissed
  - [+] the uninstall dialog of the audio software page > takes the dialog away with the page, and never leaves two (0.02s)

**js/components/organisms/ag-audio-software-page.install.test.js**

  - [+] installing from the dialog > sends the chosen version and the acceptance
  - [+] installing from the dialog > sends the web interface password in the body, never in the URL
  - [+] installing from the dialog > sends an empty body when there is no password to set
  - [+] installing from the dialog > sends no password with any other action
  - [+] installing from the dialog > sends no version when none was chosen
  - [+] installing from the dialog > does not claim acceptance for anything but an install from the dialog
  - [+] installing from the dialog > shows why an install was turned down
  - [+] installing from the dialog > falls back to a generic line when the core gave no reason
  - [+] installing from the dialog > warns, rather than fails, when the package is installed but a step is left
  - [+] installing from the dialog > says the same about an update that left a step
  - [+] installing from the dialog > keeps the plain success when there is no warning
  - [+] installing from the dialog > spells the past tense of each action
  - [+] simulating > says nothing was changed, where it said "Install Successful"
  - [+] simulating > says a simulation failed as a simulation, with the core's reason
  - [+] simulating > keeps the setting it started with, if the switch is flipped meanwhile
  - [+] simulating > says the updates of a batch were simulated, not made
  - [+] simulating > says a simulated uninstall would delete the settings too, when that was ticked
  - [+] the update confirmation > offers to run again the installer of a vendor that publishes no version
  - [+] the update confirmation > names the version an update moves to
  - [+] the update confirmation > says "Switch" for the older version the core proposes
  - [+] the update confirmation > updates once it is confirmed, asking the core nothing before
  - [+] uninstalling from the dialog > opens the dialog instead of uninstalling at once
  - [+] uninstalling from the dialog > asks the core to delete the settings when that was ticked
  - [+] uninstalling from the dialog > keeps the settings by default
  - [+] uninstalling from the dialog > never asks for a deletion with any other action

**js/components/organisms/ag-audio-software-page.logs.test.js**

  - [+] the log window of a simulation > ends on how the simulation went, not on the state the card is given back
  - [+] the log window of a simulation > says so when the steps went through
  - [+] the log window of a simulation > keeps its verdict when the state arrives after the answer
  - [+] the log window of a simulation > ends on a failure when the request itself failed (0.01s)
  - [+] the log window of a simulation > says in its title that it is one
  - [+] the log window of an operation > ends on the state the operation leaves
  - [+] the log window of an operation > is not moved by another package
  - [+] the log window of an operation > names each operation

**js/components/organisms/ag-audio-software-page.results.test.js**

  - [+] the restart badge > is not shown when the core says nothing is owed
  - [+] the restart badge > is not shown after an update whose package restarted its service
  - [+] the restart badge > is not shown on a success the core gave no word on
  - [+] the restart badge > is shown at once where the service still runs the previous version
  - [+] the restart badge > is not shown after a simulation, whatever it found
  - [+] the restart badge > is not shown after an update the box refused
  - [+] the restart badge > is not lit by the state turning "installed"
  - [+] the restart badge > is the core's, whichever device ran the operation
  - [+] the restart badge > goes out when the core describes the package without it
  - [+] the restart badge > is not shown after an uninstall
  - [+] the restart badge > is shown when the restart the core owed failed
  - [+] the packages read again when the tab is shown > while a card shows "Restart required": its service may have restarted since
  - [+] the packages read again when the tab is shown > not otherwise
  - [+] the restart button > restarts the unit, not the package's key in audio-config.json
  - [+] the restart button > asks the core first whether the restart is still owed
  - [+] the restart button > restarts nothing another device already restarted
  - [+] the restart button > restarts when the listing could only be read from before going offline
  - [+] the restart button > says so when the core could not restart the service
  - [+] the restart button > names the package when the core gives no reason
  - [+] the restart button > clears the badge once it worked
  - [+] the badges this browser kept > are dropped once: the core holds them now
  - [+] update all > says an update whose next step was left is incomplete, with what is left
  - [+] update all > says "Updates complete" for updates with nothing left
  - [+] update all > shows the restart badges the core gives with the packages read again
  - [+] setting the web interface password from the card > opens the dialog on the package
  - [+] setting the web interface password from the card > sends the password in the body, never in the URL
  - [+] setting the web interface password from the card > says why it was not set
  - [+] setting the web interface password from the card > shows the restart badge the core gives when the restart after it failed
  - [+] one toast for an operation in progress, which becomes its outcome > turns "Checking for updates" into the number of updates found
  - [+] one toast for an operation in progress, which becomes its outcome > says when every package is at its latest version
  - [+] one toast for an operation in progress, which becomes its outcome > turns it into the reason when the check fails (0.01s)
  - [+] one toast for an operation in progress, which becomes its outcome > turns "Updating packages" into what the run came to
  - [+] one toast for an operation in progress, which becomes its outcome > turns "Refreshing" into the core's answer

**js/components/organisms/ag-audio-software-page.test.js**

  - [+] Bulk-update confirm dialog — vendor text is shown as text > shows a malicious label as text (0.03s)
  - [+] Bulk-update confirm dialog — vendor text is shown as text > shows malicious version strings as text
  - [+] Bulk-update confirm dialog — vendor text is shown as text > lists a normal package as it is named
  - [+] Bulk-update confirm dialog — vendor text is shown as text > counts two packages in the plural — one used to read "1 packages"
  - [+] Single-package confirmation — vendor text is plain text > names the package and its versions as they are, through the real dialog
  - [+] Update of a package that publishes no version > offers a reinstall for a vendor that publishes no version
  - [+] Update of a package that publishes no version > still refuses when a package that should have a version has none
  - [+] Update of a package that publishes no version > keeps the up-to-date shortcut for packages that do publish one
  - [+] Update of a package that publishes no version > goes ahead when the published version differs
  - [+] Playback warning in the confirmation > warns that an update restarts the service
  - [+] Playback warning in the confirmation > warns that an uninstall stops and removes it
  - [+] Playback warning in the confirmation > says nothing when installing something that is not running yet
  - [+] Playback warning in the confirmation > says nothing for a package AG does not start or stop
  - [+] Playback warning in the confirmation > leaves the label raw: the confirmation shows its message as text
  - [+] Playback warning in the confirmation > gives the uninstall dialog plain text, which Lit escapes itself
  - [+] Reading which services AG has configured > does not ask when the session is not an admin
  - [+] Reading which services AG has configured > reads it for an admin, and says nothing when the read fails (3.07s)
  - [+] the INSTALLED filter > keeps what is on the box, a failed update included
  - [+] the INSTALLED filter > shows everything unfiltered

**js/components/organisms/ag-audio-software-page.title.test.js**

  - [+] the actions of the Audio Software title > are buttons, UPDATE ALL included (0.06s)
  - [+] the actions of the Audio Software title > say what they do in a word, the icons included
  - [+] the actions of the Audio Software title > offer no download of the resolved package config (0.02s)
  - [+] the actions of the Audio Software title > fit on one line on a 375px phone: no margin of their own once the row wraps
  - [+] the actions of the Audio Software title > offer the admin a SIMULATE switch, not a "dry-run" one
  - [+] the actions of the Audio Software title > hold the refresh while a refresh runs, and only then, without disabling it (0.01s)

**js/components/organisms/ag-audio-stack-provisioning.test.js**

  - [+] _libraryPayload > manual path → music_directory
  - [+] _libraryPayload > manual with empty path → null
  - [+] _libraryPayload > usb source → library_usb_uuid + fstype
  - [+] _libraryPayload > mount source → music_directory
  - [+] _libraryPayload > no choice → null
  - [+] _canProvision > false without a library
  - [+] _canProvision > true with output + library
  - [+] _canProvision > false while provisioning
  - [+] a box with no local library > can initialize once "no library" is chosen
  - [+] a box with no local library > is still refused while nothing has been chosen
  - [+] a box with no local library > sends an explicit empty path, not an absent field
  - [+] a box with no local library > names the way out instead of only stating the requirement
  - [+] _disabledReason > asks to select an output when none is selected
  - [+] _disabledReason > asks to select a library when output is set but no library
  - [+] _disabledReason > empty once output + library are chosen
  - [+] _provision > posts the selected output + usb library (with the admin password) and reports success
  - [+] _provision > aborts without posting when the password prompt is cancelled
  - [+] _provision > posts music_directory for a manual library
  - [+] _provision > sets error state on failure
  - [+] _provision > re-fetches status after success so the page refreshes its selected output
  - [+] _loadStatus > loads outputs/sources, pre-selects the recommended output, emits status-loaded
  - [+] _onMountCreated > refreshes sources then selects the new share via the manual path
  - [+] _onMountCreated > still refreshes, but selects nothing, on a malformed event
  - [+] _onMountRemoved > clears a manual selection pointing at the removed share, and refreshes
  - [+] _onMountRemoved > keeps a manual selection pointing elsewhere, but still refreshes
  - [+] _refreshSources > preserves the user DAC pick and never flips the loading flag
  - [+] _refreshSources > re-anchors a card selection by identity when the list shifts
  - [+] _refreshSources > clears a card selection whose source is gone
  - [+] _refreshSources > keeps the current view on a transient fetch failure (0.01s)

**js/components/organisms/ag-config-editor.test.js**

  - [+] AgConfigEditor.disconnectedCallback — CodeMirror cleanup > calls toTextArea() on the CodeMirror instance and nulls the reference
  - [+] AgConfigEditor.disconnectedCallback — CodeMirror cleanup > does not throw when _cmInstance is null (never initialised)
  - [+] AgConfigEditor.disconnectedCallback — CodeMirror cleanup > does not call toTextArea after a second disconnectedCallback
  - [+] AgConfigEditor — guided/structured/expert mode switching > _applyMode sets the mode and reverts unsaved changes
  - [+] AgConfigEditor — guided/structured/expert mode switching > _setMode is a no-op when already in that mode
  - [+] AgConfigEditor — guided/structured/expert mode switching > _setMode applies directly when not dirty
  - [+] AgConfigEditor — guided/structured/expert mode switching > _setMode confirms before applying when there are unsaved changes
  - [+] AgConfigEditor — guided/structured/expert mode switching > willUpdate opens a provisionable service in guided mode
  - [+] AgConfigEditor — guided/structured/expert mode switching > willUpdate opens a non-provisionable service in form mode
  - [+] AgConfigEditor — guided/structured/expert mode switching > willUpdate opens a service with no form in the raw editor
  - [+] AgConfigEditor — guided/structured/expert mode switching > switching to another service returns to the default view
  - [+] AgConfigEditor — guided/structured/expert mode switching > a status refresh of the same service leaves the chosen view alone
  - [+] AgConfigEditor — guided/structured/expert mode switching > a status refresh does not disturb the structured view either
  - [+] AgConfigEditor — guided/structured/expert mode switching > repeated status refreshes never accumulate into a reset
  - [+] AgConfigEditor — originals capture on parent reload (guided-apply safety) > re-captures originals when the parent reloads the config (both props change)
  - [+] AgConfigEditor — originals capture on parent reload (guided-apply safety) > does not re-capture originals on a single-mode edit (only one prop changes)
  - [+] AgConfigEditor — a service with no form (HQPlayer Embedded) > offers Guided and Expert, not Structured (0.06s)
  - [+] AgConfigEditor — a service with no form (HQPlayer Embedded) > leaves Structured to a service that has a form
  - [+] AgConfigEditor — a service with no form (HQPlayer Embedded) > without a guided view, opens in the raw editor with nothing to switch to (0.03s)
  - [+] AgConfigEditor — a service with no form (HQPlayer Embedded) > tells the guided view whether to offer Reset to default (0.01s)
  - [+] AgConfigEditor — the Expert editor is loaded on demand > builds the editor on the textarea, in the file's mode, once the library has loaded (0.02s)
  - [+] AgConfigEditor — the Expert editor is loaded on demand > refuses to save when the library could not be loaded (0.02s)
  - [+] AgConfigEditor — the Expert editor is loaded on demand > says the editor is loading while it loads (0.01s)
  - [+] AgConfigEditor — the Expert editor is loaded on demand > refuses to save while the library is still loading
  - [+] AgConfigEditor — the Expert editor is loaded on demand > builds nothing for a view left while the library was loading (0.02s)
  - [+] AgConfigEditor — the Expert editor is loaded on demand > builds nothing once the editor has left the page
  - [+] AgConfigEditor — the Expert editor is loaded on demand > leaves a call made during a load to the load under way (0.01s)
  - [+] AgConfigEditor — the Expert editor is loaded on demand > shows the file read-only until the editor takes over (0.01s)
  - [+] AgConfigEditor — the Expert editor is loaded on demand > says a retry is loading, not that the previous attempt failed (0.02s)
  - [+] AgConfigEditor — the Expert editor is loaded on demand > tries again when Expert is opened again after a failure in another view (0.02s)
  - [+] AgConfigEditor — the Expert editor is loaded on demand > builds the editor again when it comes back to the page in Expert mode (0.01s)
  - [+] AgConfigEditor — the Expert editor is loaded on demand > says so when the editor fails to build, rather than loading for ever
  - [+] AgConfigEditor — the backup name in the restore question > puts the file name raw
  - [+] AgConfigEditor — whether the service may be playing > is handed to the guided view, and follows the tile
  - [+] AgConfigEditor — whether MPD's volume acts on DSD > is handed to the guided view

**js/components/organisms/ag-config-page.test.js**

  - [+] the handlers given to the modal survive being called by it > stores the status even when invoked with the modal as `this`
  - [+] the handlers given to the modal survive being called by it > reloads the services grid even when invoked with the modal as `this`
  - [+] the handlers given to the modal survive being called by it > does not ask the box for the status a second time
  - [+] the handlers given to the modal survive being called by it > is what makes the banner go away without a reload
  - [+] the handlers given to the modal survive being called by it > throws nothing where the unbound methods did
  - [+] the modal template uses the bound handlers > hands over the bound handlers themselves, not the raw methods
  - [+] the modal template uses the bound handlers > hands over functions that keep working off the page
  - [+] HQPlayer Embedded: its output alone is set up here > opens in a guided view, offered no Reset to default
  - [+] HQPlayer Embedded: its output alone is set up here > leaves Reset to default to the services Audiogravity generates
  - [+] HQPlayer Embedded: its output alone is set up here > reads a status that does not say as one that generates what it lists
  - [+] HQPlayer Embedded: its output alone is set up here > does not count toward the first-time setup
  - [+] the output the guided view starts from > is the one in use, and not the one last chosen there
  - [+] the output the guided view starts from > is the one chosen there with an older core, which does not tell the one in use
  - [+] a Pro service on a Starter box keeps its tile, behind the padlock > carries the core's word on each service
  - [+] a Pro service on a Starter box keeps its tile, behind the padlock > locks it on a Starter box
  - [+] a Pro service on a Starter box keeps its tile, behind the padlock > locks it on a box with Pro
  - [+] a Pro service on a Starter box keeps its tile, behind the padlock > locks it on a licence not read yet
  - [+] a Pro service on a Starter box keeps its tile, behind the padlock > follows the licence as it is read
  - [+] a configuration changed: all that shows it is read again > the file, the output in use and the tiles: after a guided change
  - [+] a configuration changed: all that shows it is read again > the file, the output in use and the tiles: after a save
  - [+] a configuration changed: all that shows it is read again > the file, the output in use and the tiles: after a copy put back
  - [+] a configuration changed: all that shows it is read again > a box that does not answer then is said, and the change is not called a failure: a guided change
  - [+] a configuration changed: all that shows it is read again > a box that does not answer then is said, and the change is not called a failure: a save
  - [+] a configuration changed: all that shows it is read again > a box that does not answer then is said, and the change is not called a failure: a copy put back
  - [+] a configuration changed: all that shows it is read again > the editor left while it is saved
  - [+] a configuration changed: all that shows it is read again > the editor left for another service while it is saved
  - [+] a configuration changed: all that shows it is read again > a file that comes once another one is open is not shown in its place
  - [+] the backup name in the restore question > puts the file name raw
  - [+] whether MPD's volume acts on DSD reaches its guided view > is handed MPD's status value
  - [+] whether MPD's volume acts on DSD reaches its guided view > is null from a core that does not say it

**js/components/organisms/ag-config-panel.device-settings.test.js**

  - [+] Settings — Top Bar Metrics > is offered, on by default (0.09s)
  - [+] Settings — Top Bar Metrics > switched off, is remembered on this device and announced (0.03s)
  - [+] Settings — Top Bar Metrics > takes the top bar with it, without a reload (0.05s)
  - [+] Settings — Top Bar Metrics > shows the state of this device when the panel opens (0.01s)
  - [+] Settings — Animations > switched off, is remembered on this device and stops the motion (0.02s)
  - [+] Settings — Animations > is announced to what animates on its own (0.02s)
  - [+] Settings — Animations > takes the log viewer with it, without a reload (0.04s)
  - [+] Settings — Portrait Lock > switched off, is remembered on this device (0.01s)
  - [+] Settings — Appearance > offers Automatic, Light and Dark — Automatic on a device that never chose (0.01s)
  - [+] Settings — Appearance > replaces the light/dark switch (0.01s)
  - [+] Settings — Appearance > set to Dark, is remembered on this device and applied (0.02s)
  - [+] Settings — Appearance > set to Automatic, takes the device's palette (0.02s)
  - [+] Settings — Appearance > shows the setting of this device when the panel opens (0.01s)
  - [+] Settings — Appearance across a reload > comes back dark on a device whose old switch was on (0.02s)
  - [+] Settings — Appearance across a reload > comes back Automatic, in the device's palette, everywhere else
  - [+] Settings — Top Bar Metrics across a reload > comes back off on a device that switched it off
  - [+] Settings — Top Bar Metrics across a reload > comes back on everywhere else

**js/components/organisms/ag-config-panel.passkeys.test.js**

  - [+] Settings — Face ID / Touch ID devices > the X of a device removes its passkey, says which device, and the chip goes (0.11s)
  - [+] Settings — Face ID / Touch ID devices > a refusal says why, and the device stays (0.04s)

**js/components/organisms/ag-config-panel.push.test.js**

  - [+] Settings — Notifications > turned on, says a test notification is on its way (0.09s)
  - [+] Settings — Notifications > on a core too old to send a test, says so — and stays on (0.02s)
  - [+] Settings — Notifications > a failure says why, and the switch goes back off (0.03s)
  - [+] Settings — Notifications > a failure to turn them off leaves the switch on (0.02s)
  - [+] Settings — Notifications > a second turn while the first is on its way is not acted on (0.02s)
  - [+] Settings — Notifications > an error with no words of its own still says something (0.01s)

**js/components/organisms/ag-config-panel.test.js**

  - [+] Settings panel — the API key is not editable from here > renders no API key field
  - [+] Settings panel — the API key is not editable from here > holds no API key state and no way to overwrite it
  - [+] Settings panel — audio-config.json is neither exported nor imported > offers no export
  - [+] Settings panel — audio-config.json is neither exported nor imported > offers no import
  - [+] Settings panel — every toast names its type first > passes one of the four toast types as the first argument
  - [+] Settings panel — every toast names its type first > never starts a toast call with an expression instead of a type literal

**js/components/organisms/ag-confirm-dialog.test.js**

  - [+] the confirm dialog's buttons > are the dialogs' buttons: Cancel outlined, OK filled (0.07s)
  - [+] the confirm dialog's buttons > make OK orange when the action deletes or removes (0.01s)
  - [+] the confirm dialog's buttons > show OK alone in an information dialog (0.01s)
  - [+] the confirm dialog's buttons > no longer wear .btn-action (0.01s)
  - [+] what the confirm dialog focuses once shown > OK, so that Enter confirms (0.02s)
  - [+] what the confirm dialog focuses once shown > Cancel when OK deletes, so that Enter does not
  - [+] what the confirm dialog focuses once shown > OK in an information dialog, destructive or not: there is no Cancel
  - [+] what the confirm dialog focuses once shown > the field when the message holds one — the password of a password confirm
  - [+] the confirmations that delete or remove > — js,common.js, 'Clear History' — declare it: OK is orange and Cancel is focused
  - [+] the confirmations that delete or remove > — js,components,molecules,ag-passkey-manager.js, 'Remove Passkey' — declare it: OK is orange and Cancel is focused
  - [+] the confirmations that delete or remove > — js,components,molecules,ag-license-status.js, 'Delete License' — declare it: OK is orange and Cancel is focused
  - [+] the confirmations that delete or remove > — js,components,organisms,ag-guided-config.js, 'Remove the music library?' — declare it: OK is orange and Cancel is focused
  - [+] the confirmations that delete or remove > — js,components,molecules,ag-network-mount-form.js, 'Remove network share' — declare it: OK is orange and Cancel is focused
  - [+] the confirmations that delete or remove > — js,components,molecules,ag-network-mount-form.js, 'Share is busy' — declare it: OK is orange and Cancel is focused
  - [+] the confirmations that delete or remove > — js,components,organisms,ag-admin-page.js, 'Delete User' — declare it: OK is orange and Cancel is focused
  - [+] the confirmations that delete or remove > — js,components,organisms,ag-systemd-page.js, 'Remove Override' — declare it: OK is orange and Cancel is focused
  - [+] the confirmations that delete or remove > — js,components,organisms,ag-systemd-page.js, 'Restore Backup' — declare it: OK is orange and Cancel is focused
  - [+] the confirmations that delete or remove > — js,components,organisms,ag-config-editor.js, 'Unsaved Changes' — declare it: OK is orange and Cancel is focused
  - [+] the confirmations that delete or remove > — js,components,organisms,ag-config-editor.js, 'Cancel Changes' — declare it: OK is orange and Cancel is focused
  - [+] the confirmations that delete or remove > — js,components,organisms,ag-config-editor.js, 'Switch Mode' — declare it: OK is orange and Cancel is focused
  - [+] the message property > is shown as text, tags included

**js/components/organisms/ag-docs-modal.test.js**

  - [+] ag-docs-modal — the frame > is not in the page while the window has nothing to show (0.04s)
  - [+] ag-docs-modal — the frame > comes with the document the window is opened on (0.09s)
  - [+] ag-docs-modal — the frame > stays while the window fades out, then goes with the address (0.02s)
  - [+] ag-docs-modal — the frame > loads the document afresh at the next opening (0.04s)
  - [+] ag-docs-modal — the frame > closes on Escape (0.03s)

**js/components/organisms/ag-event-detail-modal.test.js**

  - [+] ag-event-detail-modal > colours a payload with the shared token classes (0.04s)
  - [+] ag-event-detail-modal > escapes what the payload carries, so no markup of its own reaches the page
  - [+] ag-event-detail-modal > renders nothing for an empty payload

**js/components/organisms/ag-guided-config.test.js**

  - [+] descriptor > mpd has output + DoP + the DAC's volume + library, airplay has output, upmpdcli none
  - [+] HQPlayer Embedded — its output alone > has the output as its only guided field
  - [+] HQPlayer Embedded — its output alone > has its output changed like any player's
  - [+] HQPlayer Embedded — its output alone > is offered no Reset to default
  - [+] HQPlayer Embedded — its output alone > leaves Reset to default to the services Audiogravity generates
  - [+] HQPlayer Embedded — its output alone > keeps Reset to default when nothing says otherwise
  - [+] _initialOutputId > is the output in use, the recommended one or not
  - [+] _initialOutputId > falls back to the recommended output when none is known, else to the first
  - [+] _initialOutputId > tells apart two outputs of one card by their device
  - [+] an output in use that is not detected > nothing is ticked nor applied in its place, and the form says why
  - [+] an output in use that is not detected > is named by its USB id when that is all that is known of it
  - [+] an output in use that is not detected > is ticked once detected again, and nothing more is said
  - [+] an output in use that is not detected > says nothing of an output that is there, nor when none is known
  - [+] an output in use that is not detected > another one can still be chosen for the service
  - [+] an output in use that is not detected > a reset waits for one to be chosen, rather than take the first of the list
  - [+] the output in use changes while the form is open > the tick follows it: the next change applied does not send the music back
  - [+] the output in use changes while the form is open > after one was applied here too
  - [+] the output in use changes while the form is open > an output picked here stays ticked, still to be applied
  - [+] the output in use changes while the form is open > a switch flipped for the DAC left is not for the next one
  - [+] the output in use changes while the form is open > the same one read again leaves the form as it is
  - [+] the output in use changes while the form is open > its DAC switched off, then on: nothing ticked, then it again
  - [+] the output in use changes while the form is open > known at last (null before), it takes the place of the recommended one
  - [+] the output in use changes while the form is open > known at last (undefined before), it takes the place of the recommended one
  - [+] the output in use changes while the form is open > the output the user agreed to is the one sent, whatever is read meanwhile
  - [+] the DoP switch (mpd) > shows what MPD applies until it is flipped
  - [+] the DoP switch (mpd) > a flip back to what MPD applies is no change
  - [+] the DoP switch (mpd) > is applied on its own route, and forgotten once applied
  - [+] the DoP switch (mpd) > before the library, whose change restarts MPD
  - [+] the DoP switch (mpd) > waits while another output is chosen: what it holds is the other DAC's
  - [+] the DoP switch (mpd) > a reset onto another output sends it off
  - [+] the DoP switch (mpd) > is drawn waiting while another output is chosen
  - [+] the DoP switch (mpd) > is not offered to a service other than mpd
  - [+] the DoP switch (mpd) > is kept through a reset, as the output is
  - [+] the DoP switch (mpd) > a reset with MPD silent leaves it off
  - [+] the DoP switch (mpd) > is drawn for mpd under its own heading
  - [+] the DAC's volume during DSD (mpd) > shows the DAC's setting until it is flipped
  - [+] the DAC's volume during DSD (mpd) > a flip back to the DAC's setting is no change
  - [+] the DAC's volume during DSD (mpd) > is applied on its own route, and forgotten once applied
  - [+] the DAC's volume during DSD (mpd) > after DoP and before the library, whose change restarts MPD
  - [+] the DAC's volume during DSD (mpd) > waits while another output is chosen: what it holds is the other DAC's
  - [+] the DAC's volume during DSD (mpd) > is not sent by a reset: it is the DAC's, not MPD's configuration
  - [+] the DAC's volume during DSD (mpd) > is not offered to a service other than mpd
  - [+] the DAC's volume during DSD (mpd) > is drawn under the DoP switch, waiting while another output is chosen
  - [+] the DAC's volume during DSD (mpd) > is drawn for mpd only
  - [+] what MPD does with DSD, said under DSD (mpd) > says the volume works on DSD when MPD converts it before the volume
  - [+] what MPD does with DSD, said under DSD (mpd) > says nothing when MPD does not, or when the status cannot say
  - [+] what MPD does with DSD, said under DSD (mpd) > is said for mpd only
  - [+] what MPD does with DSD, said under DSD (mpd) > says only what holds whoever set the conversion
  - [+] _outputChanged > false when the selection is the output in use
  - [+] _outputChanged > true when the selection is another
  - [+] _canApply > false with no changes
  - [+] _canApply > true when the output changed
  - [+] _canApply > true when a library is chosen
  - [+] _canApply > false while busy
  - [+] _apply > patches only the output when only the output changed (airplay)
  - [+] _apply > patches output AND library for mpd, and clears the library choice
  - [+] _apply > does nothing when there is no change
  - [+] _apply > reports an error and does not emit on failure
  - [+] an output changed under the music > is asked first, then applied once: airplay
  - [+] an output changed under the music > is asked first, then applied once: hqplayerd
  - [+] an output changed under the music > declined: nothing is sent, and the choice is still there to apply
  - [+] an output changed under the music > is applied without a question where it cuts nothing: a service that is stopped
  - [+] an output changed under the music > is applied without a question where it cuts nothing: one that failed: another output may be what it needs
  - [+] an output changed under the music > is applied without a question where it cuts nothing: HQPlayer with no output yet
  - [+] an output changed under the music > is applied without a question where it cuts nothing: MPD, which moves without restarting
  - [+] an output changed under the music > AirPlay is asked where it may play: its state is not known
  - [+] an output changed under the music > AirPlay is asked where it may play: its file names no device: it plays on the default one
  - [+] _reset > regenerates with the admin password and emits guided-changed
  - [+] _reset > aborts when the password prompt is cancelled
  - [+] _reset > says what it cuts: mpd
  - [+] _reset > says what it cuts: airplay
  - [+] _reset > says nothing is cut where nothing is: a service that is stopped, and UPnP
  - [+] _onMountCreated > selects the freshly mounted share via the manual path (index-proof)
  - [+] _onMountCreated > ignores a malformed event
  - [+] _onMountRemoved > clears the selection when it pointed at the removed share
  - [+] _onMountRemoved > leaves a selection that pointed elsewhere untouched
  - [+] willUpdate — library selection re-anchor > re-anchors a card selection when the parent re-fetches librarySources
  - [+] willUpdate — library selection re-anchor > clears a card selection whose source disappeared
  - [+] willUpdate — library selection re-anchor > leaves a manual selection untouched
  - [+] removing the music library from the guided editor > asks before detaching
  - [+] removing the music library from the guided editor > does nothing when the question is declined
  - [+] removing the music library from the guided editor > does not ask when a library is being SET
  - [+] removing the music library from the guided editor > does not announce an indexing run that will not happen
  - [+] removing the music library from the guided editor > still announces one when a library IS set

**js/components/organisms/ag-json-config-modal.test.js**

  - [+] ag-json-config-modal file transfer > _handleDownload > downloads the live editor content under the configured filename
  - [+] ag-json-config-modal file transfer > _handleDownload > falls back to configText when there is no editor yet
  - [+] ag-json-config-modal file transfer > _handleDownload > falls back to a default name when none is configured
  - [+] ag-json-config-modal file transfer > _handleUploadClick > clicks the hidden file input
  - [+] ag-json-config-modal file transfer > _handleFileSelected > loads the file content into the editor and enters edit mode
  - [+] ag-json-config-modal file transfer > _handleFileSelected > does nothing when no file is picked
  - [+] ag-json-config-modal file transfer > _handleFileSelected > surfaces a read error without throwing
  - [+] ag-json-config-modal editor loading > builds the editor on the textarea, read-only and filled, once the library has loaded
  - [+] ag-json-config-modal editor loading > says the editor could not be loaded instead of showing an empty file
  - [+] ag-json-config-modal editor loading > says the editor is loading, and keeps Edit and Upload unavailable, until it is built
  - [+] ag-json-config-modal editor loading > says the build failed when the textarea is missing once rendered, instead of loading for ever
  - [+] ag-json-config-modal editor loading > builds nothing for a modal closed before it had rendered
  - [+] ag-json-config-modal editor loading > waits for its ag-modal to render before looking for the textarea
  - [+] ag-json-config-modal editor loading > leaves the editor writable when Edit was pressed while it reopened

**js/components/organisms/ag-latency-test.test.js**

  - [+] the settings the core accepts > the defaults pass
  - [+] the settings the core accepts > threads = 17 is refused with its range
  - [+] the settings the core accepts > priority = 0 is refused with its range
  - [+] the settings the core accepts > loops = 100 is refused with its range
  - [+] the settings the core accepts > interval_us = 5 is refused with its range
  - [+] the settings the core accepts > histogram_max_us = 60000 is refused with its range
  - [+] the settings the core accepts > matches the core (modules/performance/models.py)
  - [+] the settings the core accepts > sends nothing when a setting is out of range
  - [+] the affinity sent to the core > goes out as affinity, empty by default
  - [+] the affinity sent to the core > carries the cores typed
  - [+] the histogram's colours > reads the roles of the bars under 200 µs, and the histogram colours above (0.15s)
  - [+] the histogram's colours > gives the legend the same colours as the bars
  - [+] the histogram's colours > draws itself again in the colours of the mode a switch puts in force
  - [+] the histogram's colours > draws nothing again when there is no chart
  - [+] the histogram's colours > redraws on a theme change and on a light/dark switch alike

**js/components/organisms/ag-library-browse-pills.test.js**

  - [+] each pill asks the core for its own order > All requests the alphabetical sort
  - [+] each pill asks the core for its own order > A–Z requests the alphabetical sort
  - [+] each pill asks the core for its own order > Recent requests the library-add order — the fix
  - [+] each pill asks the core for its own order > an unknown pill falls back to alphabetical rather than to nothing
  - [+] changing pill reloads only when the order really changes > reloads when moving to Recent
  - [+] changing pill reloads only when the order really changes > does not refetch between All and A–Z — they are the same order today
  - [+] changing pill reloads only when the order really changes > ignores a click on the pill already active
  - [+] only a Refresh control asks the core to walk the source again > sends no refresh when a pill change reloads the list
  - [+] only a Refresh control asks the core to walk the source again > sends refresh=true when the reader presses Refresh
  - [+] only a Refresh control asks the core to walk the source again > sends it on an artist drill-down too, which reads the same cache
  - [+] only a Refresh control asks the core to walk the source again > and leaves it out of an artist drill-down that is only a reload
  - [+] only a Refresh control asks the core to walk the source again > never sends it on a page that continues a list
  - [+] only a Refresh control asks the core to walk the source again > still asks for the right order when it refreshes
  - [+] the client no longer reorders what the core sent > hands the pages through untouched
  - [+] the client no longer reorders what the core sent > does not truncate Recent to a fixed head
  - [+] Roon is not offered an order it cannot honour > sends no sort parameter
  - [+] Roon is not offered an order it cannot honour > renders no sort pills at all
  - [+] Roon is not offered an order it cannot honour > does not refetch when a filter value changes
  - [+] a page in flight cannot land in the wrong order > drops a load-more that resolves after a reload
  - [+] a page in flight cannot land in the wrong order > keeps a load-more that resolves within its own generation
  - [+] a page in flight cannot land in the wrong order > releases the load-more gate on reload so the next page can be fetched
  - [+] a pill bar that scrolls says so > offers no chevron at all while every pill fits
  - [+] a pill bar that scrolls says so > offers both chevrons as soon as pills are hidden
  - [+] a pill bar that scrolls says so > names the chevrons after what the bar holds on every source, not just HRA
  - [+] a pill bar that scrolls says so > names each strip's chevrons after the strip they move
  - [+] a pill bar that scrolls says so > names a strip added later after itself, not after the filters
  - [+] a pill bar that scrolls says so > keeps the chevrons out of the global tab swipe
  - [+] a pill bar that scrolls says so > leaves the wrapper class alone so the markers survive a render
  - [+] a pill bar that scrolls says so > keeps the bar up while a page loads
  - [+] the genre strip drills in place > shows no genre strip on any other pill
  - [+] the genre strip drills in place > shows the strip on the Genres pill, with its own data-strip name
  - [+] the genre strip drills in place > offers a way back to the list once a genre is chosen
  - [+] the genre strip drills in place > says to choose a genre rather than reporting no albums

**js/components/organisms/ag-library-browse.test.js**

  - [+] ag-library-browse — artist drill-down > _fetchPage hits /library/albums?artist_id=… when an artist is set
  - [+] ag-library-browse — artist drill-down > _fetchPage bypasses the streaming pill routing in artist mode (Tidal)
  - [+] ag-library-browse — artist drill-down > _fetchPage carries the name-as-id for HRA (name-based backend)
  - [+] ag-library-browse — artist drill-down > _fetchPage asks a Roon artist's albums through the zone, by the id the search gave
  - [+] ag-library-browse — artist drill-down > _sectionLabel shows "Albums by <name>" in artist mode
  - [+] ag-library-browse — artist drill-down > _sectionLabel falls back to "artist" when the name is missing
  - [+] ag-library-browse — artist drill-down > _sectionLabel over someone else's albums
  - [+] ag-library-browse — artist drill-down > _sectionLabel over albums of their own
  - [+] ag-library-browse — artist drill-down > _sectionLabel over one of their own among others
  - [+] ag-library-browse — artist drill-down > _sectionLabel over no album
  - [+] ag-library-browse — artist drill-down > _sectionLabel over records Roon signs with others too
  - [+] ag-library-browse — artist drill-down > _sectionLabel over a service's spelling of the name
  - [+] ag-library-browse — HIGHRESAUDIO category pills > keeps the categories off the filter bar, which is the seven shelves and fixed
  - [+] ag-library-browse — HIGHRESAUDIO category pills > is the same bar before the categories have arrived
  - [+] ag-library-browse — HIGHRESAUDIO category pills > shows the label but keys the strip on the title HRA answers with
  - [+] ag-library-browse — HIGHRESAUDIO category pills > leads the strip with the entries HIGHRESAUDIO asked for, keeping the rest behind
  - [+] ag-library-browse — HIGHRESAUDIO category pills > _fetchPage asks for the category by title
  - [+] ag-library-browse — HIGHRESAUDIO category pills > _fetchPage asks for nothing while the categories are still in flight
  - [+] ag-library-browse — HIGHRESAUDIO category pills > _fetchPage still routes the Favorites pill to the generic album list
  - [+] ag-library-browse — HIGHRESAUDIO category pills > _sectionLabel titles the grid with the displayed label, not the German title
  - [+] ag-library-browse — HIGHRESAUDIO category pills > takes the list from the store, which owns the caching
  - [+] ag-library-browse — HIGHRESAUDIO category pills > a failed list leaves an empty strip, never a broken bar
  - [+] ag-library-browse — HIGHRESAUDIO category pills > asks again on every load while the list is missing — Refresh repairs the strip
  - [+] ag-library-browse — HIGHRESAUDIO category pills > does not fetch the categories on a browse that is not showing them
  - [+] ag-library-browse — HIGHRESAUDIO category pills > asks for the genre tree again on every load while it is missing
  - [+] ag-library-browse — HIGHRESAUDIO category pills > does not fetch the genre tree while another pill is chosen
  - [+] ag-library-browse — HIGHRESAUDIO category pills > stops asking once the list is there
  - [+] ag-library-browse — HIGHRESAUDIO Vault > _fetchPage asks the Vault route, paged like the others
  - [+] ag-library-browse — HIGHRESAUDIO Vault > a subscribed account sees the Vault beside Favorites, ahead of the shelves
  - [+] ag-library-browse — HIGHRESAUDIO Vault > an account without a subscription gets the Vault alone, and lands on it
  - [+] ag-library-browse — HIGHRESAUDIO Vault > never asks for the shelves on an account that cannot play them
  - [+] ag-library-browse — HIGHRESAUDIO Vault > reads the connection before fetching a page, so the first request is the right one
  - [+] ag-library-browse — HIGHRESAUDIO Vault > an answer it cannot read is "subscribed" — the state every account had before the field
  - [+] ag-library-browse — HIGHRESAUDIO Vault > a load superseded during the connection wait does not blank what its successor rendered
  - [+] ag-library-browse — HIGHRESAUDIO Vault > does not ask for the ★ Set of an account whose favourites are refused
  - [+] ag-library-browse — HIGHRESAUDIO Vault > offers no ★ on a purchase — a Vault id is not a catalogue id
  - [+] ag-library-browse — HIGHRESAUDIO Vault > keeps the ★ on the other streaming sources
  - [+] ag-library-browse — HIGHRESAUDIO Vault > titles the grid after the pill
  - [+] ag-library-browse — HIGHRESAUDIO Vault > queues a purchase as an album, with the prefixed id exactly as listed
  - [+] ag-library-browse — HIGHRESAUDIO genres > offers the genres while none is chosen
  - [+] ag-library-browse — HIGHRESAUDIO genres > offers the genre as "All", then its sub-genres
  - [+] ag-library-browse — HIGHRESAUDIO genres > never repeats a label when a sub-genre carries its genre's name
  - [+] ag-library-browse — HIGHRESAUDIO genres > stays on the genre of the chosen sub-genre
  - [+] ag-library-browse — HIGHRESAUDIO genres > asks for the album grid by path, not by title
  - [+] ag-library-browse — HIGHRESAUDIO genres > fetches nothing while no genre is chosen
  - [+] ag-library-browse — HIGHRESAUDIO genres > titles the grid with the whole path, so "All" still says which genre
  - [+] ag-library-browse — HIGHRESAUDIO genres > fetches the tree on the first visit only
  - [+] ag-library-browse — HIGHRESAUDIO genres > returns to the list of genres when the pill is chosen again
  - [+] ag-library-browse — HIGHRESAUDIO playlists > offers Playlists among the seven shelves
  - [+] ag-library-browse — HIGHRESAUDIO playlists > asks for the tree that is on screen
  - [+] ag-library-browse — HIGHRESAUDIO playlists > switching tree reloads with the other one
  - [+] ag-library-browse — HIGHRESAUDIO playlists > queues a playlist as a playlist, with the id exactly as listed
  - [+] ag-library-browse — HIGHRESAUDIO playlists > an album on any other pill is still an album
  - [+] ag-library-browse — HIGHRESAUDIO playlists > names the Tidal surface on screen, as the other two do
  - [+] ag-library-browse — HIGHRESAUDIO playlists > names the Qobuz tree on screen, as HRA does
  - [+] ag-library-browse — HIGHRESAUDIO playlists > forgets which tree was open, and which shelf, when the source changes
  - [+] ag-library-browse — HIGHRESAUDIO playlists > titles the grid with the tree on screen
  - [+] ag-library-browse — a playlist is told from an album > knows the playlist grids of all three services, and no other pill
  - [+] ag-library-browse — a playlist is told from an album > tags a playlist card, in the slot an album gives its year
  - [+] ag-library-browse — a playlist is told from an album > leaves an album card alone — its year, or nothing
  - [+] ag-library-browse — a playlist is told from an album > says it on a list row too, ahead of the byline
  - [+] ag-library-browse — a playlist is told from an album > queues from the same answer it renders from
  - [+] ag-library-browse — the ★ is offered only where the grid holds albums > is withheld on every playlist grid
  - [+] ag-library-browse — the ★ is offered only where the grid holds albums > is withheld on the Vault — a purchase id is not a catalogue id
  - [+] ag-library-browse — the ★ is offered only where the grid holds albums > stays on the album grids it was written for
  - [+] ag-library-browse — the ★ is offered only where the grid holds albums > shows one glyph for one coverless item, card and row alike
  - [+] ag-library-browse — banner covers > marks HRA editorial artwork as a banner, card and row alike
  - [+] ag-library-browse — banner covers > leaves the account's own HRA playlists square — their artwork has no measured shape
  - [+] ag-library-browse — banner covers > draws Qobuz's selections as banners too — the core hands over their landscape artwork
  - [+] ag-library-browse — banner covers > leaves the account's own Qobuz playlists and Tidal's square — their covers are square
  - [+] ag-library-browse — banner covers > leaves the HRA album grids square — only the playlists are banners
  - [+] ag-library-browse — HIGHRESAUDIO editorial shelves > offers All ahead of the four shelves — nothing can be hidden
  - [+] ag-library-browse — HIGHRESAUDIO editorial shelves > asks HRA for the shelf rather than filtering 1762 here
  - [+] ag-library-browse — HIGHRESAUDIO editorial shelves > sends no shelf on All, which is the only view holding the uncategorised
  - [+] ag-library-browse — HIGHRESAUDIO editorial shelves > shows no shelf strip over the account's own tree, and asks for none
  - [+] ag-library-browse — HIGHRESAUDIO editorial shelves > shows no shelf strip on any other pill
  - [+] ag-library-browse — HIGHRESAUDIO editorial shelves > leaving the editorial tree drops its shelf — a narrowed tree with no strip is a dead end
  - [+] ag-library-browse — HIGHRESAUDIO editorial shelves > picking a shelf reloads; picking the one already open does not
  - [+] ag-library-browse — HIGHRESAUDIO editorial shelves > the chosen shelf names the grid, and All gives the tree its name back
  - [+] ag-library-browse — the Labels and Charts shelves > leads the strip with the labels HIGHRESAUDIO asked for
  - [+] ag-library-browse — the Labels and Charts shelves > asks for one label by title
  - [+] ag-library-browse — the Labels and Charts shelves > asks for nothing while the labels are still in flight
  - [+] ag-library-browse — the Labels and Charts shelves > opens on the first label once the list lands, without waiting for a tap
  - [+] ag-library-browse — the Labels and Charts shelves > leaves the choice alone when the reader has already made one
  - [+] ag-library-browse — the Labels and Charts shelves > titles the grid with the label on screen
  - [+] ag-library-browse — the Labels and Charts shelves > Charts asks for the chart route and needs no second choice
  - [+] ag-library-browse — the Labels and Charts shelves > Charts is titled by its own shelf, having no strip to name it
  - [+] ag-library-browse — playlists by genre and by theme > browses the editorial tree, naming the grouping beside it
  - [+] ag-library-browse — playlists by genre and by theme > sends no shelf alongside a grouping — HRA serves them from different endpoints
  - [+] ag-library-browse — playlists by genre and by theme > asks for nothing until a group is chosen
  - [+] ag-library-browse — playlists by genre and by theme > shows the shelf strip over the editorial tree and the group strip over a grouping
  - [+] ag-library-browse — playlists by genre and by theme > treats a grouping as editorial artwork — those are the 2:1 teasers too
  - [+] ag-library-browse — playlists by genre and by theme > opens a grouping on its first entry when its list is already in memory
  - [+] ag-library-browse — playlists by genre and by theme > fetches a grouping the first time it is opened, then opens on its first entry
  - [+] ag-library-browse — playlists by genre and by theme > keeps the two groupings apart in state
  - [+] ag-library-browse — playlists by genre and by theme > titles the grid with the group, not with the grouping
  - [+] ag-library-browse — playlists by genre and by theme > leaving a grouping takes its choice with it
  - [+] ag-library-browse — review fixes on the shelves > a groups list landing after the reader left Playlists changes nothing on screen
  - [+] ag-library-browse — review fixes on the shelves > still opens the grouping when its shelf IS on screen
  - [+] ag-library-browse — review fixes on the shelves > re-measures the filter bar when the subscription state is learned
  - [+] ag-library-browse — review fixes on the shelves > keeps a category in its asked-for place even when the core re-words its label
  - [+] ag-library-browse — the two design calls settled with the user > a shelf reopened finds the entry its reader left it on
  - [+] ag-library-browse — the two design calls settled with the user > still opens on the first entry when nothing has been chosen yet
  - [+] ag-library-browse — the two design calls settled with the user > reads a grouping key that is not a word on its own
  - [+] ag-library-browse — Qobuz shelves > offers five shelves, each opening a strip of its own
  - [+] ag-library-browse — Qobuz shelves > is the same bar before the shelves have arrived
  - [+] ag-library-browse — Qobuz shelves > keys the strip on the shelf title and shows its label
  - [+] ag-library-browse — Qobuz shelves > does not reorder what the core listed
  - [+] ag-library-browse — Qobuz shelves > asks the shelf endpoint with the chosen shelf as the type
  - [+] ag-library-browse — Qobuz shelves > asks for nothing until a shelf is chosen
  - [+] ag-library-browse — Qobuz shelves > names the grid after the chosen shelf, not after the pill above it
  - [+] ag-library-browse — Qobuz shelves > opens on the first shelf when its list lands
  - [+] ag-library-browse — Qobuz shelves > does not fill the strip when the source changed while the list was in flight
  - [+] ag-library-browse — Qobuz purchases > asks the purchases endpoint
  - [+] ag-library-browse — Qobuz purchases > still offers the ★, unlike the HRA vault
  - [+] ag-library-browse — Qobuz purchases > holds albums, not playlists
  - [+] ag-library-browse — Qobuz playlists > carries the chosen tree to the core
  - [+] ag-library-browse — Qobuz playlists > offers exactly two trees — Qobuz has no third
  - [+] ag-library-browse — Qobuz playlists > queues a playlist as a playlist
  - [+] ag-library-browse — Qobuz playlists > is not HRA's editorial tree — that one also decides the 2:1 artwork
  - [+] ag-library-browse — Qobuz playlist categories > offers All ahead of the categories, in the order the core listed them
  - [+] ag-library-browse — Qobuz playlist categories > shows no strip until the list has arrived — All alone chooses nothing
  - [+] ag-library-browse — Qobuz playlist categories > shows no strip over the account's own tree, nor on another pill
  - [+] ag-library-browse — Qobuz playlist categories > asks Qobuz for the category by its slug rather than filtering here
  - [+] ag-library-browse — Qobuz playlist categories > sends no category on All
  - [+] ag-library-browse — Qobuz playlist categories > sends none for the account's own tree, whatever is left in the state
  - [+] ag-library-browse — Qobuz playlist categories > picking a category reloads; leaving the editorial tree drops it
  - [+] ag-library-browse — Qobuz playlist categories > the chosen category names the grid, by its label
  - [+] ag-library-browse — Qobuz playlist categories > never prints a slug as a heading, should the list not hold it
  - [+] ag-library-browse — Qobuz playlist categories > draws the selections as banners whatever narrows them
  - [+] ag-library-browse — Qobuz playlist categories > a playlist opened from the grid keeps the banner shape on its own page
  - [+] ag-library-browse — Qobuz playlist categories > fills the strip when the list lands, without reloading the grid already up
  - [+] ag-library-browse — Qobuz playlist categories > does not fill the strip when the source changed while the list was in flight
  - [+] ag-library-browse — Qobuz playlist categories > asks for the list on every load while it is missing — Refresh repairs the strip
  - [+] ag-library-browse — Qobuz playlist categories > does not ask for it once it is there, nor where the strip is not shown
  - [+] ag-library-browse — Qobuz playlists by genre > offers All genres, then the top-level genres in the order the core listed them
  - [+] ag-library-browse — Qobuz playlists by genre > offers no sub-genre — they almost never hold a selection
  - [+] ag-library-browse — Qobuz playlists by genre > shows no strip before the tree has arrived, over Mine, or on another pill
  - [+] ag-library-browse — Qobuz playlists by genre > asks Qobuz for the genre by its path
  - [+] ag-library-browse — Qobuz playlists by genre > crosses the genre with the category in one request
  - [+] ag-library-browse — Qobuz playlists by genre > sends no genre on All genres, nor for the account tree
  - [+] ag-library-browse — Qobuz playlists by genre > is not narrowed by the genre browsed under the Genres pill — that is another pill's
  - [+] ag-library-browse — Qobuz playlists by genre > picking a genre reloads; leaving the editorial tree drops it
  - [+] ag-library-browse — Qobuz playlists by genre > names the grid after the category and the genre, in the order of the strips
  - [+] ag-library-browse — Qobuz playlists by genre > asks for the genre tree on every load while it is missing, and only on Editorial
  - [+] ag-library-browse — Qobuz genres > offers the genres while none is chosen
  - [+] ag-library-browse — Qobuz genres > offers the genre as "All", then its sub-genres
  - [+] ag-library-browse — Qobuz genres > stays on the genre of the chosen sub-genre
  - [+] ag-library-browse — Qobuz genres > finds the genre of a name that carries a slash
  - [+] ag-library-browse — Qobuz genres > titles the grid with the genre and its sub-genre, never with the raw path
  - [+] ag-library-browse — Qobuz genres > keeps the list of genres when the chosen one has nothing under it
  - [+] ag-library-browse — Qobuz genres > asks the Qobuz genre endpoint with the opaque path
  - [+] ag-library-browse — Qobuz genres > asks for nothing until a genre is picked
  - [+] ag-library-browse — Qobuz genres > fetches the Qobuz tree, not the HRA one
  - [+] ag-library-browse — Qobuz genres > does not fill the strip when the source changed while the tree was in flight
  - [+] ag-library-browse — Tidal > offers six shelves, not five flat pills
  - [+] ag-library-browse — Tidal > has no Purchases pill — AG reads no Tidal purchases
  - [+] ag-library-browse — Tidal > reads a shelf through the one list route, naming which list
  - [+] ag-library-browse — Tidal > reads a genre and a mood through that same route
  - [+] ag-library-browse — Tidal > asks for nothing until an entry is chosen
  - [+] ag-library-browse — Tidal > routes the three playlist surfaces to their own endpoints
  - [+] ag-library-browse — Tidal > puts the charts in the playlist strip, not on the bar
  - [+] ag-library-browse — Tidal > shares the shelf strip with Qobuz rather than growing one of its own
  - [+] ag-library-browse — Tidal > keeps the moods on their own state, not on the shelves
  - [+] ag-library-browse — Tidal > names the grid after the chosen entry on every strip
  - [+] ag-library-browse — Tidal > actually renders its genre strip
  - [+] ag-library-browse — Tidal > drills nowhere in the genres — Tidal publishes no sub-genre
  - [+] ag-library-browse — Tidal > fetches the Tidal tree, not another service’s
  - [+] ag-library-browse — Tidal > does not fill a strip when the source changed while it was in flight
  - [+] ag-library-browse — Tidal > opens on the first entry when a strip lands
  - [+] ag-library-browse — Tidal Explore > shows the entries while none is open
  - [+] ag-library-browse — Tidal Explore > drills a page of links in place, with a way back
  - [+] ag-library-browse — Tidal Explore > offers no way back from a strip that was never replaced
  - [+] ag-library-browse — Tidal Explore > shows a page of sections on the strip below, not in place
  - [+] ag-library-browse — Tidal Explore > has no section strip on a page that only leads on
  - [+] ag-library-browse — Tidal Explore > pages the grid through the section key
  - [+] ag-library-browse — Tidal Explore > asks for nothing until a section is chosen
  - [+] ag-library-browse — Tidal Explore > names the grid with the page and the section
  - [+] ag-library-browse — Tidal Explore > keeps the level when a linked page is opened
  - [+] ag-library-browse — Tidal Explore > queues a shelf of playlists as playlists, because the core says so
  - [+] ag-library-browse — Tidal Explore > leaves a shelf of albums alone
  - [+] ag-library-browse — Tidal Explore > reads the same statement on an Explore section
  - [+] ag-library-browse — opening a page of Tidal Explore > says it is loading, then opens on the first section (0.02s)
  - [+] ag-library-browse — opening a page of Tidal Explore > offers no section of the page before under the new one
  - [+] ag-library-browse — opening a page of Tidal Explore > puts the pages a page leads to on the strip, and asks for no albums
  - [+] ag-library-browse — opening a page of Tidal Explore > says why a page did not open, and keeps the level it was reached from
  - [+] ag-library-browse — opening a page of Tidal Explore > asks again on a tap on it, and shows that it does
  - [+] ag-library-browse — opening a page of Tidal Explore > asks again on Refresh, and shows that it does
  - [+] ag-library-browse — opening a page of Tidal Explore > is not undone by a first try that fails once the second has opened it
  - [+] ag-library-browse — opening a page of Tidal Explore > drops a page that lands after another was tapped
  - [+] ag-library-browse — opening a page of Tidal Explore > leaves alone the shelf the reader moved to when it comes, and asks again when they are back
  - [+] ag-library-browse — opening a page of Tidal Explore > leaves alone the shelf the reader moved to when it fails, and asks again when they are back
  - [+] ag-library-browse — opening a page of Tidal Explore > goes back to the entries without asking the core for anything
  - [+] ag-library-browse — opening a page of Tidal Explore > reads again only the section of a page that is open
  - [+] ag-library-browse — a strip whose list does not come says why > shelves of src_tidal
  - [+] ag-library-browse — a strip whose list does not come says why > moods of src_tidal
  - [+] ag-library-browse — a strip whose list does not come says why > explore of src_tidal
  - [+] ag-library-browse — a strip whose list does not come says why > genres of src_tidal
  - [+] ag-library-browse — a strip whose list does not come says why > genres of src_qobuz
  - [+] ag-library-browse — a strip whose list does not come says why > shelves of src_qobuz
  - [+] ag-library-browse — a strip whose list does not come says why > genres of src_highresaudio
  - [+] ag-library-browse — a strip whose list does not come says why > categories of src_highresaudio
  - [+] ag-library-browse — a strip whose list does not come says why > labels of src_highresaudio
  - [+] ag-library-browse — a strip whose list does not come says why > playlists of src_highresaudio
  - [+] ag-library-browse — a strip whose list does not come says why > shelves of src_tidal, but not to a reader who has left it
  - [+] ag-library-browse — a strip whose list does not come says why > moods of src_tidal, but not to a reader who has left it
  - [+] ag-library-browse — a strip whose list does not come says why > explore of src_tidal, but not to a reader who has left it
  - [+] ag-library-browse — a strip whose list does not come says why > genres of src_tidal, but not to a reader who has left it
  - [+] ag-library-browse — a strip whose list does not come says why > genres of src_qobuz, but not to a reader who has left it
  - [+] ag-library-browse — a strip whose list does not come says why > shelves of src_qobuz, but not to a reader who has left it
  - [+] ag-library-browse — a strip whose list does not come says why > genres of src_highresaudio, but not to a reader who has left it
  - [+] ag-library-browse — a strip whose list does not come says why > categories of src_highresaudio, but not to a reader who has left it
  - [+] ag-library-browse — a strip whose list does not come says why > labels of src_highresaudio, but not to a reader who has left it
  - [+] ag-library-browse — a strip whose list does not come says why > playlists of src_highresaudio, but not to a reader who has left it
  - [+] ag-library-browse — a strip whose list does not come says why > not to a reader on another of the shelf's own strips
  - [+] ag-library-browse — a strip whose list does not come says why > not over a grid that does not wait for it
  - [+] ag-library-browse — a strip whose list does not come says why > from the tap to the reason, then from Refresh to the shelf
  - [+] ag-library-browse — every source with a Genres pill renders its strip > src_highresaudio
  - [+] ag-library-browse — every source with a Genres pill renders its strip > src_qobuz
  - [+] ag-library-browse — every source with a Genres pill renders its strip > src_tidal
  - [+] ag-library-browse — every source with a Genres pill renders its strip > and a source without one renders nothing
  - [+] ag-library-browse — "Add to playlist" on an album > is offered on a HIGHRESAUDIO album card
  - [+] ag-library-browse — "Add to playlist" on an album > is not offered on a playlist card — a playlist is not an album
  - [+] ag-library-browse — "Add to playlist" on an album > is not offered on a purchase, which HIGHRESAUDIO files elsewhere
  - [+] ag-library-browse — "Add to playlist" on an album > is not offered on a source whose playlists the core cannot write
  - [+] ag-library-browse — "Add to playlist" on an album > is offered on a Qobuz album
  - [+] ag-library-browse — "Add to playlist" on an album > asks the picker for the album, with what it shows
  - [+] ag-library-browse — "Add to playlist" on an album > marks the list row of an album, and not of a playlist
  - [+] ag-library-browse — a playlist's page > offers "open" on a HIGHRESAUDIO playlist card, the account's and the service's
  - [+] ag-library-browse — a playlist's page > keeps the tap on the card itself for playing it
  - [+] ag-library-browse — a playlist's page > offers no "open" on an album, nor on a source AG cannot open playlists of
  - [+] ag-library-browse — a playlist's page > offers "open" on a Qobuz playlist, the account's or Qobuz's
  - [+] ag-library-browse — a playlist's page > marks a playlist's list row as openable, and an album's not
  - [+] ag-library-browse — a playlist's page > opens the page with the grid's heading as its way back
  - [+] ag-library-browse — a playlist's page > opens an editorial selection with its banner artwork
  - [+] ag-library-browse — a playlist's page > goes back to the grid where the reader left it — its scroll and its strips
  - [+] ag-library-browse — a playlist's page > rereads the account's playlists on the way back when they changed meanwhile
  - [+] ag-library-browse — a playlist's page > rereads the account's playlists at once when their grid is on screen
  - [+] ag-library-browse — a playlist's page > ignores a change on another source, or while another grid is on screen
  - [+] ag-library-browse — a playlist's page > leads the account's own playlists with a "New playlist" tile that opens the dialog
  - [+] ag-library-browse — a playlist's page > keeps the "New playlist" dialog for the account's own playlists
  - [+] ag-library-browse — a playlist's page > shows the tile only over the account's own playlists, on a source that can make one
  - [+] ag-library-browse — Refresh has MPD read the music folder first > asks MPD to read the folder, then reloads — the database stamp decides the walk
  - [+] ag-library-browse — Refresh has MPD read the music folder first > a refusal to keep the library is shown to the reader, the list left as it is
  - [+] ag-library-browse — Refresh has MPD read the music folder first > other failures stay with the list, which shows MPD's own words
  - [+] ag-library-browse — Refresh has MPD read the music folder first > a scan that could not end gives the full rebuild, as before
  - [+] ag-library-browse — Refresh has MPD read the music folder first > once the list is back, a toast says the scan is over (site issue #15) > the core changed the library
  - [+] ag-library-browse — Refresh has MPD read the music folder first > once the list is back, a toast says the scan is over (site issue #15) > the core found nothing new
  - [+] ag-library-browse — Refresh has MPD read the music folder first > once the list is back, a toast says the scan is over (site issue #15) > the core cannot tell
  - [+] ag-library-browse — Refresh has MPD read the music folder first > once the list is back, a toast says the scan is over (site issue #15) > the core says nothing of it
  - [+] ag-library-browse — Refresh has MPD read the music folder first > once the list is back, a toast says the scan is over (site issue #15) > a scan the GET sees end speaks with the GET's answer
  - [+] ag-library-browse — Refresh has MPD read the music folder first > once the list is back, a toast says the scan is over (site issue #15) > says nothing when the reload fails: the list shows why
  - [+] ag-library-browse — Refresh has MPD read the music folder first > once the list is back, a toast says the scan is over (site issue #15) > says nothing for a source with no folder to read
  - [+] ag-library-browse — Refresh has MPD read the music folder first > once the list is back, a toast says the scan is over (site issue #15) > says nothing once the page is left mid-scan
  - [+] ag-library-browse — Refresh has MPD read the music folder first > once the list is back, a toast says the scan is over (site issue #15) > says nothing either once the page is left during the first wait (review)
  - [+] ag-library-browse — Refresh has MPD read the music folder first > while the scan runs, waits with GET and never starts a second one
  - [+] ag-library-browse — Refresh has MPD read the music folder first > a streaming source reloads without asking for a scan
  - [+] ag-library-browse — Refresh has MPD read the music folder first > a second press while one runs is ignored
  - [+] ag-library-browse — Refresh has MPD read the music folder first > says when it starts and when it ends, even when the scan fails
  - [+] ag-library-browse — Refresh has MPD read the music folder first > stops waiting, and reloads nothing, once the reader moves to another source
  - [+] ag-library-browse — Refresh has MPD read the music folder first > a source switch frees the new source at once, before the old request returns
  - [+] ag-library-browse — Refresh has MPD read the music folder first > gives up waiting after ten minutes, reloads, and stops turning
  - [+] ag-library-browse — Refresh has MPD read the music folder first > the section title's Refresh says when it is at work
  - [+] ag-library-browse — Refresh has MPD read the music folder first > the section title's Refresh goes through refresh(), not a bare reload
  - [+] ag-library-browse — the next page, as the reader nears the end > watches its sentinel while more albums remain
  - [+] ag-library-browse — the next page, as the reader nears the end > stops watching once the grid holds every album
  - [+] ag-library-browse — the next page, as the reader nears the end > lets go of it on a reload
  - [+] ag-library-browse — _loadMore tells whether a page landed > answers true when the next page is appended
  - [+] ag-library-browse — _loadMore tells whether a page landed > answers false for a page that a reload made stale, and keeps it out
  - [+] ag-library-browse — _loadMore tells whether a page landed > answers false when the page failed, so nothing asks again in a loop
  - [+] ag-library-browse — _loadMore tells whether a page landed > answers false with nothing left to load
  - [+] ag-library-browse — where a shelf ends > src_highresaudio: a page short of an album does not end the shelf
  - [+] ag-library-browse — where a shelf ends > src_qobuz: a page short of an album does not end the shelf
  - [+] ag-library-browse — where a shelf ends > src_tidal: a page short of an album does not end the shelf
  - [+] ag-library-browse — where a shelf ends > src_mono-sgen: a page short of an album does not end the shelf
  - [+] ag-library-browse — where a shelf ends > nor does a first page short of one
  - [+] ag-library-browse — where a shelf ends > an empty shelf is asked for once
  - [+] ag-library-browse — where a shelf ends > an album handed again by the next page is shown once
  - [+] ag-library-browse — where a shelf ends > a page of nothing but albums already shown does not end the shelf
  - [+] ag-library-browse — where a shelf ends > a service that answers the same page for ever is not asked for ever
  - [+] ag-library-browse — where a shelf ends > only pages in a row count: a shelf that keeps moving is read to its end
  - [+] ag-library-browse — where a shelf ends > a shelf loaded again is counted from its start
  - [+] ag-library-browse — where a shelf ends > the box's own library: a short page is the end, and nothing past it is asked
  - [+] ag-library-browse — where a shelf ends > the box's own albums are all kept, two of one name included (0.01s)
  - [+] ag-library-browse — where a shelf ends > a page that fails can be asked for again, where it was
  - [+] ag-library-browse — where a shelf ends > says "Loading…" for a page to come, not for the check that nothing follows
  - [+] ag-library-browse — Roon goes through a zone > names the album it plays or adds: its id dies when Roon opens the list again
  - [+] ag-library-browse — Roon goes through a zone > another zone is asked for the albums the one before did not give
  - [+] ag-library-browse — Roon goes through a zone > albums listed stay, and the reader among them: they are the same through every zone (0.01s)
  - [+] ag-library-browse — Roon goes through a zone > a zone change on another source reloads nothing
  - [+] ag-library-browse — Roon goes through a zone > a source and its zone arriving together load once
  - [+] ag-library-browse — Roon goes through a zone > without a zone nothing is asked, and the grid is emptied
  - [+] ag-library-browse — Roon goes through a zone > with a zone the albums are asked through it
  - [+] ag-library-browse — Roon goes through a zone > a page still out for the zone left is dropped when it answers
  - [+] ag-library-browse — Roon goes through a zone > the grid says to pick a zone, rather than showing the refusal
  - [+] ag-library-browse — Roon goes through a zone > with a zone the grid draws as before

**js/components/organisms/ag-library-manage.test.js**

  - [+] AgLibraryManage — its sections on each edition > with Pro: the accounts, the media servers, HQPlayer and the speakers, in that order
  - [+] AgLibraryManage — its sections on each edition > wraps each account in the key a "Sign in" card opens Manage on
  - [+] AgLibraryManage — its sections on each edition > on a Starter box: the same sections, the Pro ones behind padlocks, no card that calls the core
  - [+] AgLibraryManage — its sections on each edition > gives the accounts' padlocks the services' own marks
  - [+] AgLibraryManage — its sections on each edition > shows nothing of the Pro sections until the licence is read, the speakers at once
  - [+] AgLibraryManage — its sections on each edition > lists the speakers the box knows in their Manage mode: found and forgotten here
  - [+] AgLibraryManage — its sections on each edition > has no section for the connector of each engine: Outputs and Config set it
  - [+] AgLibraryManage — its head > is titled Manage, with nothing to refresh
  - [+] AgLibraryManage — its head > its back arrow asks the page to return to the tab it came from
  - [+] AgLibraryManage — the section asked for, brought under the bar > finds it by its key, and none when none is asked for
  - [+] AgLibraryManage — the section asked for, brought under the bar > is a block, whose growth the observer can see
  - [+] AgLibraryManage — the section asked for, brought under the bar > places on opening and when the section changes, not on every update
  - [+] AgLibraryManage — the section asked for, brought under the bar > places again each time it comes back on screen, on the same section too
  - [+] AgLibraryManage — the section asked for, brought under the bar > places nothing off screen, and lets go when it leaves the screen
  - [+] AgLibraryManage — kept mounted once opened, its cards read again when shown again > has its cards read their state again each time it comes back on screen
  - [+] AgLibraryManage — kept mounted once opened, its cards read again when shown again > not on its first showing, when mounting them has just read it
  - [+] AgLibraryManage — kept mounted once opened, its cards read again when shown again > nor when another section is asked for while it is on screen
  - [+] AgLibraryManage — kept mounted once opened, its cards read again when shown again > nor when it leaves the screen
  - [+] AgLibraryManage — kept mounted once opened, its cards read again when shown again > asks each card it holds that reads the core
  - [+] AgLibraryManage — kept mounted once opened, its cards read again when shown again > names every card it draws that reads the core, and only those

**js/components/organisms/ag-library-outputs.test.js**

  - [+] ag-library-outputs _activate > success → posts, re-fetches, no toast
  - [+] ag-library-outputs _activate > back on the box from a speaker: the tracks that did not follow are told
  - [+] ag-library-outputs _activate > not applied (backend raises) → surfaces the backend message, still re-fetches (0.03s)
  - [+] ag-library-outputs _activate > network error → toast with fallback message, re-fetch runs in finally
  - [+] ag-library-outputs _activate > clicking the already-active output is a no-op
  - [+] ag-library-outputs _activate > ignores clicks while a switch is already in flight
  - [+] ag-library-outputs _activate > MPD switch does not prompt for confirmation
  - [+] ag-library-outputs _activate > AirPlay switch confirms first, then posts when accepted
  - [+] ag-library-outputs _activate > AirPlay switch is aborted when the user cancels the confirm
  - [+] ag-library-outputs _activate > HQPlayer as the output > the box's own restarts to move: asked first, then posted when accepted
  - [+] ag-library-outputs _activate > HQPlayer as the output > declined: nothing is sent, and the connectors can be tapped again
  - [+] ag-library-outputs _activate > HQPlayer as the output > one on the network restarts nothing here: no question, the core answers
  - [+] ag-library-outputs _activate > tells the speakers' cards when MPD took the music back from one of them
  - [+] ag-library-outputs _activate > leaves the speakers alone when an input's receiver moves
  - [+] the engine the connectors steer, read from the source's kind > AG's queue (src_mpd) plays over MPD
  - [+] the engine the connectors steer, read from the source's kind > AG's queue (src_qobuz) plays over MPD
  - [+] the engine the connectors steer, read from the source's kind > AG's queue (src_radio) plays over MPD
  - [+] the engine the connectors steer, read from the source's kind > AG's queue (upnp:uuid:minim) plays over MPD
  - [+] the engine the connectors steer, read from the source's kind > AG's queue (upnp_renderer) plays over MPD
  - [+] the engine the connectors steer, read from the source's kind > AG's queue () plays over MPD
  - [+] the engine the connectors steer, read from the source's kind > an input steers its own receiver, by its steering name, and is named
  - [+] the engine the connectors steer, read from the source's kind > HQPlayer as the output steers HQPlayer, and is AG's queue
  - [+] the engine the connectors steer, read from the source's kind > Roon is offered its zones, whichever id names it
  - [+] the engine the connectors steer, read from the source's kind > waits for the sources' kinds before steering anything for src_shairport-sync
  - [+] the engine the connectors steer, read from the source's kind > waits for the sources' kinds before steering anything for src_qobuz
  - [+] the engine the connectors steer, read from the source's kind > waits for the sources' kinds before steering anything for upnp:uuid:minim
  - [+] the engine the connectors steer, read from the source's kind > waits for the sources' kinds before steering anything for 
  - [+] the engine the connectors steer, read from the source's kind > knows Roon and HQPlayer by their ids, before the kinds come
  - [+] the engine the connectors steer, read from the source's kind > posts the service of a streaming source as MPD's
  - [+] the player whose connectors they are, for AG's queue > is at rest the one the next play goes to, whatever the tab was opened for
  - [+] the player whose connectors they are, for AG's queue > is HQPlayer, the output, while the player shows its music or another source's
  - [+] the player whose connectors they are, for AG's queue > is the box's player while the player shows its music, HQPlayer switched on beside it
  - [+] the player whose connectors they are, for AG's queue > stays HQPlayer for the music it plays for another program, without being AG's output
  - [+] the player whose connectors they are, for AG's queue > names that player's own entry, which says PLAYING or PAUSED
  - [+] the player whose connectors they are, for AG's queue > leaves Roon, an input, and the wait for the kinds as they are
  - [+] the player whose connectors they are, for AG's queue > is as before with a core that does not say which is the output
  - [+] HQPlayer turned on or off, the tab open > off: the frame passes to the box's player, and a tap moves that one
  - [+] HQPlayer turned on or off, the tab open > on: where HQPlayer is set is read then, not before the core could say it
  - [+] HQPlayer turned on or off, the tab open > asks nothing more as states come, nor while hidden, nor during a switch asked for here
  - [+] HQPlayer turned on or off, the tab open > on, an HQPlayer on the network beside the box's player: the connectors stay the player's until it stops
  - [+] HQPlayer turned on or off, the tab open > stays with the box's player while a network speaker is chosen too: its switch lets the speaker go
  - [+] This box: the connectors > names a connector by the device it feeds, the connector under the name
  - [+] This box: the connectors > names one that feeds no device by its own label, its type and card under it
  - [+] This box: the connectors > frames the connector MPD is set on at rest, not only while a stream runs, with no word
  - [+] This box: the connectors > marks the connector of the input it is for
  - [+] This box: the connectors > marks the connector the box's own HQPlayer is set on, for HQPlayer as the output
  - [+] This box: the connectors > marks where a stream runs for HQPlayer through the NAA, not the idle hqplayerd's output
  - [+] This box: the connectors > marks none for that HQPlayer at rest, whoever plays on the box: AirPlay, Roon
  - [+] This box: the connectors > beside another program, which plays on the optical output > marks the one HQPlayer plays on, which its NAA holds, paused too
  - [+] This box: the connectors > beside another program, which plays on the optical output > marks none once HQPlayer has stopped, still shown paused for a while
  - [+] This box: the connectors > marks none while a network speaker plays AG's queue, and a tap brings it back
  - [+] This box: the connectors > keeps an input's mark while a network speaker plays AG's queue: it is not AG's
  - [+] This box: the connectors > follows whether a network speaker is the player's output
  - [+] This box: the connectors > reads where each engine plays with the connectors, in one request
  - [+] This box: the connectors > reads them again when the tab comes back on screen, not on its first render
  - [+] This box: the connectors > has its cards read their state again with them, at the same moments only
  - [+] opened from HQPlayer's logo in the top bar > brings HQPlayer's section under the bar, once its own outputs are drawn
  - [+] opened from HQPlayer's logo in the top bar > finds that section by the key it is drawn with
  - [+] opened from HQPlayer's logo in the top bar > leaves the page where it is when the tab is opened by itself, and lets go of it once hidden
  - [+] opened from HQPlayer's logo in the top bar > is a block, whose growth the observer can see, and lands it where Manage lands its own
  - [+] an output switched from another device, the tab open > moves the frame to it, with one reading (0.11s)
  - [+] an output switched from another device, the tab open > asks nothing while hidden, or while a switch asked for here runs: both read after (0.05s)
  - [+] an output switched from another device, the tab open > keeps the last reading asked for, when an older one answers after it (0.11s)
  - [+] an output switched from another device, the tab open > is no longer followed once the tab has left the page (0.05s)
  - [+] the word of the connector chosen: only while something plays through it > says PLAYING on the connector MPD is set on while MPD plays, and nothing on the others
  - [+] the word of the connector chosen: only while something plays through it > says PAUSED there while MPD is paused
  - [+] the word of the connector chosen: only while something plays through it > says nothing while another engine plays: AirPlay on the box is not AG's queue
  - [+] the word of the connector chosen: only while something plays through it > says nothing of a stopped engine, nor of an entry that names no state
  - [+] the word of the connector chosen: only while something plays through it > says PLAYING on an input's own connector while it receives
  - [+] the word of the connector chosen: only while something plays through it > says SWITCHING on the connector asked for, whatever plays
  - [+] the word of the connector chosen: only while something plays through it > hands HQPlayer's card what HQPlayer is doing
  - [+] what the tab holds besides the box > AG's queue: HQPlayer and the network speakers, moved from the Sources tab
  - [+] what the tab holds besides the box > names every card it draws for AG's queue among those it has read again
  - [+] what the tab holds besides the box > only chooses: no Re-scan, no Reload, and a line to Manage for a new speaker
  - [+] what the tab holds besides the box > the line under the speakers opens Manage on them
  - [+] what the tab holds besides the box > an input: its connectors only — a speaker plays AG's queue, not what a phone sends
  - [+] what the tab holds besides the box > HQPlayer behind its padlock on a Starter box, and nothing before the licence is read
  - [+] what the tab holds besides the box > under that padlock, the way to turn back on this box's own HQPlayer left off
  - [+] Roon: its zones > lists Roon's zones in place of the connectors, the chosen one passed on
  - [+] Roon: its zones > selects the zone chosen through the page, which stays on this tab
  - [+] Roon: its zones > shows Roon behind its padlock on a Starter box
  - [+] the outputs of a Pro source on a Starter box > leads a tap to the licence panel, and switches nothing
  - [+] the outputs of a Pro source on a Starter box > puts a padlock on each connector not chosen, none on the chosen one
  - [+] the outputs of a Pro source on a Starter box > says PLAYING on the chosen one, padlocked or not, while its engine plays
  - [+] the outputs of a Pro source on a Starter box > gives the cards that show the padlock the Pro tint, not the active one
  - [+] the outputs of a Pro source on a Starter box > lets the box's own player's connectors go free once HQPlayer plays no more
  - [+] the outputs of a Pro source on a Starter box > shows no padlock, and no word at rest, when the source is free
  - [+] the outputs of a Pro source on a Starter box > defaults to unlocked
  - [+] the outputs read again > says "Loading…" only while there is nothing to show
  - [+] before the sources' kinds have come > says "Loading…", with no connector and no speaker to tap
  - [+] before the sources' kinds have come > steers nothing on a tap
  - [+] before the sources' kinds have come > shows the connectors once they have come
  - [+] the output asked for, while the list is read again > says SWITCHING until the list has come back (0.05s)

**js/components/organisms/ag-library-page.test.js**

  - [+] ag-library-page — one home for the view mapping > the tab bar and _navigate agree on where "browse" goes for a UPnP source
  - [+] ag-library-page — one home for the view mapping > every path that opens the radio goes through that same home
  - [+] ag-library-page — one home for the view mapping > the Stats tab opens the listening history
  - [+] ag-library-page — one home for the view mapping > an unknown tab lands on the browse rather than nowhere
  - [+] ag-library-page — one home for the view mapping > a tab switch does not reload the browse — it keeps its grid and its scroll
  - [+] ag-library-page — one home for the view mapping > _navigate still reloads the browse — its callers arrive with a reason to
  - [+] ag-library-page — one home for the view mapping > _navigate reloads without asking the core to walk the source again
  - [+] ag-library-page — one home for the view mapping > the ↻ button is the one caller that does ask for it
  - [+] ag-library-page — one home for the view mapping > the ↻ handler ignores an event handed to it as its argument
  - [+] ag-library-page — one home for the view mapping > src_roon: an artist found opens on their page
  - [+] ag-library-page — one home for the view mapping > src_mono-sgen: an artist found opens on their page
  - [+] ag-library-page — one home for the view mapping > src_mpd: an artist found opens on their page
  - [+] ag-library-page — one home for the view mapping > src_qobuz: an artist found opens on their page
  - [+] ag-library-page — one home for the view mapping > a media server has no page for an artist
  - [+] ag-library-page — one home for the view mapping > a tab switch leaves artist mode
  - [+] ag-library-page — the sources-changed funnel > reloads the browse when the source list changes — the one signal an account change sends
  - [+] ag-library-page — the sources-changed funnel > after the source list is current, so the browse reads the new state, not the old
  - [+] ag-library-page — the browser of Roon's tree > is told whether it is on screen: mounted all along, it asks Roon nothing before
  - [+] ag-library-page — a media server opened again > has its browser ask again: it stays mounted, and may be showing an error
  - [+] ag-library-page — a media server opened again > not at a new address, which the browser asks for of itself
  - [+] ag-library-page — a media server opened again > nor when the view has not just been entered, or is another
  - [+] ag-library-page — a media server opened again > is browsed where it answers now, under the name it gives, once a scan has found it
  - [+] ag-library-page — a media server opened again > while no server is opened, another source is browsed, or the list has no address for it, nothing moves
  - [+] ag-library-page — switching to a media server from the banner > fetches the address and opens the browser, without posting a source
  - [+] ag-library-page — switching to a media server from the banner > leaves the view alone when the server is no longer known
  - [+] ag-library-page — adopting the source the CONTENT comes from > adopts the content source, not the transport carrying it
  - [+] ag-library-page — adopting the source the CONTENT comes from > takes the transport when nothing names a content source
  - [+] ag-library-page — adopting the source the CONTENT comes from > leaves the source alone when HQPlayer is driven from elsewhere
  - [+] ag-library-page — adopting the source the CONTENT comes from > opens the media server a UPnP stream comes from
  - [+] ag-library-page — adopting the source the CONTENT comes from > falls back to the transport when that server is no longer known
  - [+] ag-library-page — the banner speaks only for a source the screen is NOT showing > stays silent on the radio screen while a station plays
  - [+] ag-library-page — the banner speaks only for a source the screen is NOT showing > still speaks on the radio screen when something else plays
  - [+] ag-library-page — the banner speaks only for a source the screen is NOT showing > speaks when a station plays and the reader browses the local library
  - [+] ag-library-page — a dismissed banner stays dismissed > remembers which source was refused
  - [+] ag-library-page — a dismissed banner stays dismissed > does not raise the banner again for that source
  - [+] ag-library-page — a dismissed banner stays dismissed > lets the refusal lapse once another source plays
  - [+] ag-library-page — a dismissed banner stays dismissed > forgets the refusal when the screen catches up with what plays
  - [+] ag-library-page — what a review caught in the first fix > a sources-changed refresh never opens a media server
  - [+] ag-library-page — what a review caught in the first fix > stays silent on the radio screen while the browsed library plays
  - [+] ag-library-page — what a review caught in the first fix > does not adopt a renderer driven from outside
  - [+] ag-library-page — what a review caught in the first fix > keeps a refusal across Roon's two ids for one source
  - [+] ag-library-page — what the second review caught > hands the OUTPUTS view the transport, never the content source
  - [+] ag-library-page — what the second review caught > a live state never overwrites what the outputs view was given
  - [+] ag-library-page — what the second review caught > does not fall back onto a handle when the media server is unknown
  - [+] ag-library-page — what the second review caught > adopts the radio when the reader starts a station by hand
  - [+] ag-library-page — what the second review caught > stays silent after that, once the reader steps off the radio screen
  - [+] ag-library-page — the list views keep to a reading width > marks the queue, the sources, the outputs and the radio
  - [+] ag-library-page — the list views keep to a reading width > leaves the album grids and the browsers their whole width
  - [+] ag-library-page — the list views keep to a reading width > gives the content of the marked views a centred reading width
  - [+] ag-library-page — the list views keep to a reading width > leaves the tab bar where every view has it, so it does not move between views
  - [+] ag-library-page — the outputs view is bound to the transport > the template hands ag-library-outputs the transport, not the browsed source
  - [+] ag-library-page — the outputs view is bound to the transport > falls back to the browsed source before any state has arrived
  - [+] ag-library-page — the Outputs tab > its tab opens it
  - [+] ag-library-page — the Outputs tab > no button leads to it or out of it any more
  - [+] ag-library-page — the Outputs tab > is given the zone, the source list, and whether it is on screen
  - [+] ag-library-page — the Outputs tab > a Roon zone chosen there goes to the player, and the reader stays on the tab
  - [+] ag-library-page — the Outputs tab > a source picked in Sources still opens its browse
  - [+] ag-library-page — the Outputs tab > a switch of output leaves the reader on the tab: nothing sends them back to Sources
  - [+] ag-library-page — the Outputs tab > takes a zone chosen there through the picker's own handler
  - [+] ag-library-page — the outputs of a Pro source, on a Starter box > locks them while Roon is the source
  - [+] ag-library-page — the outputs of a Pro source, on a Starter box > leaves the box's own player free
  - [+] ag-library-page — the outputs of a Pro source, on a Starter box > leaves Roon free on a box with Pro, and while the licence is not read
  - [+] ag-library-page — what the third review caught > picking Roon offers Roon's zones, not the engine of whatever plays
  - [+] ag-library-page — what the third review caught > the same holds when the zone has to be fetched first
  - [+] ag-library-page — what the third review caught > a refresh does not replace the media server the reader is browsing
  - [+] ag-library-page — the Roon zone the reader picks goes to the player > a zone picked with Roon is posted with it
  - [+] ag-library-page — the Roon zone the reader picks goes to the player > under the other id Roon goes by too
  - [+] ag-library-page — the Roon zone the reader picks goes to the player > Roon picked without a zone names none, not the first one Roon lists (0.06s)
  - [+] ag-library-page — the Roon zone the reader picks goes to the player > another source carries no zone
  - [+] ag-library-page — the zone the page takes when the reader named none > the zone the player shows comes first, ahead of the first one listed
  - [+] ag-library-page — the zone the page takes when the reader named none > the zone chosen in AG comes ahead of the one the player shows
  - [+] ag-library-page — the zone the page takes when the reader named none > the player's zone is taken even before Roon's list holds it
  - [+] ag-library-page — the zone the page takes when the reader named none > its name comes from the list when the player state names none
  - [+] ag-library-page — the zone the page takes when the reader named none > without a zone in the player, a zone that plays comes first
  - [+] ag-library-page — the zone the page takes when the reader named none > a paused zone is no zone that plays: the first one listed stays the last resort
  - [+] ag-library-page — the zone the page takes when the reader named none > no zone at all when Roon lists none and the player shows none
  - [+] ag-library-page — the zone the page takes when the reader named none > a store that fails leaves no zone, and the switch still happens
  - [+] ag-library-page — the zone the page takes when the reader named none > the player's zone stays unposted: the reader did not pick it
  - [+] ag-library-page — the zone the page takes when the reader named none > the fullscreen player opening the outputs takes the same zone
  - [+] ag-library-page — the zone the page takes when the reader named none > the zones are asked afresh, not read from the store's list a minute old
  - [+] ag-library-page — the zone the page takes when the reader named none > arriving while Roon plays and the player names no zone, the page takes the one that plays
  - [+] ag-library-page — the zone the page takes when the reader named none > an arrival keeps a zone the reader picked
  - [+] ag-library-page — the zone the page takes when the reader named none > an arrival takes the zone the player names, without asking Roon's list
  - [+] ag-library-page — the zone the page takes when the reader named none > an arrival takes the zone chosen in AG, whatever the player shows
  - [+] ag-library-page — the zone the page takes when the reader named none > an arrival on another source takes no Roon zone: none chosen
  - [+] ag-library-page — the zone the page takes when the reader named none > an arrival on another source takes no Roon zone: one chosen before
  - [+] ag-library-page — a Roon zone chosen on another screen > is gone through here too, under its name, and chosen by nobody again
  - [+] ag-library-page — a Roon zone chosen on another screen > leaves the reader where they are
  - [+] ag-library-page — a Roon zone chosen on another screen > is the one that counts, not the one the player shows
  - [+] ag-library-page — a Roon zone chosen on another screen > followed where Roon is on screen: the library alone is Roon's
  - [+] ag-library-page — a Roon zone chosen on another screen > followed where Roon is on screen: the outputs alone are
  - [+] ag-library-page — a Roon zone chosen on another screen > followed where Roon is on screen: neither is
  - [+] ag-library-page — a Roon zone chosen on another screen > followed where Roon is on screen: nothing is browsed yet
  - [+] ag-library-page — a Roon zone chosen on another screen > no zone is chosen: the library keeps the one it goes through
  - [+] ag-library-page — a Roon zone chosen on another screen > a core that does not say: the library keeps the one it goes through
  - [+] ag-library-page — a Roon zone chosen on another screen > a zone tapped here is not undone by the states that still name the one before
  - [+] ag-library-page — a Roon zone chosen on another screen > nor the second of two taps by the state that names the first
  - [+] ag-library-page — a Roon zone chosen on another screen > nor a tap back on the zone left a moment ago
  - [+] ag-library-page — a Roon zone chosen on another screen > once the tap was heard, the next choice of another screen is followed
  - [+] ag-library-page — a Roon zone chosen on another screen > a tap heard, the zone goes by the name Roon gives it since: one tap
  - [+] ag-library-page — a Roon zone chosen on another screen > a tap heard, the zone goes by the name Roon gives it since: two, the last alone named by a state
  - [+] ag-library-page — a Roon zone chosen on another screen > a zone nobody tapped here ends the wait for a tap
  - [+] ag-library-page — a Roon zone chosen on another screen > the zone chosen already, tapped again, holds nothing back
  - [+] ag-library-page — a Roon zone chosen on another screen > a tap the core never heard of holds, until a zone is chosen
  - [+] ag-library-page — a Roon zone chosen on another screen > chosen again after another source, the same zone is a new choice
  - [+] ag-library-page — what the fourth review caught > a glance at the radio screen does not undo a Dismiss
  - [+] ag-library-page — what the fourth review caught > the refusal still lapses when the browsed source catches up
  - [+] ag-library-page — what the fifth review caught > the fullscreen Switch moves the outputs view, not the browsed source
  - [+] ag-library-page — what the fifth review caught > and the banner stays silent afterwards
  - [+] ag-library-page — what the fifth review caught > picking a media server moves the outputs view off the previous pick
  - [+] ag-library-page — what the fifth review caught > same when the banner opens that server
  - [+] ag-library-page — what the sixth review caught > a refresh refreshes the source list and adopts nothing
  - [+] ag-library-page — what the sixth review caught > the banner never offers a routing handle
  - [+] ag-library-page — what the seventh review caught > reads the address under the name the endpoint actually answers
  - [+] ag-library-page — what the seventh review caught > degrades to the transport against a core that predates content_source_id
  - [+] ag-library-page — what the seventh review caught > still refuses when the transport is a handle too
  - [+] ag-library-page — what the seventh review caught > the banner Switch leaves the outputs view where it was
  - [+] ag-library-page — what the seventh review caught > and the Dismiss button next to it still records the refusal
  - [+] ag-library-page — the outputs opened on a section, from HQPlayer's logo in the top bar > shows AG's outputs on that section, with Roon as the library's source too, and keeps that source
  - [+] ag-library-page — the outputs opened on a section, from HQPlayer's logo in the top bar > once the page shows them, not before
  - [+] ag-library-page — the outputs opened on a section, from HQPlayer's logo in the top bar > leaves the page where it is for the full-screen player, which names no section
  - [+] ag-library-page — the outputs opened on a section, from HQPlayer's logo in the top bar > closes the tab menu, open over the page when Library was already shown
  - [+] ag-library-page — the copy of its tab bar in the tab menu > a tab sent from the menu opens the library there
  - [+] ag-library-page — the copy of its tab bar in the tab menu > as the page's own bar would: the browse is not reloaded
  - [+] ag-library-page — the copy of its tab bar in the tab menu > the banner is left as it stands
  - [+] ag-library-page — the copy of its tab bar in the tab menu > and artist mode is left, as on the page's bar
  - [+] ag-library-page — the copy of its tab bar in the tab menu > a view still navigates as it did — the fullscreen player's buttons
  - [+] ag-library-page — the copy of its tab bar in the tab menu > says which tab its bar highlights, whatever the view
  - [+] ag-library-page — the copy of its tab bar in the tab menu > and which tabs the browsed source offers — five for the radio, the history and outputs kept
  - [+] ag-library-page — the copy of its tab bar in the tab menu > tells the menu when its bar changes, and only then
  - [+] ag-library-page — the copy of its tab bar in the tab menu > a change of source moves it too: the radio takes Browse and Search away
  - [+] ag-library-page — the copy of its tab bar in the tab menu > its styles keep the copy to its own height, sharing the width, and wrapping
  - [+] ag-library-page — the copy of its tab bar in the tab menu > a tab sent to a new line starts it at the left, only once the tabs wrapped
  - [+] ag-library-page — the copy of its tab bar in the tab menu > and they show it as a part of Library: a tray, set in, with smaller icons
  - [+] ag-library-page — the copy of its tab bar in the tab menu > marks the view shown as the column marks a swipe's target: an amber tint and a bar
  - [+] AgLibraryPage — what a Starter box browses > browses the box's music and the radio, and none of the Pro sources
  - [+] AgLibraryPage — what a Starter box browses > browses every source with Pro
  - [+] AgLibraryPage — what a Starter box browses > opens the licence panel when a Pro source is picked, and asks the core nothing
  - [+] AgLibraryPage — what a Starter box browses > asks for the media servers only once the licence opens them
  - [+] AgLibraryPage — what a Starter box browses > leaves a Pro source adopted before the verdict for what Starter browses
  - [+] AgLibraryPage — what a Starter box browses > …or for "Select a source" when what plays is Pro too
  - [+] AgLibraryPage — what a Starter box browses > stays on a Starter source when the verdict arrives
  - [+] AgLibraryPage — what a Starter box browses > asks for the media servers when the verdict opens them
  - [+] AgLibraryPage — what a Starter box browses > takes the outputs view off a Pro source adopted before the verdict
  - [+] AgLibraryPage — what a Starter box browses > leaves the outputs view on a Starter source, and on Roon with Pro
  - [+] ag-library-page — Refresh has MPD read the music folder first > ↻ goes through the browse's refresh(), not a bare reload
  - [+] ag-library-page — Refresh has MPD read the music folder first > only a source the core publishes as MPD has a folder to read again
  - [+] ag-library-page — Refresh has MPD read the music folder first > tells the browse whether its source reads a folder
  - [+] ag-library-page — Refresh has MPD read the music folder first > the top bar's ↻ turns, and says it is busy, while the browse refreshes
  - [+] ag-library-page — the sources-changed funnel reaches the Sources tab > has the Sources tab read its list again
  - [+] ag-library-page — the sources-changed funnel reaches the Sources tab > reaches the Sources tab mounted in the page, and nothing when there is none
  - [+] ag-library-page — Manage > is offered in the top bar of Sources and of Outputs, and nowhere else
  - [+] ag-library-page — Manage > opened from Sources, keeps Sources highlighted, and its back arrow returns there
  - [+] ag-library-page — Manage > opened from Outputs, keeps Outputs highlighted, and returns there
  - [+] ag-library-page — Manage > opens on the section a card or a line asks for
  - [+] ag-library-page — Manage > opens at its top from the top bar
  - [+] ag-library-page — Manage > asked again while open, keeps where it came from and moves to the section
  - [+] ag-library-page — Manage > stays Manage whatever the source browsed: the mappings are the browse's
  - [+] ag-library-page — Manage > mounts its cards on its first opening only: they ask the core for their state on mounting
  - [+] ag-library-page — Manage > keeps them once opened, hidden: a sign-in under way survives leaving it
  - [+] ag-library-page — Manage > is kept whichever way it was opened: every way in goes through _setView
  - [+] ag-library-page — Manage > is left by a tab of the bar, the highlighted one included
  - [+] ag-library-page — Manage > hears the requests of Sources and Outputs, and hands Sources the media servers

**js/components/organisms/ag-library-queue.test.js**

  - [+] ag-library-queue — source filter > _distinctOrigins dedups, preserves first-seen order, ignores empties
  - [+] ag-library-queue — source filter > single-source up-next is not "mixed" and offers no filter options
  - [+] ag-library-queue — source filter > mixed up-next defaults to showing every source, with All + one option per origin
  - [+] ag-library-queue — source filter > origins come from up-next only — a current-only origin is not a filter option
  - [+] ag-library-queue — source filter > filtering keeps only the chosen source and preserves real MPD positions
  - [+] ag-library-queue — source filter > a stale filter (its source gone from up-next) falls back to all for display
  - [+] ag-library-queue — source filter > _onFilterChange updates the active filter
  - [+] ag-library-queue — Clear respects the filter > _clear removes only the shown (filtered) items, not the whole queue
  - [+] ag-library-queue — Clear respects the filter > _clear with no filter clears every up-next item
  - [+] ag-library-queue — _load prunes a stale filter > drops a filter whose source is no longer up-next
  - [+] ag-library-queue — _load prunes a stale filter > keeps a filter whose source is still up-next
  - [+] ag-library-queue — truthful removal > _remove relays the refusal as a toast and re-syncs the list (0.02s)
  - [+] ag-library-queue — truthful removal > _remove stays silent on success
  - [+] ag-library-queue — truthful removal > _clear sweeps past failures and summarises them in ONE toast
  - [+] ag-library-queue — truthful removal > _clear stays silent when every removal succeeds
  - [+] ag-library-queue — a streaming track on a box without Pro > wears the Pro tint, and the padlock where its duration stood
  - [+] ag-library-queue — a streaming track on a box without Pro > can still be removed, by its button or by a swipe
  - [+] ag-library-queue — a streaming track on a box without Pro > is a track like any other on a box with Pro
  - [+] ag-library-queue — a streaming track on a box without Pro > is a track like any other while the licence is not read yet
  - [+] ag-library-queue — a streaming track on a box without Pro > is a track like any other for what a Starter box plays
  - [+] ag-library-queue — a streaming track on a box without Pro > is a track like any other from a core that does not mark its tracks
  - [+] ag-library-queue — a streaming track on a box without Pro > marks only the tracks it will skip in a mixed queue
  - [+] ag-library-queue — a streaming track on a box without Pro > marks the track playing when it is one
  - [+] ag-library-queue — a streaming track on a box without Pro > leads its padlock to the licence panel
  - [+] ag-library-queue — a streaming track on a box without Pro > does not open the panel at the end of a swipe
  - [+] ag-library-queue — a streaming track on a box without Pro > draws its padlock as a real button, in the padlock button's one style
  - [+] ag-library-queue — a streaming track on a box without Pro > gives that small mark a finger's room, without moving the row
  - [+] ag-library-queue — the list stays on screen while it is read again > says "Loading…" only while there is nothing to show
  - [+] ag-library-queue — the list stays on screen while it is read again > takes a removed track off at once, before the box answers, then reads the queue
  - [+] ag-library-queue — the list stays on screen while it is read again > a refused removal puts the track back, with the box's reason
  - [+] ag-library-queue — the list stays on screen while it is read again > drops the answer of a read that left before a removal
  - [+] ag-library-queue — the list stays on screen while it is read again > drops it too when it answers while the removal is still on its way
  - [+] ag-library-queue — the list stays on screen while it is read again > keeps out a track whose removal is still on its way from a reading started after it
  - [+] ag-library-queue — the list stays on screen while it is read again > keeps the tracks of a Clear out of a reading made during the sweep
  - [+] ag-library-queue — the list stays on screen while it is read again > keeps a Clear's track out of a reading that left before the box took it, answered after
  - [+] ag-library-queue — the list stays on screen while it is read again > keeps the newest read when an older one answers last
  - [+] ag-library-queue — the list stays on screen while it is read again > Clear takes the shown tracks off at once, and keeps the one playing
  - [+] ag-library-queue — the list stays on screen while it is read again > keys each row by its song id — a Roon row, which has none, by its position
  - [+] ag-library-queue — the list stays on screen while it is read again > lets go of what it shows for another queue, not between the box's own sources
  - [+] ag-library-queue — the list stays on screen while it is read again > drops a reading of the queue it has left, answering after the move
  - [+] ag-library-queue — the list stays on screen while it is read again > greys Refresh while its reading is out, and a second tap meanwhile reads nothing
  - [+] ag-library-queue — the list stays on screen while it is read again > wires the Refresh button to that reading
  - [+] ag-library-queue — the list stays on screen while it is read again > follows the player only while shown
  - [+] ag-library-queue — up next is what comes after the track playing > lists the tracks after the current one, and counts them alone
  - [+] ag-library-queue — up next is what comes after the track playing > lists every other track in random order, any of which can come next
  - [+] ag-library-queue — up next is what comes after the track playing > lists the whole queue when nothing is current
  - [+] ag-library-queue — up next is what comes after the track playing > goes on, when the queue repeats, with the tracks before the current one: they play again after the last
  - [+] ag-library-queue — up next is what comes after the track playing > lists the queue in its own order when it repeats in random order, or with nothing current (0.01s)
  - [+] ag-library-queue — up next is what comes after the track playing > still offers Clear when only played tracks are left, and Clear takes them
  - [+] ag-library-queue — moving a track by its handle > gives each row of the box's queue a handle — a real button
  - [+] ag-library-queue — moving a track by its handle > greys the handles in random order
  - [+] ag-library-queue — moving a track by its handle > wires the handle's gesture to the row's track, and off in random order
  - [+] ag-library-queue — moving a track by its handle > gives a Roon row none, the cover taking its column
  - [+] ag-library-queue — moving a track by its handle > lays the handle out in a column of its own, 44px to the finger, and nothing else
  - [+] ag-library-queue — moving a track by its handle > draws the handle's dots as Lucide does, for its svg's stroke to reach them
  - [+] ag-library-queue — moving a track by its handle > dropNeighbour — the track a dropped one lands beside > to the top: before the first, right after the current one
  - [+] ag-library-queue — moving a track by its handle > dropNeighbour — the track a dropped one lands beside > down past one
  - [+] ag-library-queue — moving a track by its handle > dropNeighbour — the track a dropped one lands beside > to the end: after the last
  - [+] ag-library-queue — moving a track by its handle > dropNeighbour — the track a dropped one lands beside > up past one
  - [+] ag-library-queue — moving a track by its handle > dropNeighbour — the track a dropped one lands beside > the last but one to the end
  - [+] ag-library-queue — moving a track by its handle > dropNeighbour — the track a dropped one lands beside > names a shown track: those a filter hides keep their places around it
  - [+] ag-library-queue — moving a track by its handle > dropNeighbour — the track a dropped one lands beside > names none when no other row is shown
  - [+] ag-library-queue — moving a track by its handle > movedItems — the queue as the box will hold it > moves the track before its neighbour and numbers every position again
  - [+] ag-library-queue — moving a track by its handle > movedItems — the queue as the box will hold it > moves the track after its neighbour, from above it or below it
  - [+] ag-library-queue — moving a track by its handle > movedItems — the queue as the box will hold it > leaves the queue alone for a track, or a neighbour, it does not hold
  - [+] ag-library-queue — moving a track by its handle > moves the track at once, before the box answers, then reads the queue
  - [+] ag-library-queue — moving a track by its handle > does nothing when dropped where it was
  - [+] ag-library-queue — moving a track by its handle > a refused move puts the track back, with the box's reason
  - [+] ag-library-queue — moving a track by its handle > when the queue repeats > moves a track that plays again after the last to the top: it plays next
  - [+] ag-library-queue — moving a track by its handle > when the queue repeats > moves a track to the end: it plays last, once the queue has started over
  - [+] ag-library-queue — moving a track by its handle > holds a reading back while a row is held, asks the box nothing, and reads once it is let go (0.05s)
  - [+] ag-library-queue — moving a track by its handle > holds back the answer of a reading that left before a row was taken
  - [+] ag-library-queue — moving a track by its handle > holds back a reading that left before a move: it would show the old order
  - [+] ag-library-queue — moving a track by its handle > asks the box nothing for a reading wanted while a move is on its way, and reads after it
  - [+] ag-library-queue — moving a track by its handle > tells a toggle of the random order, or of the repeat, as a change, for the list to follow it
  - [+] ag-library-queue — a tap on a track plays it > makes the cover and the words of a row of the box's queue one real button
  - [+] ag-library-queue — a tap on a track plays it > hears the click on the row: a mouse's, which the row's swipe sends to the row
  - [+] ag-library-queue — a tap on a track plays it > plays at a click on the cover or the words — a finger's, the keyboard's — once
  - [+] ag-library-queue — a tap on a track plays it > leaves the row's other buttons their clicks: the handle, the arrow that removes, the padlock
  - [+] ag-library-queue — a tap on a track plays it > leaves a Roon row's words as words, and plays nothing from it
  - [+] ag-library-queue — a tap on a track plays it > plays the track by its song id, then reads the queue (0.05s)
  - [+] ag-library-queue — a tap on a track plays it > plays nothing at the end of a swipe
  - [+] ag-library-queue — a tap on a track plays it > leads a locked track to the licence panel, as its padlock does
  - [+] ag-library-queue — a tap on a track plays it > says why it was not played, and reads again a queue that is no longer what plays
  - [+] ag-library-queue — a tap on a track plays it > says a play refused for want of Pro as the players do, the list left as it is
  - [+] ag-library-queue — the play/pause button of the track playing > is drawn in the block of the track playing
  - [+] ag-library-queue — the play/pause button of the track playing > shows Pause while the box plays, Play while it is paused
  - [+] ag-library-queue — the play/pause button of the track playing > reads the box's own player, whatever else plays
  - [+] ag-library-queue — the play/pause button of the track playing > is greyed in its place, and does nothing, while the player state is not known
  - [+] ag-library-queue — the play/pause button of the track playing > offers Play on a box whose player was stopped with a track still current
  - [+] ag-library-queue — the play/pause button of the track playing > stays greyed for a Roon zone that plays nothing: Roon is reached through what it plays
  - [+] ag-library-queue — the play/pause button of the track playing > takes the finger over 44px while drawn at 36, without moving anything
  - [+] ag-library-queue — the play/pause button of the track playing > sends the intent it shows, to the player of the queue
  - [+] ag-library-queue — the play/pause button of the track playing > turns at once, and holds until the box tells a change
  - [+] ag-library-queue — the play/pause button of the track playing > once the box has taken a tap that changes nothing > goes back to what the box says, after as long as the players believe one (Paused)
  - [+] ag-library-queue — the play/pause button of the track playing > once the box has taken a tap that changes nothing > goes back to what the box says, after as long as the players believe one (Playing)
  - [+] ag-library-queue — the play/pause button of the track playing > once the box has taken a tap that changes nothing > leaves the next tap its own time
  - [+] ag-library-queue — the play/pause button of the track playing > a second tap while the first is on its way does nothing
  - [+] ag-library-queue — the play/pause button of the track playing > refused for want of Pro: back to what the box says, with the reason
  - [+] ag-library-queue — the play/pause button of the track playing > declined by the device: back to what the box says, silently
  - [+] ag-library-queue — the play/pause button of the track playing > acts on the Roon zone shown, for a Roon queue
  - [+] ag-library-queue — the play/pause button of the track playing > leaves the full-screen player to the cover: the button plays and pauses, nothing else
  - [+] ag-library-queue — the cover of the track playing opens the full-screen player > makes the cover a real button, named for what it does
  - [+] ag-library-queue — the cover of the track playing opens the full-screen player > opens it on the box's own player, whatever else plays
  - [+] ag-library-queue — the cover of the track playing opens the full-screen player > opens it on the Roon zone shown, for a Roon queue
  - [+] ag-library-queue — the cover of the track playing opens the full-screen player > opens it on what it shows by itself while the player's state is not known
  - [+] ag-library-queue — the cover of the track playing opens the full-screen player > stays the cover in its 54px column: a flex button, no line box under it
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > is named after the output, and lists what follows the track playing
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > changes nothing but what plays: no handle, no removal, no Clear
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > a tap on a track plays it there > makes each row's cover and words the button that plays it
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > a tap on a track plays it there > plays it by its place in the list, naming the output, then reads the queue (0.05s)
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > a tap on a track plays it there > on a speaker too (0.05s)
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > a tap on a track plays it there > leads a locked track to the licence panel, as on the box's queue
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > a tap on a track plays it there > reads the queue again when the list shown is no longer what plays
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > a tap on a track plays it there > says the output's reason when it did not take the track, and reads the queue again
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > a tap on a track plays it there > plays nothing at a tap made while the previous one is on its way (0.05s)
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > a tap on a track plays it there > takes taps again after a refusal
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > knows a row by its id: a track that leaves takes its own row away, not the last one
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > tracks leave it without the music changing > reads the queue again
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > tracks leave it without the music changing > not while it is not shown
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > tracks leave it without the music changing > not for another queue
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > tracks leave it without the music changing > hears of it for as long as it is in the page
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > says when it cannot list what the output holds, rather than "Queue is empty"
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > names a track the output lists with no title "Unknown track", never a blank line
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > says "Queue is empty" for a list it knows to be empty
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > turns its play/pause button on the output that holds it
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > finds the speaker that holds the list whatever its kind (cast_renderer)
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > finds the speaker that holds the list whatever its kind (airplay_renderer)
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > the play button of a network speaker stopped with its list > plays it again (upnp_renderer)
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > the play button of a network speaker stopped with its list > plays it again (cast_renderer)
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > the play button of a network speaker stopped with its list > plays it again (airplay_renderer)
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > the play button of a network speaker stopped with its list > plays it again while the box plays something else
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > the play button of a network speaker stopped with its list > is greyed, and does nothing, while the speaker does not answer
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > the play button of a network speaker stopped with its list > is drawn again once the speaker answers, or no longer does
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > the play button of a network speaker stopped with its list > is not for a queue the speaker does not hold
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > the play button of a network speaker stopped with its list > leaves the cover to open the full-screen player on what it shows by itself
  - [+] ag-library-queue — a queue that plays elsewhere (HQPlayer, a network speaker) > reads HQPlayer's queue too when the library names HQPlayer's handle
  - [+] ag-library-queue — Roon without a zone > says to pick a zone rather than drawing an empty queue
  - [+] ag-library-queue — Roon without a zone > under the other id Roon goes by too
  - [+] ag-library-queue — Roon without a zone > with a zone, the queue is drawn as before
  - [+] ag-library-queue — Roon without a zone > src_roon: the core is asked nothing
  - [+] ag-library-queue — Roon without a zone > src_mono-sgen: the core is asked nothing
  - [+] ag-library-queue — Roon without a zone > with a zone, the queue is asked through it
  - [+] ag-library-queue — Roon without a zone > src_roon: the queue shown is the zone's, not the box's
  - [+] ag-library-queue — Roon without a zone > src_mono-sgen: the queue shown is the zone's, not the box's

**js/components/organisms/ag-library-radio.test.js**

  - [+] AbortController — race condition guard > creates a new AbortController on each call
  - [+] AbortController — race condition guard > aborts the previous controller when called a second time
  - [+] AbortController — race condition guard > ignores results from a cancelled request (signal.aborted guard)
  - [+] AbortController — race condition guard > clears loading flag after a successful non-aborted search
  - [+] AbortController — race condition guard > does not clear loading flag when the request is aborted
  - [+] search debounce — outbound politeness > waits long enough that ordinary typing does not query per keystroke
  - [+] search debounce — outbound politeness > cancels the pending timer before arming a new one
  - [+] leaving the Search tab > drops a debounce timer armed just before the tab switch
  - [+] leaving the Search tab > discards a search already in flight when the tab changes
  - [+] leaving the Search tab > lowers the loading flag the aborted search can no longer lower itself
  - [+] leaving the Search tab > tears the pending search down in the component itself
  - [+] leaving the Search tab > guards the search result write by view, as the sibling loaders do
  - [+] catalogue failures on membership actions > surfaces the catalogue reason when an add fails
  - [+] catalogue failures on membership actions > words a station that will not start with the radio play helper
  - [+] ag-library-radio — announcing a station that actually started > stays quiet when the station does not start (0.03s)
  - [+] ag-library-radio — announcing a station that actually started > shows the core's words when the start is refused for want of Pro: the box's own HQPlayer holding the DAC
  - [+] ag-library-radio — announcing a station that actually started > shows the core's words when the start is refused for want of Pro: a station that plays a streaming service's relay
  - [+] ag-library-radio — announcing a station that actually started > shows the core's words when the output cannot play: HQPlayer Embedded with no output chosen
  - [+] ag-library-radio — announcing a station that actually started > shows the core's words when the output cannot play: HQPlayer failing to start it, said first by the core
  - [+] ag-library-radio — announcing a station that actually started > announces the station once it plays
  - [+] ag-library-radio — asking before a station leaves a list > keeps a swiped station in My Live Radio when the user cancels
  - [+] ag-library-radio — asking before a station leaves a list > removes a swiped station from My Live Radio once confirmed
  - [+] ag-library-radio — asking before a station leaves a list > asks in Favorites too, naming Favorites, and removes only the favourite
  - [+] ag-library-radio — asking before a station leaves a list > keeps a swiped favourite when the user cancels
  - [+] ag-library-radio — asking before a station leaves a list > asks before "Remove from My Live Radio", and does nothing on cancel
  - [+] ag-library-radio — asking before a station leaves a list > removes from My Live Radio once "Remove" is confirmed
  - [+] ag-library-radio — asking before a station leaves a list > adds with the plus at once, without asking
  - [+] ag-library-radio — asking before a station leaves a list > leaves the star one touch for a catalogue station: no question
  - [+] ag-library-radio — asking before a station leaves a list > warns that a station added by hand loses its address when it leaves its last list
  - [+] ag-library-radio — asking before a station leaves a list > does not warn while the other list still holds the station
  - [+] ag-library-radio — asking before a station leaves a list > asks before the star erases a station added by hand, and keeps it on cancel
  - [+] ag-library-radio — asking before a station leaves a list > lets the star erase it once confirmed
  - [+] ag-library-radio — asking before a station leaves a list > leaves the star one touch for a station added by hand that My Live Radio still holds
  - [+] ag-library-radio — asking before a station leaves a list > stars at once, whatever the station
  - [+] the lossless filter > asks the core for lossless stations when the box is ticked
  - [+] the lossless filter > says the box is checking the streams while a lossless search runs
  - [+] the Halloween stations, on 31 October > offers neither the button nor the genre on another day
  - [+] the Halloween stations, on 31 October > offers a button above the search, and the genre among the others, on the day
  - [+] the Halloween stations, on 31 October > lists every station tagged halloween, whatever was typed or chosen before (0.05s)
  - [+] the Halloween stations, on 31 October > keeps the genre in the list while it is still chosen after midnight
  - [+] ag-library-radio — Edit station, from Favorites too, and in sight > opens the edit form in Favorites, filled with the station
  - [+] ag-library-radio — Edit station, from Favorites too, and in sight > draws no form in Favorites until Edit is tapped, and no Add there
  - [+] ag-library-radio — Edit station, from Favorites too, and in sight > saves an edit made in Favorites, then shows Favorites again
  - [+] ag-library-radio — Edit station, from Favorites too, and in sight > reloads My Live Radio after an edit made there
  - [+] ag-library-radio — Edit station, from Favorites too, and in sight > closes an open form when the tab changes: an Edit begun in Favorites stays there
  - [+] ag-library-radio — Edit station, from Favorites too, and in sight > brings the form into sight after each Edit, by taking its pane back to the top
  - [+] ag-library-radio — Edit station, from Favorites too, and in sight > moves nothing for Add, at the top already, nor where no pane scrolls
  - [+] ag-library-radio — Edit station, from Favorites too, and in sight > closes the form when its station leaves the list shown
  - [+] ag-library-radio — Edit station, from Favorites too, and in sight > keeps it open when the station leaves the other list only
  - [+] ag-library-radio — Edit station, from Favorites too, and in sight > leaves the next form open when a save succeeds after the reader moved on
  - [+] ag-library-radio — Edit station, from Favorites too, and in sight > lets a save that ends after the reader moved on leave the next form, and that tab, alone
  - [+] ag-library-radio — Edit station, from Favorites too, and in sight > closes the form it saved, and shows its failure, when the reader stayed

**js/components/organisms/ag-library-roon-browser.test.js**

  - [+] ag-library-roon-browser — a list longer than a page > is listed to its end as the reader nears it (1.83s)
  - [+] ag-library-roon-browser — a list longer than a page > opens a row of its first page once the rest is listed (0.55s)
  - [+] ag-library-roon-browser — a list longer than a page > drops the page that lands once the reader has opened a row (0.46s)
  - [+] ag-library-roon-browser — a list longer than a page > goes on in the list on screen when the answer to a move was lost (0.84s)
  - [+] ag-library-roon-browser — a place of its own in Roon's tree > asks Roon nothing before it is on screen, then once (0.05s)
  - [+] ag-library-roon-browser — a place of its own in Roon's tree > stays where the reader left it when it is shown again (0.14s)
  - [+] ag-library-roon-browser — a place of its own in Roon's tree > stays there for another zone too, on screen, and goes on through it (0.52s)
  - [+] ag-library-roon-browser — a place of its own in Roon's tree > stays there for another zone too, hidden, and goes on through it (0.57s)
  - [+] ag-library-roon-browser — a place of its own in Roon's tree > goes back to the top when Roon is chosen again after another source (0.06s)
  - [+] ag-library-roon-browser — a place of its own in Roon's tree > two browsers walk each its own way (0.11s)
  - [+] ag-library-roon-browser — where it says it is > follows the way in, back, and to the root (0.09s)
  - [+] ag-library-roon-browser — where it says it is > shows the top of the tree under its own name after Refresh (0.05s)
  - [+] ag-library-roon-browser — where it says it is > goes back from the list on screen, whatever Roon did of a move whose answer was lost (0.10s)
  - [+] ag-library-roon-browser — where it says it is > sends one move at a time: each starts from where the one before it ended (0.04s)
  - [+] ag-library-roon-browser — what Roon refuses > is said, and the list stays to try again from (0.91s)
  - [+] ag-library-roon-browser — what Roon refuses > a list Roon has closed: the tree is opened again from its top, with why (0.09s)
  - [+] ag-library-roon-browser — what Roon refuses > a list with nothing in it, closed too: Back is not a dead end (0.04s)
  - [+] ag-library-roon-browser — what Roon refuses > takes the place of a list there is none of yet, and lets the reader try again or leave (0.05s)
  - [+] ag-library-roon-browser — what Roon refuses > is asked for again when the browser is shown again (0.03s)
  - [+] ag-library-roon-browser — what Roon refuses > for a zone Roon no longer has, is asked again through the next one chosen (0.03s)
  - [+] ag-library-roon-browser — what Roon refuses > a list that comes once the tree was asked again, for another zone, changes nothing (0.03s)
  - [+] ag-library-roon-browser — what Roon refuses > a refusal that comes once the tree was asked again, for another zone, changes nothing (0.03s)
  - [+] ag-library-roon-browser — what Roon refuses > says a box that does not answer in the app's own words (0.03s)
  - [+] ag-library-roon-browser — its actions > plays, and opens the player (0.08s)
  - [+] ag-library-roon-browser — its actions > "Queue" says what was added, and goes back to the album as Roon does (0.08s)
  - [+] ag-library-roon-browser — its actions > "Add Next" says what was added, and goes back to the album as Roon does (0.08s)
  - [+] ag-library-roon-browser — its actions > takes one after the other, and Back then leaves the album (0.14s)
  - [+] ag-library-roon-browser — its actions > run without the phone hearing of it, is not run again by the next tap (0.12s)
  - [+] ag-library-roon-browser — its actions > leaves the reader where they went while it was on its way (0.09s)
  - [+] ag-library-roon-browser — its actions > refused once the reader has gone elsewhere, leaves them there too (0.09s)
  - [+] ag-library-roon-browser — its actions > are opened again for another zone: those of an album give way to its page (0.10s)
  - [+] ag-library-roon-browser — its actions > are opened again for another zone: those of a track give way to its page (0.10s)
  - [+] ag-library-roon-browser — its actions > wait for the browser to be shown again, and stay if their zone is the one chosen again (0.12s)
  - [+] ag-library-roon-browser — its actions > stay when Roon does not say where they came from: asked once (0.11s)
  - [+] ag-library-roon-browser — its actions > that come once another zone was chosen give way as well (0.08s)
  - [+] ag-library-roon-browser — its actions > are left all the same when the reader was leaving them, and Roon refused (0.10s)
  - [+] ag-library-roon-browser — its actions > running when another zone is chosen, end as ever: Roon is asked nothing more (0.09s)
  - [+] ag-library-roon-browser — its actions > names a track by its title, and an album whose title starts with "Play" too (0.15s)
  - [+] ag-library-roon-browser — its actions > starts a radio without opening the player, as before (0.08s)
  - [+] ag-library-roon-browser — its actions > refused, says why and opens no player (0.08s)
  - [+] ag-library-roon-browser — its actions > no longer there, brings the reader back to the top with why (0.08s)
  - [+] ag-library-roon-browser — its actions > runs one at a time (0.08s)
  - [+] ag-library-roon-browser — rows that open on nothing > "No Results" shows no chevron, and leaves the list as it is (0.04s)
  - [+] ag-library-roon-browser — rows that open on nothing > a title in the list, which Roon says is not to be tapped, asks nothing (0.02s)

**js/components/organisms/ag-library-search-source.test.js**

  - [+] ag-library-search — another source, on screen > is empty from the first drawing under the new source (0.12s)

**js/components/organisms/ag-library-search.test.js**

  - [+] ag-library-search — what a result is asked for by > sends the words that found it, not those typed since
  - [+] ag-library-search — where a HIGHRESAUDIO search goes > uses the ordinary search while no filter is set
  - [+] ag-library-search — where a HIGHRESAUDIO search goes > uses the filtered endpoint as soon as one is set
  - [+] ag-library-search — where a HIGHRESAUDIO search goes > answers with albums only, and empties the other two sections
  - [+] ag-library-search — where a HIGHRESAUDIO search goes > leaves the filters behind when the source does
  - [+] ag-library-search — where a HIGHRESAUDIO search goes > keeps the filters when the source did not change
  - [+] ag-library-search — where a HIGHRESAUDIO search goes > searches on a criterion alone, with the box left empty
  - [+] ag-library-search — where a HIGHRESAUDIO search goes > sends every criterion the form applied, under the core's own names
  - [+] ag-library-search — where a HIGHRESAUDIO search goes > searches a two-letter term, filtered or not
  - [+] ag-library-search — where a HIGHRESAUDIO search goes > does not send an order with nothing to arrange, and says why
  - [+] ag-library-search — where a HIGHRESAUDIO search goes > sends the order along once there is something to arrange
  - [+] ag-library-search — where a HIGHRESAUDIO search goes > drops the results when the form is cleared with an empty box
  - [+] ag-library-search — where a HIGHRESAUDIO search goes > keeps searching on the criteria when the box is emptied
  - [+] ag-library-search — where a HIGHRESAUDIO search goes > drops an answer that arrives after a newer search
  - [+] ag-library-search — where a HIGHRESAUDIO search goes > a filter change disarms the pending keystroke search
  - [+] ag-library-search — an account without a subscription > says where the purchases are instead of running a search that cannot answer
  - [+] ag-library-search — an account without a subscription > does not ask for the ★ Set its account is refused
  - [+] ag-library-search — an account without a subscription > leaves every other source alone — the flag only means something on HRA
  - [+] ag-library-search — an account without a subscription > reads the connection through the store when arriving on HRA
  - [+] ag-library-search — "Add to playlist" on an album result > marks a HIGHRESAUDIO album row
  - [+] ag-library-search — "Add to playlist" on an album result > not a track row: for a track, the full-screen player offers it
  - [+] ag-library-search — "Add to playlist" on an album result > marks a Qobuz album row too
  - [+] ag-library-search — "Add to playlist" on an album result > not on a source whose playlists the core cannot write
  - [+] ag-library-search — "Add to playlist" on an album result > asks the picker for the album, with what the row shows
  - [+] ag-library-search — a search that fails > shows the reason alone, not the rows found before — src_tidal
  - [+] ag-library-search — a search that fails > shows the reason alone, not the rows found before — src_highresaudio
  - [+] ag-library-search — a search that fails > leaves the rows of a newer search when an older one fails late
  - [+] ag-library-search — a search that fails > lets go of a search still out when there is nothing to ask — an order alone
  - [+] ag-library-search — a search that fails > lets go of a search still out when there is nothing to ask — an account without a subscription
  - [+] ag-library-search — a search that fails > lets go of a search still out when there is nothing to ask — Roon left without a zone
  - [+] ag-library-search — a search that fails > takes its reason with it on Cancel
  - [+] ag-library-search — a search that fails > takes its reason with it on emptying the box
  - [+] ag-library-search — a search that fails > takes its reason with it on clearing the advanced form
  - [+] ag-library-search — a search that fails > takes its reason with it on another source
  - [+] ag-library-search — another source is picked elsewhere > empties the search: src_tidal left for src_mpd
  - [+] ag-library-search — another source is picked elsewhere > empties the search: src_mpd left for src_qobuz
  - [+] ag-library-search — another source is picked elsewhere > empties the search: src_highresaudio left for src_tidal
  - [+] ag-library-search — another source is picked elsewhere > empties the search: src_tidal left for src_highresaudio
  - [+] ag-library-search — another source is picked elsewhere > empties the search: upnp:one left for upnp:two
  - [+] ag-library-search — another source is picked elsewhere > empties the search: src_mono-sgen left for src_mpd
  - [+] ag-library-search — another source is picked elsewhere > empties the search: src_mpd left for src_mono-sgen
  - [+] ag-library-search — another source is picked elsewhere > lets go of a search still out: nothing shows when it answers
  - [+] ag-library-search — another source is picked elsewhere > lets go of a search still out: nothing shows when it fails
  - [+] ag-library-search — another source is picked elsewhere > lets go of a filtered search still out — tens of seconds, on a cold one
  - [+] ag-library-search — another source is picked elsewhere > does not take the search made since for the one let go
  - [+] ag-library-search — another source is picked elsewhere > does not send what was typed for the source left
  - [+] ag-library-search — another source is picked elsewhere > keeps what was typed before the first source is known
  - [+] ag-library-search — another source is picked elsewhere > keeps the search when the source stays: the list of sources read again
  - [+] ag-library-search — another source is picked elsewhere > keeps the search for a zone picked under Roon's other name, rather than emptying
  - [+] ag-library-search — another source is picked elsewhere > asks nothing of Roon for a search made on another source
  - [+] ag-library-search — the Pro sources on a Starter box > marks the Pro sources with the padlock, and only them
  - [+] ag-library-search — the Pro sources on a Starter box > gives the locked chips the Pro tint, and only them
  - [+] ag-library-search — the Pro sources on a Starter box > marks nothing with Pro
  - [+] ag-library-search — the Pro sources on a Starter box > keeps the search when a Pro source is tapped, and opens the licence panel instead
  - [+] ag-library-search — the Pro sources on a Starter box > switches to a free source as before
  - [+] ag-library-search — Roon is searched through a zone > without a zone nothing is asked, and the search says to pick one
  - [+] ag-library-search — Roon is searched through a zone > with a zone the search goes through it
  - [+] ag-library-search — Roon is searched through a zone > a search refused for want of a zone is asked again once one is picked
  - [+] ag-library-search — Roon is searched through a zone > what was found stays for another zone, which a play then goes to
  - [+] ag-library-search — Roon is searched through a zone > typing over what was found is still asked, once
  - [+] ag-library-search — Roon is searched through a zone > a zone change disarms the typing still pending: the search is asked once
  - [+] ag-library-search — Roon is searched through a zone > nothing is asked on a zone change with no search standing
  - [+] ag-library-search — Roon is searched through a zone > a zone change on another source asks nothing
  - [+] ag-library-search — Roon is searched through a zone > src_roon: an artist found opens their albums
  - [+] ag-library-search — Roon is searched through a zone > src_mono-sgen: an artist found opens their albums
  - [+] ag-library-search — Roon is searched through a zone > src_mpd: an artist found opens their albums
  - [+] ag-library-search — Roon is searched through a zone > an artist found on a media server stays inert: it lists no albums by artist
  - [+] ag-library-search — Roon is searched through a zone > a search still out when the zone goes is dropped when it answers

**js/components/organisms/ag-library-sources.test.js**

  - [+] _playingFrom — the source, not the engine > lights the radio, not Local Library, while a station plays
  - [+] _playingFrom — the source, not the engine > lights qobuz rather than the engine it streams over
  - [+] _playingFrom — the source, not the engine > lights tidal rather than the engine it streams over
  - [+] _playingFrom — the source, not the engine > lights highresaudio rather than the engine it streams over
  - [+] _playingFrom — the source, not the engine > leaves a local file on Local Library — there the engine IS the source
  - [+] _playingFrom — the source, not the engine > lights an input on its own node
  - [+] _playingFrom — the source, not the engine > lights nothing when nothing is playing
  - [+] _playingFrom — the source, not the engine > lights nothing on an empty state
  - [+] a UPnP server is a source too, and must not be mistaken for the engine > lights the server the track came from
  - [+] a UPnP server is a source too, and must not be mistaken for the engine > never lights Local Library for a server this screen does not know
  - [+] a UPnP server is a source too, and must not be mistaken for the engine > names nothing when the backend could not identify the server
  - [+] a UPnP server is a source too, and must not be mistaken for the engine > uses the id, not the name, for two servers that share one
  - [+] several sources can diffuse at once > lights both, whichever one the player is following
  - [+] several sources can diffuse at once > lights both when the OTHER one started first
  - [+] several sources can diffuse at once > names each stream by its own content, not by the engine carrying it
  - [+] _withStatus — the status is derived, never stored > marks every playing card and no other
  - [+] _withStatus — the status is derived, never stored > keeps the node it was given
  - [+] _withStatus — the status is derived, never stored > marks a card paused when every entry naming it is
  - [+] _withStatus — the status is derived, never stored > reads the key back as a set, so a quiet tick re-renders nothing
  - [+] _pausedKeyFrom — in the player, paused > names a source whose entry is paused, by its content
  - [+] _pausedKeyFrom — in the player, paused > names none that plays on another engine at the same time: one playing is enough
  - [+] _pausedKeyFrom — in the player, paused > names none that is not in the player
  - [+] a core that does not send the type must not empty the screen > falls back to what the old filter meant, without its list of names
  - [+] a core that does not send the type must not empty the screen > keeps a routing handle out of both halves
  - [+] a core that does not send the type must not empty the screen > carries the two fields the fallback reads
  - [+] a core that does not send the type must not empty the screen > carries whether an input runs, for its card to read "Off"
  - [+] a core that does not send the type must not empty the screen > uses the type as soon as one entry carries it
  - [+] the list follows the live stream > takes an input switched off from the stream
  - [+] the list follows the live stream > drops the card of an input removed, and adds one installed
  - [+] the list follows the live stream > re-renders nothing for a tick that changes nothing the cards show
  - [+] the list follows the live stream > keeps its list when an event carries none
  - [+] the list follows the live stream > lets no cached snapshot replace a list already taken live
  - [+] the list follows the live stream > applies a forced read, which follows a connection and is fresh
  - [+] the list follows the live stream > takes the snapshot while nothing came live yet
  - [+] the list is split by type, not by a list of names > offers every browsable kind, including the radio
  - [+] the list is split by type, not by a list of names > keeps inputs out of the browsable half
  - [+] the list is split by type, not by a list of names > lists no routing handle: a renderer and HQPlayer carry no kind
  - [+] AgLibrarySources — the Pro sections on each edition > shows nothing of them, and asks nothing, until the licence is read
  - [+] AgLibrarySources — the Pro sections on each edition > shows what Pro offers on a Starter box: the padlocks, and no card that calls the core
  - [+] AgLibrarySources — the Pro sections on each edition > with Pro, a streaming service not signed in is a card that says so, in the order of the list
  - [+] AgLibrarySources — the Pro sections on each edition > with every service signed in, no card asks for it
  - [+] AgLibrarySources — the Pro sections on each edition > lists the media servers the page hands it, as cards to browse
  - [+] AgLibrarySources — the Pro sections on each edition > with no media server, says where one is added
  - [+] AgLibrarySources — the Pro sections on each edition > only chooses: no search, no Re-scan, nothing to swipe away
  - [+] AgLibrarySources — the Pro sections on each edition > asks the core nothing for the media servers: they are the page's
  - [+] AgLibrarySources — the Pro sections on each edition > keeps whether each source is Pro, as the core publishes it
  - [+] AgLibrarySources.reload — a change made in Manage > reads the list again past the cache: a cached answer is from before the change
  - [+] the screen read again after a connection changed > says "Loading…" only while there is nothing to show
  - [+] the screen read again after a connection changed > lists what plays, not where it plays: the outputs have a tab of their own
  - [+] the screen read again after a connection changed > names the source chosen "Selected source", and puts what the box receives last
  - [+] the screen read again after a connection changed > leaves out "Received by the box" when the box receives nothing
  - [+] the screen read again after a connection changed > hands the active card the zone to name, and no zone to choose

**js/components/organisms/ag-library-stats.test.js**

  - [+] ag-library-stats — with Pro > reads the summary of 30 days when shown, and draws its sections (0.31s)
  - [+] ag-library-stats — with Pro > the week is drawn from the summary, and left out when it brings none (0.22s)
  - [+] ag-library-stats — with Pro > asks the routes of the history, and nothing else (0.12s)
  - [+] ag-library-stats — with Pro > reads nothing while hidden, its settings included (0.02s)
  - [+] ag-library-stats — with Pro > while shown, reads again when what plays changes, and stops following once hidden (0.10s)
  - [+] ag-library-stats — with Pro > another period reads its own summary (0.09s)
  - [+] ag-library-stats — with Pro > an older answer never replaces a newer one (0.08s)
  - [+] ag-library-stats — with Pro > a period with nothing says so, and keeps the switch (0.01s)
  - [+] ag-library-stats — with Pro > a refused read is said, not drawn as an empty history (0.01s)
  - [+] ag-library-stats — with Pro > the switch or the erase reads the summary again (0.06s)
  - [+] ag-library-stats — with Pro > says at the top when the recording is off, and leads to the switch (0.08s)
  - [+] ag-library-stats — with Pro > says nothing while the box records (0.07s)
  - [+] ag-library-stats — with Pro > the genres that name nothing are named and greyed
  - [+] ag-library-stats — on a Starter box > reads no summary, shows the padlock, and keeps the recording (0.01s)
  - [+] ag-library-stats — on a Starter box > reads the summary as soon as a licence opens Pro, and follows the player from then (0.07s)
  - [+] ag-library-stats — before the licence is read > reads nothing and shows no padlock
  - [+] ag-stats-recording > shows the switch as the core has it, with what the history holds
  - [+] ag-stats-recording > switching writes, and announces it
  - [+] ag-stats-recording > a refused switch goes back, and says why — tapped for real
  - [+] ag-stats-recording > reads nothing while its view is hidden, and reads again each time it is shown
  - [+] ag-stats-recording > the erase asks first, and does nothing when cancelled
  - [+] ag-stats-recording > confirmed, it erases, reads the settings again and announces it
  - [+] ag-stats-recording > an empty history has nothing to erase

**js/components/organisms/ag-library-upnp-browser.test.js**

  - [+] ag-library-upnp-browser — an album or a playlist, whole > plays an album whole from its row, and opens the player (0.12s)
  - [+] ag-library-upnp-browser — an album or a playlist, whole > queues an album whole with "+", and says so, without leaving the list (0.04s)
  - [+] ag-library-upnp-browser — an album or a playlist, whole > names a playlist of the server a playlist (0.04s)
  - [+] ag-library-upnp-browser — an album or a playlist, whole > still opens the album on a tap of its row, playing nothing (0.05s)
  - [+] ag-library-upnp-browser — a track inside an album > plays the album from the track tapped: the ones after it follow (0.11s)
  - [+] ag-library-upnp-browser — a track inside an album > does the same from the track's Play button (0.07s)
  - [+] ag-library-upnp-browser — a track inside an album > adds that track alone with "+" (0.06s)
  - [+] ag-library-upnp-browser — a track inside an album > starts at the copy tapped when a playlist holds a track twice under one id (0.04s)
  - [+] ag-library-upnp-browser — a track inside an album > plays a track alone where the level is not an album — "[untagged]", a folder (0.04s)
  - [+] ag-library-upnp-browser — a level longer than a page > lists the rest as the reader nears the end, page after page (1.39s)
  - [+] ag-library-upnp-browser — a level longer than a page > lists the next pages on a tap of "Show more" past the rows that load on their own (5.23s)
  - [+] ag-library-upnp-browser — a level longer than a page > shows no sentinel for a level that fits in one page (0.05s)
  - [+] ag-library-upnp-browser — a level longer than a page > reads on while a server that gives no count hands out full pages (0.52s)
  - [+] ag-library-upnp-browser — a level longer than a page > drops a page that lands once the reader has opened something else (0.39s)
  - [+] ag-library-upnp-browser — a level longer than a page > asks a failing server again only when the reader scrolls, not in a loop (0.43s)
  - [+] ag-library-upnp-browser — a level that could not be read > is asked for again: the server may be on by now (0.07s)
  - [+] ag-library-upnp-browser — a level that could not be read > is the one asked for, however deep (0.08s)
  - [+] ag-library-upnp-browser — a level that could not be read > nothing is asked for while a level is on screen, or on its way (0.06s)
  - [+] ag-library-upnp-browser — two levels asked for in quick succession > keeps the level opened last when the one opened before answers after it (0.13s)

**js/components/organisms/ag-logs-escaping.test.js**

  - [+] ag-logs-modal > shows ">=" as ">=" (0.08s)
  - [+] ag-logs-modal > keeps markup in a message as text (0.01s)
  - [+] ag-log-viewer > shows ">=" as ">=" (0.03s)
  - [+] ag-log-viewer > keeps markup in a message as text

**js/components/organisms/ag-logs-modal.test.js**

  - [+] closing the logs modal > closes itself even when the handler is invoked by the modal
  - [+] closing the logs modal > does not close the modal element instead of itself
  - [+] closing the logs modal > still asks its host to close, for hosts that drive it themselves

**js/components/organisms/ag-manual-modal.test.js**

  - [+] ag-manual-modal > fallback chapters are structurally sound (unique ids, NN-prefix order, labels) (0.03s)
  - [+] ag-manual-modal > parseToc (live TOC from README.md) > parses numbered contents entries, including chapter 0, stripping label markup
  - [+] ag-manual-modal > parseToc (live TOC from README.md) > returns empty for markdown with no contents list
  - [+] ag-manual-modal > the trademark notice, once under each chapter > shows it under the chapter on screen (0.11s)
  - [+] ag-manual-modal > the trademark notice, once under each chapter > shows nothing when a chapter could not load (0.02s)
  - [+] ag-manual-modal > _loadToc (sidebar derived from the published README) > replaces the fallback with the parsed live TOC
  - [+] ag-manual-modal > _loadToc (sidebar derived from the published README) > keeps the fallback (and allows a retry) when the fetch fails
  - [+] ag-manual-modal > _loadToc (sidebar derived from the published README) > keeps the fallback when the README has no parsable contents list
  - [+] ag-manual-modal > starts closed
  - [+] ag-manual-modal > open() shows the modal and loads the default (first) chapter (0.01s)
  - [+] ag-manual-modal > open(id) loads the requested chapter (0.02s)
  - [+] ag-manual-modal > auto-loads a chapter when opened via the is-open property (not open()) (0.01s)
  - [+] ag-manual-modal > does not double-load: open() sets _loading so updated() skips the auto-load (0.02s)
  - [+] ag-manual-modal > fetches the right URL, renders via marked, and caches (no refetch)
  - [+] ag-manual-modal > de-duplicates concurrent loads of the same uncached chapter (single fetch)
  - [+] ag-manual-modal > shows an error state on a non-OK response and logs it (not swallowed)
  - [+] ag-manual-modal > shows an error state when the network throws (offline box)
  - [+] ag-manual-modal > the manual comes from the box, not from the internet > reads its chapters from the copy the box serves
  - [+] ag-manual-modal > the manual comes from the box, not from the internet > fetches a chapter and its figures from the box (0.01s)
  - [+] ag-manual-modal > the manual comes from the box, not from the internet > takes a page of the app served instead of a chapter for what it is
  - [+] ag-manual-modal > the manual comes from the box, not from the internet > offers the chapter on the website when the box cannot serve it (0.01s)
  - [+] ag-manual-modal > close() hides the modal
  - [+] ag-manual-modal > Escape closes an open modal but is ignored when closed
  - [+] ag-manual-modal > renders one TOC item per fallback chapter and the rendered chapter body (0.02s)
  - [+] ag-manual-modal > click handling (never navigate the host app away) > switches chapter in place for a tagged intra-manual link
  - [+] ag-manual-modal > click handling (never navigate the host app away) > passes the anchor for a tagged chapter+anchor link
  - [+] ag-manual-modal > click handling (never navigate the host app away) > scrolls for an in-page anchor without loading a chapter
  - [+] ag-manual-modal > click handling (never navigate the host app away) > leaves rewritten external links to the browser (no preventDefault, no in-modal load)
  - [+] ag-manual-modal > click handling (never navigate the host app away) > leaves mailto: links to the OS
  - [+] ag-manual-modal > click handling (never navigate the host app away) > ignores clicks that are not on a link
  - [+] ag-manual-modal > link rewriting (_rewriteLink / _enhanceHtml) > tags an intra-manual chapter link and points it at the published URL
  - [+] ag-manual-modal > link rewriting (_rewriteLink / _enhanceHtml) > carries the anchor on a chapter+anchor link
  - [+] ag-manual-modal > link rewriting (_rewriteLink / _enhanceHtml) > absolutises a sibling repo doc and opens it in a new tab
  - [+] ag-manual-modal > link rewriting (_rewriteLink / _enhanceHtml) > leaves in-page anchors and mailto untouched
  - [+] ag-manual-modal > link rewriting (_rewriteLink / _enhanceHtml) > is idempotent — a second pass does not re-rewrite a chapter link
  - [+] ag-manual-modal > link rewriting (_rewriteLink / _enhanceHtml) > absolutises a manual-relative image against the manual base, lazily
  - [+] ag-manual-modal > link rewriting (_rewriteLink / _enhanceHtml) > keeps absolute and data: image sources as authored (still lazy)
  - [+] ag-manual-modal > link rewriting (_rewriteLink / _enhanceHtml) > is idempotent — a second pass leaves an already-absolutised image unchanged
  - [+] ag-manual-modal > link rewriting (_rewriteLink / _enhanceHtml) > gives every table its own scroll container, keeping the <table> element
  - [+] ag-manual-modal > link rewriting (_rewriteLink / _enhanceHtml) > wraps each of several tables exactly once
  - [+] ag-manual-modal > link rewriting (_rewriteLink / _enhanceHtml) > is idempotent — re-enhancing does not nest a second wrapper
  - [+] ag-manual-modal > link rewriting (_rewriteLink / _enhanceHtml) > stamps GitHub-style slug ids (punctuation, duplicate dedup, unicode)
  - [+] ag-manual-modal > link rewriting (_rewriteLink / _enhanceHtml) > enhances at cache time: cached HTML already has ids, absolute lazy images
  - [+] ag-manual-modal > back to the top of a chapter > puts the button last in the reading pane, and leaves the pane out of the focus order (0.02s)
  - [+] ag-manual-modal > back to the top of a chapter > is not there while the window is closed
  - [+] ag-manual-modal > code blocks (colour, frame, copy button) > colours a block and frames it for its button (0.02s)
  - [+] ag-manual-modal > code blocks (colour, frame, copy button) > leaves a nocopy block coloured but unframed, so it never gets a button (0.02s)
  - [+] ag-manual-modal > code blocks (colour, frame, copy button) > is idempotent — re-enhancing does not nest a second frame
  - [+] ag-manual-modal > code blocks (colour, frame, copy button) > puts one named button with both icons on each framed block, once (0.04s)
  - [+] ag-manual-modal > code blocks (colour, frame, copy button) > routes a click anywhere on the button to the copy (0.04s)
  - [+] ag-manual-modal > code blocks (colour, frame, copy button) > copies the block without its trailing newline, then confirms (0.02s)
  - [+] ag-manual-modal > code blocks (colour, frame, copy button) > says so when the clipboard refuses, instead of confirming (0.02s)

**js/components/organisms/ag-mobile-pipeline.test.js**

  - [+] ag-mobile-pipeline data acquisition > requests the pipeline exactly once, then listens
  - [+] ag-mobile-pipeline data acquisition > reads it from the page's newest pipeline, which the diagram beside it shares
  - [+] ag-mobile-pipeline data acquisition > never polls the pipeline endpoint again, however long the tab stays open
  - [+] ag-mobile-pipeline data acquisition > takes its updates from the SSE event instead
  - [+] ag-mobile-pipeline data acquisition > never polls the steering, however long the tab stays open
  - [+] ag-mobile-pipeline data acquisition > reads the steering again when a service moves to another output — and only then
  - [+] ag-mobile-pipeline data acquisition > keeps the newer pipeline when an older one comes after it
  - [+] ag-mobile-pipeline data acquisition > stops listening and polling once disconnected
  - [+] ag-mobile-pipeline data acquisition > survives a failing backend without leaving the tab on the loader
  - [+] an empty signal path explains itself > names the output it found when the described chain does not mention it
  - [+] an empty signal path explains itself > puts what is playing next to what is declared
  - [+] an empty signal path explains itself > names the box, not the whole chain, when its outputs are missing
  - [+] an empty signal path explains itself > says the route could not be traced when music plays and nothing is undeclared
  - [+] an empty signal path explains itself > says something plain when everything matches but nothing is playing
  - [+] an empty signal path explains itself > explains instead of drawing nothing when no device is active
  - [+] what the panel says is declared > names the box when only its own outputs are missing
  - [+] what the panel says is declared > lists the declared outputs when there are some
  - [+] a card names where the audio comes from, not just what carries it > reads the provider from the player state, which the pipeline does not carry
  - [+] a card names where the audio comes from, not just what carries it > prefers the server or station name over the generic word
  - [+] a card names where the audio comes from, not just what carries it > joins HQPlayer across the two ids the sides use for it
  - [+] a card names where the audio comes from, not just what carries it > joins a network speaker across its two ids too (src_cast_renderer)
  - [+] a card names where the audio comes from, not just what carries it > joins a network speaker across its two ids too (src_upnp_renderer)
  - [+] a card names where the audio comes from, not just what carries it > joins a network speaker across its two ids too (src_airplay_renderer)
  - [+] a card names where the audio comes from, not just what carries it > draws a speaker AG sends to apart from the box's own receiver (src_airplay_renderer)
  - [+] a card names where the audio comes from, not just what carries it > draws a speaker AG sends to apart from the box's own receiver (src_upnp_renderer)
  - [+] a card names where the audio comes from, not just what carries it > draws a speaker AG sends to apart from the box's own receiver (src_cast_renderer)
  - [+] a card names where the audio comes from, not just what carries it > stays quiet when the provider would only repeat the transport
  - [+] a card names where the audio comes from, not just what carries it > stays quiet when the two pills merely word the same thing differently
  - [+] a card names where the audio comes from, not just what carries it > stays quiet for an origin that names no provider at all
  - [+] a card names where the audio comes from, not just what carries it > says nothing rather than guessing when the player knows no origin
  - [+] HQPlayer's card names its track, which only the player knows > the track, where it comes from, and the line the player shows: the box's own
  - [+] HQPlayer's card names its track, which only the player knows > the track, where it comes from, and the line the player shows: one that streams to its NAA
  - [+] HQPlayer's card names its track, which only the player knows > follows the track, the pause and the volume
  - [+] HQPlayer's card names its track, which only the player knows > driven from its own remote, it tells no title: its format and its volume are said
  - [+] HQPlayer's card names its track, which only the player knows > a service the pipeline names a track of keeps that one
  - [+] reading the player stream costs the box nothing > joins the stream the mini player already holds open, without a request
  - [+] reading the player stream costs the box nothing > ignores a tick that changes nothing, instead of re-rendering the tab
  - [+] reading the player stream costs the box nothing > ignores the bitrate of a radio, which moves at every read
  - [+] reading the player stream costs the box nothing > does take the change when the track moves to another provider
  - [+] reading the player stream costs the box nothing > lets go of the stream when the tab is left
  - [+] a service moved to another output > back on the box from a speaker: the tracks that did not follow are told
  - [+] a service moved to another output > AirPlay, asked first > says nothing to the core until the answer, then moves it once
  - [+] a service moved to another output > AirPlay, asked first > declined: nothing is sent, and the outputs can be tapped again
  - [+] a service moved to another output > AirPlay, asked first > and the box's own HQPlayer, which restarts too, in its own words
  - [+] a service moved to another output > onto the output it is on already > the tap is ignored: airplay
  - [+] a service moved to another output > onto the output it is on already > the tap is ignored: hqplayerd
  - [+] a service moved to another output > onto the output it is on already > one marked while the service's own is not known is taken: it may be elsewhere
  - [+] a service moved to another output > onto the output it is on already > MPD's is sent as before: it moves without a cut
  - [+] a service moved to another output > refused by the box: the reason is told, and the outputs are read again (0.02s)
  - [+] a card writes the format MPD plays > shows the line the core composed, the one the player shows
  - [+] a card writes the format MPD plays > names a CD, which the streamer block could not: it has no codec
  - [+] a card writes the format MPD plays > writes it from the streamer block when the core composed none: 24 bits, 96000 Hz
  - [+] a card writes the format MPD plays > writes it from the streamer block when the core composed none: 16 bits, 44100 Hz
  - [+] a card writes the format MPD plays > writes it from the streamer block when the core composed none: undefined bits, 44100 Hz
  - [+] a card writes the format Roon plays, the player's line > writes what the player does: 44.1kHz
  - [+] a card writes the format Roon plays, the player's line > writes what the player does: 16bit | 44.1kHz
  - [+] a card writes the format Roon plays, the player's line > writes what the player does: ALAC | 16bit | 44.1kHz
  - [+] a card writes the format Roon plays, the player's line > writes a DSD as the player does
  - [+] a card writes the format Roon plays, the player's line > writes nothing while the core names nothing
  - [+] a card writes the format Roon plays, the player's line > leaves the other players written from their block
  - [+] the line under a card's track > says what is known: {"state":"playing","format":"ALAC | 16bit | 44.1kHz","volume":35}
  - [+] the line under a card's track > says what is known: {"state":"playing","format":null,"volume":35}
  - [+] the line under a card's track > says what is known: {"state":"paused","format":null,"volume":null}
  - [+] the line under a card's track > says what is known: {"format":"44.1kHz","volume":null}
  - [+] the line under a card's track > says what is known: {"format":null,"volume":0}
  - [+] the line under a card's track > is not drawn with nothing to say
  - [+] the line under a card's track > marks what plays, and dims what is paused
  - [+] each stream has its own track and its own chain > shows what Roon plays in another room, and its way there
  - [+] each stream has its own track and its own chain > keeps the line of a track whose format Roon has not named yet
  - [+] each stream has its own track and its own chain > offers none of the box's outputs for it: it plays on none
  - [+] each stream has its own track and its own chain > starts it from the server your chain describes, when Roon runs there
  - [+] each stream has its own track and its own chain > shows the room alone when nothing says where Roon plays from
  - [+] each stream has its own track and its own chain > keeps two streams apart: the box's hi-fi for one, the other room for the other
  - [+] each stream has its own track and its own chain > shows what Roon plays on the box, through the service that receives it there
  - [+] each stream has its own track and its own chain > keeps Roon's two streams apart: the zone chosen, and what this box plays beside it
  - [+] each stream has its own track and its own chain > gives a network speaker its own chain too, and not to what plays on the box
  - [+] each stream has its own track and its own chain > leaves the box out of the way of a speaker that fetches its track itself

**js/components/organisms/ag-modal.test.js**

  - [+] the Escape listener > is installed while the modal is shown
  - [+] the Escape listener > is removed when the modal is hidden
  - [+] the Escape listener > is removed when the modal is torn out of the DOM while still shown
  - [+] the Escape listener > survives being disconnected without ever having been shown
  - [+] the Escape listener > is not installed at all when escape-close is refused
  - [+] the dialog's accessible name > is its title
  - [+] the dialog's accessible name > goes with an empty title

**js/components/organisms/ag-network-test.test.js**

  - [+] AgNetworkTest.disconnectedCallback — jitterChart destroy (Fix P2) > destroys _jitterChart when component is disconnected (0.08s)
  - [+] AgNetworkTest.disconnectedCallback — jitterChart destroy (Fix P2) > does not throw when _jitterChart is null
  - [+] the jitter chart > draws itself again in the colours of the mode a switch puts in force (0.15s)
  - [+] the jitter chart > redraws on a theme change and on a light/dark switch alike (0.04s)
  - [+] the jitter chart > draws one bar per second of the run, in the theme's network colour
  - [+] the servers suggested under the field > keep only a server the core took: one it refuses (422) is not suggested again

**js/components/organisms/ag-now-playing-fullscreen.test.js**

  - [+] AgNowPlayingFullscreen — auto-follow (_applyState) > auto-follows when the backend switches to a new active source
  - [+] AgNowPlayingFullscreen — auto-follow (_applyState) > does not reconnect SSE when source_id already matches targetSourceId
  - [+] AgNowPlayingFullscreen — auto-follow (_applyState) > does not auto-follow when playing is false
  - [+] AgNowPlayingFullscreen — auto-follow (_applyState) > auto-follows across multiple source changes
  - [+] AgNowPlayingFullscreen — auto-follow (_applyState) > _switchSource sets userOverride and updates targetSourceId
  - [+] AgNowPlayingFullscreen — auto-follow (_applyState) > _switchSource is a no-op when already on the target source
  - [+] AgNowPlayingFullscreen — auto-follow (_applyState) > respects override — does not auto-follow after manual navigation
  - [+] AgNowPlayingFullscreen — auto-follow (_applyState) > override is not lifted while user-chosen source is still playing
  - [+] AgNowPlayingFullscreen — auto-follow (_applyState) > lifts override and auto-follows when user-chosen source stops playing
  - [+] AgNowPlayingFullscreen — auto-follow (_applyState) > lifts override and follows new active after chosen source stops
  - [+] AgNowPlayingFullscreen — auto-follow (_applyState) > SSE reconnects once when override is lifted and source switches
  - [+] AgNowPlayingFullscreen — auto-follow (_applyState) > immediately follows new source when override is lifted on a playing:false tick
  - [+] AgNowPlayingFullscreen — auto-follow (_applyState) > does not crash when override lifts and no source is playing
  - [+] AgNowPlayingFullscreen — _rendererActive + signal path (outputs[]-based) > rendererActive: true when an active renderer output is present
  - [+] AgNowPlayingFullscreen — _rendererActive + signal path (outputs[]-based) > rendererActive: false when the renderer entry is inactive (unreachable)
  - [+] AgNowPlayingFullscreen — _rendererActive + signal path (outputs[]-based) > rendererActive: false with local-only outputs
  - [+] AgNowPlayingFullscreen — _rendererActive + signal path (outputs[]-based) > rendererActive: false when no outputs yet
  - [+] AgNowPlayingFullscreen — _rendererActive + signal path (outputs[]-based) > hasSignal: true with non-empty signal_path
  - [+] AgNowPlayingFullscreen — _rendererActive + signal path (outputs[]-based) > hasSignal: true with output_label only
  - [+] AgNowPlayingFullscreen — _rendererActive + signal path (outputs[]-based) > hasSignal: false with empty path and no label
  - [+] AgNowPlayingFullscreen — _rendererActive + signal path (outputs[]-based) > signal path shown when renderer inactive and signal present
  - [+] AgNowPlayingFullscreen — _rendererActive + signal path (outputs[]-based) > signal path shown when no renderer and signal present
  - [+] AgNowPlayingFullscreen — _rendererActive + signal path (outputs[]-based) > renderer step present in signal_path when renderer active (backend enrichment)
  - [+] AgNowPlayingFullscreen — _rendererActive + signal path (outputs[]-based) > idle renderer badge shown when renderer active but signal_path is empty
  - [+] AgNowPlayingFullscreen — _rendererActive + signal path (outputs[]-based) > idle renderer badge NOT shown when renderer inactive and no signal
  - [+] AgNowPlayingFullscreen — _nextTrack cleared on renderer disconnect > _nextTrack set from renderer queue when connected
  - [+] AgNowPlayingFullscreen — _nextTrack cleared on renderer disconnect > _nextTrack set to null when queue_next_title is null
  - [+] AgNowPlayingFullscreen — _nextTrack cleared on renderer disconnect > _nextTrack cleared when renderer disconnects
  - [+] AgNowPlayingFullscreen — _nextTrack cleared on renderer disconnect > _nextTrack cleared when renderer is bypassed
  - [+] AgNowPlayingFullscreen — _nextTrack cleared on renderer disconnect > _nextTrack not touched when renderer is connected but queue_total is null
  - [+] AgNowPlayingFullscreen — _coverErrorToken reset on track/source change > cover error token cleared when track title changes
  - [+] AgNowPlayingFullscreen — _coverErrorToken reset on track/source change > cover error token cleared when source changes
  - [+] AgNowPlayingFullscreen — _coverErrorToken reset on track/source change > cover error token preserved when same track and source
  - [+] AgNowPlayingFullscreen — _coverErrorToken reset on track/source change > cover error token null when no error was set
  - [+] AgNowPlayingFullscreen — _coverErrorToken reset on track/source change > cover error token cleared when title changes to null (track ends)
  - [+] AgNowPlayingFullscreen — track number badge (tnLabel) > formats track 5 as A1 · TRACK 05
  - [+] AgNowPlayingFullscreen — track number badge (tnLabel) > formats track 10 as A1 · TRACK 10 (ceiling boundary: last track of side A)
  - [+] AgNowPlayingFullscreen — track number badge (tnLabel) > formats track 11 as A2 · TRACK 11 (next vinyl side)
  - [+] AgNowPlayingFullscreen — track number badge (tnLabel) > returns null when track_number is null (backend did not populate it)
  - [+] AgNowPlayingFullscreen — track number badge (tnLabel) > returns null when track_number is absent from the state object
  - [+] AgNowPlayingFullscreen — track number badge (tnLabel) > returns null when state is null (nothing playing)
  - [+] AgNowPlayingFullscreen — Up next from PlayerState.queue_next > renderer cast: up-next comes from state.queue_next, no fetch
  - [+] AgNowPlayingFullscreen — Up next from PlayerState.queue_next > renderer cast at end of queue: up-next cleared, no fetch
  - [+] AgNowPlayingFullscreen — Up next from PlayerState.queue_next > local playback: falls back to the queue fetch
  - [+] AgNowPlayingFullscreen — Up next from PlayerState.queue_next > a local item shown while a cast runs elsewhere keeps its own queue
  - [+] AgNowPlayingFullscreen — Up next from PlayerState.queue_next > a state without played_on falls back to the local path
  - [+] AgNowPlayingFullscreen — control body routing handle > sends the displayed state control_id when it matches the target
  - [+] AgNowPlayingFullscreen — control body routing handle > does not send a mismatched handle after a source switch
  - [+] AgNowPlayingFullscreen — control body routing handle > sends control_id with no explicit target (active-source control)
  - [+] AgNowPlayingFullscreen — output error > reads the error from the ACTIVE output entry
  - [+] AgNowPlayingFullscreen — output error > ignores an error on an inactive output
  - [+] AgNowPlayingFullscreen — output error > no error in the normal case
  - [+] AgNowPlayingFullscreen — output error > a busy device gets an actionable plain-language label
  - [+] AgNowPlayingFullscreen — output error > any other failure falls back to a generic label
  - [+] AgNowPlayingFullscreen — output error > a track MPD could not reach is said of the track, not of the output
  - [+] fullscreen — Up next source selection > uses the renderer queue when the displayed item IS the cast
  - [+] fullscreen — Up next source selection > does NOT use it for another source while a cast runs elsewhere
  - [+] fullscreen — Up next source selection > falls back to source_id when control_id is absent
  - [+] fullscreen — Up next source selection > is false for a plain local source with no outputs listed
  - [+] AgNowPlayingFullscreen — volume in flight (real _control) > shows the level asked for at once, and remembers what to hold
  - [+] AgNowPlayingFullscreen — volume in flight (real _control) > ignores a level the finger already left, then releases on the target
  - [+] AgNowPlayingFullscreen — volume in flight (real _control) > restores the previous level when the output REFUSES it
  - [+] AgNowPlayingFullscreen — volume in flight (real _control) > does NOT roll back on a network error — the level may well have taken (0.04s)
  - [+] AgNowPlayingFullscreen — volume in flight (real _control) > an older command failing does not undo a newer one
  - [+] the badge agrees with the mini player it is opened from > never resolves a badge with the name thrown away
  - [+] the badge agrees with the mini player it is opened from > uses the shared resolver, so both screens answer from one rule
  - [+] AgNowPlayingFullscreen — "Add to playlist" for the track playing now > is offered for a HIGHRESAUDIO track the box can name (0.03s)
  - [+] AgNowPlayingFullscreen — "Add to playlist" for the track playing now > is offered for a Qobuz track the box can name
  - [+] AgNowPlayingFullscreen — "Add to playlist" for the track playing now > is not offered for a purchase
  - [+] AgNowPlayingFullscreen — "Add to playlist" for the track playing now > is not offered for a track the box cannot name
  - [+] AgNowPlayingFullscreen — "Add to playlist" for the track playing now > is not offered for another service
  - [+] AgNowPlayingFullscreen — "Add to playlist" for the track playing now > is not offered for the music on the box
  - [+] AgNowPlayingFullscreen — "Add to playlist" for the track playing now > keeps the title lines stacked beside the button
  - [+] AgNowPlayingFullscreen — "Add to playlist" for the track playing now > hands the picker the track on screen, id included
  - [+] AgNowPlayingFullscreen — a phone on its side > takes the wide screen's two columns from 560 px wide, and keeps one column under
  - [+] AgNowPlayingFullscreen — a phone on its side > sizes the cover, or the meter, by the height left under it, and leaves the other column its width
  - [+] AgNowPlayingFullscreen — a phone on its side > keeps the meter in the cover's square, its dials fitted in it
  - [+] AgNowPlayingFullscreen — a phone on its side > keeps the header and the columns clear of the notch, on the spacing scale
  - [+] AgNowPlayingFullscreen — a phone on its side > keeps a long title to two lines; the album keeps a share of the artist's line
  - [+] AgNowPlayingFullscreen — a phone on its side > ends the output's label with an ellipsis when its card is narrow
  - [+] AgNowPlayingFullscreen — a phone on its side > lets "Next" and the output share a line where the area is wide enough
  - [+] AgNowPlayingFullscreen — a phone on its side > narrower, moves "Next" under the cover, on one line whose height the cover gives up
  - [+] AgNowPlayingFullscreen — a phone on its side > hides the copy under the cover everywhere else
  - [+] AgNowPlayingFullscreen — a phone on its side > leaves a phone held upright as it was
  - [+] AgNowPlayingFullscreen — two columns on a wide screen > lays the player out as a grid of a cover column and a column beside it
  - [+] AgNowPlayingFullscreen — two columns on a wide screen > gives the cover the left column, centred on the height
  - [+] AgNowPlayingFullscreen — two columns on a wide screen > puts everything else in one block in the right column, the format strip included
  - [+] AgNowPlayingFullscreen — two columns on a wide screen > centres that column on the cover whatever it holds — no count of rows
  - [+] AgNowPlayingFullscreen — two columns on a wide screen > leaves a phone held upright as it was: the block is no box
  - [+] AgNowPlayingFullscreen — two columns on a wide screen > holds every part beside the cover in that block, and not the cover (0.08s)
  - [+] AgNowPlayingFullscreen — a live station has no progress to show > turns the bar into a Live marker for a radio station
  - [+] AgNowPlayingFullscreen — a live station has no progress to show > keeps the bar for a track
  - [+] AgNowPlayingFullscreen — a live station has no progress to show > tells the transport controls a station plays live (0.01s)
  - [+] AgNowPlayingFullscreen — a live station has no progress to show > leaves the transport controls as they were for a track (0.02s)
  - [+] AgNowPlayingFullscreen — a live station has no progress to show > does not tell them a stopped station is live (0.02s)
  - [+] AgNowPlayingFullscreen — Repeat and Shuffle where they act > offers them as the core says: false, false
  - [+] AgNowPlayingFullscreen — Repeat and Shuffle where they act > offers them as the core says: true, true
  - [+] AgNowPlayingFullscreen — Repeat and Shuffle where they act > offers them as the core says: true, false
  - [+] AgNowPlayingFullscreen — Repeat and Shuffle where they act > offers them as the core says: false, true (0.02s)
  - [+] AgNowPlayingFullscreen — Repeat and Shuffle where they act > greys neither before the first state
  - [+] AgNowPlayingFullscreen — Repeat and Shuffle where they act > greys neither told by nothing
  - [+] AgNowPlayingFullscreen — Repeat and Shuffle where they act > carries them from the bar it is opened from (0.01s)
  - [+] AgNowPlayingFullscreen — its bar after Next, through a 0, reopened > starts the next track at 0:00 when it starts at 0 (0.06s)
  - [+] AgNowPlayingFullscreen — its bar after Next, through a 0, reopened > keeps counting through a 0 on the same track (0.05s)
  - [+] AgNowPlayingFullscreen — its bar after Next, through a 0, reopened > locks its bar while the track cannot be moved in, and frees it as soon as it can (0.08s)
  - [+] AgNowPlayingFullscreen — its bar after Next, through a 0, reopened > reopened, picks the track up where its bar left it (0.07s)
  - [+] AgNowPlayingFullscreen — its bar after Next, through a 0, reopened > reopened, sees the track restarted while it was closed (0.04s)
  - [+] AgNowPlayingFullscreen — its bar after Next, through a 0, reopened > reopened, does not hand its bar the position it kept from its close (0.05s)
  - [+] AgNowPlayingFullscreen — its bar after Next, through a 0, reopened > tells its bar the source, and no position as none (0.02s)
  - [+] AgNowPlayingFullscreen — a play/pause tap sends the intent (real _control) > the screen showing playing=true sends pause, then flips
  - [+] AgNowPlayingFullscreen — a play/pause tap sends the intent (real _control) > the screen showing playing=false sends play, then flips
  - [+] AgNowPlayingFullscreen — a play/pause tap sends the intent (real _control) > sends play when nothing is shown at all
  - [+] AgNowPlayingFullscreen — a play/pause tap sends the intent (real _control) > still undoes the flip when the core refuses
  - [+] AgNowPlayingFullscreen — opened from the bar, it keeps the core's word on a broadcast > carries live=true from the item
  - [+] AgNowPlayingFullscreen — opened from the bar, it keeps the core's word on a broadcast > carries live=false from the item
  - [+] AgNowPlayingFullscreen — opened from the bar, it keeps the core's word on a broadcast > leaves it unknown when the item says nothing
  - [+] AgNowPlayingFullscreen — on each edition > opens on a Starter box: the player is no Pro feature
  - [+] AgNowPlayingFullscreen — on each edition > plays the box's music on a Starter box
  - [+] AgNowPlayingFullscreen — on each edition > leads to the licence panel for HQPlayer on a Starter box, and sends nothing
  - [+] AgNowPlayingFullscreen — on each edition > controls HQPlayer with Pro
  - [+] AgNowPlayingFullscreen — on each edition > does not ask a Roon zone's queue of a Starter box
  - [+] AgNowPlayingFullscreen — "Add to playlist" on a Starter box > carries the padlock and leads to the licence panel, not to the picker
  - [+] AgNowPlayingFullscreen — a Play the core refuses for want of Pro > shows its words for a queue of streaming tracks alone, and the button returns to Play
  - [+] AgNowPlayingFullscreen — a Play the core refuses for want of Pro > shows its words for the box's own HQPlayer holding the DAC, and the button returns to Play
  - [+] AgNowPlayingFullscreen — a Play the core refuses for want of Pro > says nothing of a refusal met by another control than Play
  - [+] AgNowPlayingFullscreen — a Play the core refuses for want of Pro > keeps a device that declined silent
  - [+] AgNowPlayingFullscreen — a next track the box will skip > wears the Pro tint and the padlock, a real button, on a box without Pro
  - [+] AgNowPlayingFullscreen — a next track the box will skip > is a track like any other with Pro
  - [+] AgNowPlayingFullscreen — a next track the box will skip > is a track like any other while the licence is not read yet
  - [+] AgNowPlayingFullscreen — a next track the box will skip > is a track like any other for what a Starter box plays
  - [+] AgNowPlayingFullscreen — a next track the box will skip > is a track like any other from a core that does not mark it
  - [+] AgNowPlayingFullscreen — a next track the box will skip > marks a network speaker's next track as the core marks it
  - [+] AgNowPlayingFullscreen — a next track the box will skip > leads its padlock to the licence panel
  - [+] AgNowPlayingFullscreen — follows the box's licence > starts from the licence already read, and takes each new reading
  - [+] AgNowPlayingFullscreen — the panel stays in place once open > does not play the entry slide-in again when the inset cover swaps the covers (0.03s)
  - [+] AgNowPlayingFullscreen — the panel stays in place once open > does not either when a new track brings another cover after a touch (0.02s)
  - [+] AgNowPlayingFullscreen — the panel stays in place once open > still tints the panel from its cover, and drops the tint for another source (0.02s)
  - [+] AgNowPlayingFullscreen — the panel stays in place once open > drops the entry slide-in once played, and a new render does not bring it back (0.01s)
  - [+] AgNowPlayingFullscreen — the panel stays in place once open > keeps it at another animation's end: one inside the panel, or another name (0.01s)
  - [+] AgNowPlayingFullscreen — the panel stays in place once open > puts the panel back when the system cancels a drag, and closes nothing (0.02s)
  - [+] the slider or the DSD padlock comes from the shared helpers > shows them as showsVolumeControl and showsDsdLock say
  - [+] the slider or the DSD padlock comes from the shared helpers > decides nothing of its own about DSD and the volume
  - [+] AgNowPlayingFullscreen — the level meter in the cover's place > offers the switch and the showcase where the meter can follow what plays
  - [+] AgNowPlayingFullscreen — the level meter in the cover's place > shows the meter in the cover's place when this device chose it
  - [+] AgNowPlayingFullscreen — the level meter in the cover's place > keeps the cover, and offers nothing, for a player the meter cannot follow
  - [+] AgNowPlayingFullscreen — the level meter in the cover's place > remembers the choice on this device
  - [+] AgNowPlayingFullscreen — the level meter in the cover's place > opens the showcase on the source it follows
  - [+] AgNowPlayingFullscreen — the level meter in the cover's place > pauses its meter while the showcase is open over it
  - [+] AgNowPlayingFullscreen — the level meter in the cover's place > hears the showcase open and close
  - [+] AgNowPlayingFullscreen — the level meter in the cover's place > keeps the player in its two blocks with the meter shown
  - [+] AgNowPlayingFullscreen — the level meter is Pro > shows a box without Pro its padlock, and the cover whatever the device chose
  - [+] AgNowPlayingFullscreen — the level meter is Pro > leads a box without Pro to the licence panel
  - [+] AgNowPlayingFullscreen — the level meter is Pro > opens it for a box with Pro
  - [+] AgNowPlayingFullscreen — the level meter is Pro > shows neither the meter nor its padlock while the licence is not read
  - [+] AgNowPlayingFullscreen — the Queue button wears the Queue tab's drawing > draws the Queue tab's icon (0.18s)
  - [+] AgNowPlayingFullscreen — the Queue button wears the Queue tab's drawing > no longer draws the Browse tab's (0.02s)
  - [+] AgNowPlayingFullscreen — HQPlayer's "Up next" (real _applyState) > takes it from the state: HQPlayer plays on the box's DAC yet holds its own list
  - [+] AgNowPlayingFullscreen — HQPlayer's "Up next" (real _applyState) > clears it at HQPlayer's last entry
  - [+] AgNowPlayingFullscreen — HQPlayer's "Up next" (real _applyState) > leaves the box's own player reading its queue
  - [+] AgNowPlayingFullscreen — the output bar calls only a DAC the DAC > heads the box's own converter "Output → DAC" (0.02s)
  - [+] AgNowPlayingFullscreen — the output bar calls only a DAC the DAC > heads an AirPlay speaker "Output", no longer "Output → DAC"
  - [+] AgNowPlayingFullscreen — the format strip keeps its place between two tracks > is told what the format is of (0.01s)
  - [+] AgNowPlayingFullscreen — the output bar names the output of what it shows > names Roon's zone of another room, and says nothing of it that is true of the box's DAC at rest (0.02s)
  - [+] AgNowPlayingFullscreen — the output bar names the output of what it shows > names Roon's zone of another room, and says nothing of it that is true of the box's DAC, taken by another player
  - [+] AgNowPlayingFullscreen — the output bar names the output of what it shows > names Roon's zone of another room, and says nothing of it that is true of a speaker chosen for the queue, asleep (0.01s)
  - [+] AgNowPlayingFullscreen — the output bar names the output of what it shows > names that zone from the first frame, opened from the mini player (0.01s)
  - [+] AgNowPlayingFullscreen — the output bar names the output of what it shows > says what the box's output reports as soon as Roon plays on the box (0.02s)
  - [+] AgNowPlayingFullscreen — the output bar names the output of what it shows > names the DAC for what plays on it while a upnp_renderer holds a paused track, and the speaker for that track (0.02s)
  - [+] AgNowPlayingFullscreen — the output bar names the output of what it shows > names the DAC for what plays on it while a cast_renderer holds a paused track, and the speaker for that track (0.01s)
  - [+] AgNowPlayingFullscreen — the output bar names the output of what it shows > names the DAC for what plays on it while a airplay_renderer holds a paused track, and the speaker for that track (0.02s)
  - [+] AgNowPlayingFullscreen — the output bar says Unreachable in steady orange, Stopped in grey > marks a speaker that does not answer as unreachable
  - [+] AgNowPlayingFullscreen — the output bar says Unreachable in steady orange, Stopped in grey > leaves a stopped speaker the plain grey word
  - [+] AgNowPlayingFullscreen — the output bar says Unreachable in steady orange, Stopped in grey > paints Unreachable in the warning text colour and keeps Stopped grey
  - [+] AgNowPlayingFullscreen — a hop over the network in the signal path (issue #17) > draws the network before a speaker the box relays to
  - [+] AgNowPlayingFullscreen — a hop over the network in the signal path (issue #17) > draws it straight after a media server the speaker reads itself
  - [+] AgNowPlayingFullscreen — a hop over the network in the signal path (issue #17) > draws it between another computer's HQPlayer and the box's NAA
  - [+] AgNowPlayingFullscreen — a hop over the network in the signal path (issue #17) > says what the drawing means to a screen reader, once, and shows no tooltip
  - [+] AgNowPlayingFullscreen — a hop over the network in the signal path (issue #17) > draws nothing before a first step, even one reached over the network
  - [+] AgNowPlayingFullscreen — a hop over the network in the signal path (issue #17) > keeps the arrows of a path with no network in it (0.02s)
  - [+] AgNowPlayingFullscreen — a hop over the network in the signal path (issue #17) > centres the drawing on the line, sized by the arrow it replaces

**js/components/organisms/ag-now-playing.test.js**

  - [+] AgNowPlaying — auto-follow (_onState) > follows the active source on first state
  - [+] AgNowPlaying — auto-follow (_onState) > auto-switches when the active source changes
  - [+] AgNowPlaying — auto-follow (_onState) > stays on active source when it remains active across ticks
  - [+] AgNowPlaying — auto-follow (_onState) > clamps index to 0 when item count shrinks (no override)
  - [+] AgNowPlaying — auto-follow (_onState) > shows first item when no source is flagged active
  - [+] AgNowPlaying — auto-follow (_onState) > respects override — does not auto-switch after manual navigation
  - [+] AgNowPlaying — auto-follow (_onState) > override is not lifted while user-chosen source is still playing
  - [+] AgNowPlaying — auto-follow (_onState) > lifts override and auto-follows when user-chosen source stops playing
  - [+] AgNowPlaying — auto-follow (_onState) > lifts override and follows new active source after chosen source stops
  - [+] AgNowPlaying — auto-follow (_onState) > clamping also lifts override when items shrink below user index
  - [+] AgNowPlaying — auto-follow (_onState) > prevShownId uses old items — override is lifted when chosen source disappears even after clamp
  - [+] AgNowPlaying — auto-follow (_onState) > dot-click sets userOverride — next auto-follow tick respects it
  - [+] AgNowPlaying — the output each card names > names the zone Roon plays in, in another room (0.08s)
  - [+] AgNowPlaying — the output each card names > names that zone, not the speaker chosen for the queue
  - [+] AgNowPlaying — the output each card names > names the box's own output by its connector (0.01s)
  - [+] AgNowPlaying — the output each card names > names the network speaker, whose DAC is not behind the box's connector
  - [+] AgNowPlaying — the output each card names > names each card's own output when several sources are in the player, one on a upnp_renderer (0.02s)
  - [+] AgNowPlaying — the output each card names > names each card's own output when several sources are in the player, one on a cast_renderer (0.01s)
  - [+] AgNowPlaying — the output each card names > names each card's own output when several sources are in the player, one on a airplay_renderer
  - [+] AgNowPlaying — the output each card names > names a card's output and another room's zone side by side (0.01s)
  - [+] AgNowPlaying — the output each card names > names nothing it is not told (0.01s)
  - [+] AgNowPlaying — control body routing handle > sends control_id from the item alongside source_id
  - [+] AgNowPlaying — control body routing handle > omits control_id when the item has none (legacy fallback)
  - [+] AgNowPlaying — control body routing handle > seek still maps to seek_position with the handle present
  - [+] AgNowPlaying — volume in flight (real _sendControl) > shows the level at once and arms the guard for that source
  - [+] AgNowPlaying — volume in flight (real _sendControl) > rolls back a REFUSED level on the item currently in the list
  - [+] AgNowPlaying — volume in flight (real _sendControl) > an older command refused does not undo a newer one
  - [+] AgNowPlaying — volume in flight (real _sendControl) > never holds a level on a source the user was not adjusting
  - [+] the source badge is given the specific name, not just the kind > passes a name to every ag-source-badge it renders
  - [+] the source badge is given the specific name, not just the kind > takes that name from the shared resolver rather than a table of its own
  - [+] the playback bar leaves the playback modes to the fullscreen player > sends no repeat or shuffle control from the bar
  - [+] the playback bar leaves the playback modes to the fullscreen player > carries neither icon, nor the rules that styled the buttons
  - [+] the playback bar leaves the playback modes to the fullscreen player > still mounts the transport that carries them in the fullscreen player
  - [+] the playback bar leaves the playback modes to the fullscreen player > and that transport still offers both
  - [+] the playback bar leaves the playback modes to the fullscreen player > keeps the bar at the height it had with the buttons
  - [+] a narrow bar gives the title its room > keeps every transport button, Previous included, and the volume
  - [+] a narrow bar gives the title its room > gives title and artist a line each, cut with an ellipsis
  - [+] a narrow bar gives the title its room > leaves the row above to the output's name, the source shown by its logo
  - [+] a narrow bar gives the title its room > switches the marquee off, whatever was decided for a wider bar
  - [+] AgNowPlaying — a play/pause tap sends the intent (real _sendControl) > an item shown Playing sends pause, then flips
  - [+] AgNowPlaying — a play/pause tap sends the intent (real _sendControl) > an item shown Paused sends play, then flips
  - [+] AgNowPlaying — a play/pause tap sends the intent (real _sendControl) > still undoes the flip when the core refuses
  - [+] the bar greys Previous / Next rather than dropping them > keeps both where they can go (0.02s)
  - [+] the bar greys Previous / Next rather than dropping them > greys Next on the last track of an album, in its place
  - [+] the bar greys Previous / Next rather than dropping them > greys both on a station played alone, each in its place
  - [+] the bar greys Previous / Next rather than dropping them > lights Next on a station another entry follows
  - [+] the bar greys Previous / Next rather than dropping them > greys Previous / Next as the full player does, on a track in the middle of an album (0.03s)
  - [+] the bar greys Previous / Next rather than dropping them > greys Previous / Next as the full player does, on the last track of an album
  - [+] the bar greys Previous / Next rather than dropping them > greys Previous / Next as the full player does, on a station played alone (0.01s)
  - [+] the bar greys Previous / Next rather than dropping them > greys Previous / Next as the full player does, on a station another entry follows
  - [+] the bar greys Previous / Next rather than dropping them > greys Previous / Next as the full player does, on a station after another one
  - [+] the bar greys Previous / Next rather than dropping them > draws a progress bar for a track only when it is no broadcast
  - [+] the bar greys Previous / Next rather than dropping them > draws a progress bar for a broadcast whose player reports a length only when it is no broadcast
  - [+] the bar greys Previous / Next rather than dropping them > draws a progress bar for a broadcast with no length only when it is no broadcast
  - [+] the bar greys Previous / Next rather than dropping them > tells its bar the source, and no position as none
  - [+] the bar greys Previous / Next rather than dropping them > draws a greyed button as inert
  - [+] AgNowPlaying — the buttons on each edition > plays the box's music on a Starter box
  - [+] AgNowPlaying — the buttons on each edition > leads to the licence panel for Roon on a Starter box, and sends nothing
  - [+] AgNowPlaying — the buttons on each edition > controls Roon with Pro
  - [+] AgNowPlaying — the buttons on each edition > fades the buttons of a locked source only
  - [+] AgNowPlaying — follows the box's licence > starts from the licence already read, and takes each new reading
  - [+] the slider or the DSD padlock comes from the shared helpers > shows them as showsVolumeControl and showsDsdLock say
  - [+] the slider or the DSD padlock comes from the shared helpers > decides nothing of its own about DSD and the volume
  - [+] the format line keeps its place from one track to the next > stays blank between two formats of the same source (0.02s)
  - [+] the format line keeps its place from one track to the next > stays while the next track is paused
  - [+] the format line keeps its place from one track to the next > is not drawn for a source that named none
  - [+] the format line keeps its place from one track to the next > is not drawn for another room of Roon, which may never name one (0.01s)
  - [+] the format line keeps its place from one track to the next > starts with nothing named
  - [+] the bar shows the position, and moving in the track is the full player's > gives its bar no seek, even on a source that can seek
  - [+] the bar shows the position, and moving in the track is the full player's > moves nothing when a finger presses and drags along its bar (0.02s)
  - [+] the bar shows the position, and moving in the track is the full player's > does nothing on a tap of its bar
  - [+] the bar shows the position, and moving in the track is the full player's > lets a swipe start on its bar, and keeps the buttons and the cover for a tap
  - [+] the bar stays at the bottom while it is swiped up to open the full player > never moves the bar during an upward swipe, and opens the full player on release
  - [+] the bar stays at the bottom while it is swiped up to open the full player > hands the bar its stylesheet back once the full player opens
  - [+] the bar stays at the bottom while it is swiped up to open the full player > still carries the bar down with the finger when it is swiped down to fold it
  - [+] a swipe the system cancels puts the bar back and does nothing > folds the bar when a downward swipe is lifted
  - [+] a swipe the system cancels puts the bar back and does nothing > puts the bar back from a cancelled downward swipe, and does not fold it
  - [+] a swipe the system cancels puts the bar back and does nothing > switches source when a sideways swipe is lifted
  - [+] a swipe the system cancels puts the bar back and does nothing > puts the bar back from a cancelled sideways swipe, and keeps the source
  - [+] a swipe the system cancels puts the bar back and does nothing > opens nothing from a cancelled upward swipe
  - [+] a swipe the system cancels puts the bar back and does nothing > listens for the cancel as long as it listens for the touch
  - [+] the cover opens the album details, and only the cover takes the press > makes the cover a button that says whether the details are open (0.01s)
  - [+] the cover opens the album details, and only the cover takes the press > hangs the bubble beside the cover button, inside nothing that takes the press (0.01s)
  - [+] the cover opens the album details, and only the cover takes the press > puts no block inside the button when there is no cover to show

**js/components/organisms/ag-orientation-gate.test.js**

  - [+] ag-orientation-gate > tags itself with the .orientation-gate CSS hook on connect (0.18s)
  - [+] ag-orientation-gate > renders the rotate prompt and a landscape escape hatch (0.02s)
  - [+] ag-orientation-gate > _dismiss turns the lock off (state + persisted) and applies it
  - [+] ag-orientation-gate > _setBackgroundInert inerts sibling top-level elements but never itself

**js/components/organisms/ag-perf-monitor.test.js**

  - [+] the cockpit > shows neither LOW POWER nor the battery
  - [+] the cockpit > does not read the battery when it opens
  - [+] the timers > run at the interval they were given
  - [+] the app > never reads the battery (0.02s)

**js/components/organisms/ag-performance-page.test.js**

  - [+] the speed above the cards > reads "Slowed down" on a Raspberry Pi short of power
  - [+] the speed above the cards > reads "Slowed down" as soon as one core reports the supply slowing it
  - [+] the speed above the cards > keeps an Intel processor's measured speed while a core is throttled for heat
  - [+] the speed above the cards > gives the speed when no core was throttled, or nothing reported it
  - [+] the speed above the cards > writes N/A when the box gave no speed
  - [+] Apply All > offers the governor just chosen on a card
  - [+] Apply All > offers the first core's governor when none was chosen
  - [+] Apply All > falls back to performance when nothing is known
  - [+] Apply All > does not offer a choice the box refused (0.01s)
  - [+] Apply All > puts the governor the box reports raw
  - [+] the load of each core > keeps the newest samples of the window, per core
  - [+] the load of each core > opens a gap in every core after a pause in the stream
  - [+] the load of each core > opens none over the silence of a stream at its slowest rate
  - [+] the load of each core > times the samples, for the span a card writes

**js/components/organisms/ag-pipeline-page.test.js**

  - [+] ag-pipeline-page topology save > persists directly when the topology is valid with no warnings
  - [+] ag-pipeline-page topology save > blocks the save and shows the modal on structural errors
  - [+] ag-pipeline-page topology save > asks for confirmation before persisting when there are warnings
  - [+] ag-pipeline-page topology save > persists once the warning confirmation callback runs
  - [+] ag-pipeline-page topology save > falls through to the save when validation is unreachable (0.01s)
  - [+] ag-pipeline-page topology save > reports a backend save failure without closing the modal
  - [+] the mobile view can reach the configuration > offers CONFIG on a phone, as the desktop view does
  - [+] the mobile view can reach the configuration > withholds it from a guest, exactly as the desktop view does
  - [+] on a computer, the list reads beside the diagram > puts the phone's list in the right-hand column, the events under it
  - [+] on a computer, the list reads beside the diagram > no longer folds the events, which would fold the list with them
  - [+] the right-hand column is laid out (css/pipeline.css) > is loaded with the app — a stylesheet left out breaks nothing, it just never applies
  - [+] the right-hand column is laid out (css/pipeline.css) > stacks the list over the events, the list no taller than its content
  - [+] the right-hand column is laid out (css/pipeline.css) > keeps the diagram's card its own height beside a taller column
  - [+] the right-hand column is laid out (css/pipeline.css) > wraps the output pills, which a mouse cannot scroll sideways
  - [+] the right-hand column is laid out (css/pipeline.css) > sets them side by side under the diagram where the page is one column
  - [+] the test stubs do not leak > leaves document.getElementById alone for other ids

**js/components/organisms/ag-profiles-page.test.js**

  - [+] ag-profiles-page — a switch that never reports back > is waited for no longer than the core can take, then the profiles are read again
  - [+] ag-profiles-page — a switch that never reports back > waits longer than the core gives a switch: 30 s to stop, 30 s to start
  - [+] ag-profiles-page — a switch that never reports back > is not read again when the core answers in time
  - [+] ag-profiles-page — a switch that never reports back > keeps waiting through an answer that is itself still in transition
  - [+] ag-profiles-page — a switch that never reports back > settles at once a switch whose end arrived before the answer
  - [+] ag-profiles-page — a switch that never reports back > does not take an end announced before the request for the request's own
  - [+] ag-profiles-page — a switch that never reports back > arms one wait per profile, however often it is asked
  - [+] ag-profiles-page — a switch that never reports back > stops every wait when the page goes away
  - [+] ag-profiles-page — the device that switches is not notified of its own switch > names its push endpoint with an activation
  - [+] ag-profiles-page — the device that switches is not notified of its own switch > says it has none when this device is not subscribed
  - [+] ag-profiles-page — the device that switches is not notified of its own switch > sends nothing of the kind with a deactivation, which notifies nobody
  - [+] profile names in the confirm question > puts the name raw, critical profile or not
  - [+] ag-profiles-page — a profile this box cannot run has no tile > leaves it out of the tiles and of the active ones
  - [+] ag-profiles-page — a profile this box cannot run has no tile > keeps every profile when the core says nothing of it

**js/components/organisms/ag-pull-tab.test.js**

  - [+] ag-pull-tab — restore gesture > restores on a clean tap
  - [+] ag-pull-tab — restore gesture > restores on an upward swipe
  - [+] ag-pull-tab — restore gesture > restores on a -12 px travel — the band that used to do nothing
  - [+] ag-pull-tab — restore gesture > restores on a -15 px travel — the band that used to do nothing
  - [+] ag-pull-tab — restore gesture > restores on a -20 px travel — the band that used to do nothing
  - [+] ag-pull-tab — restore gesture > restores on a -29 px travel — the band that used to do nothing
  - [+] ag-pull-tab — restore gesture > restores on a sloppy tap that drifts downward within the slop
  - [+] ag-pull-tab — restore gesture > ignores a deliberate downward drag
  - [+] ag-pull-tab — restore gesture > suppresses the synthetic click it would otherwise duplicate
  - [+] ag-pull-tab — restore gesture > leaves the click path alone when it ignores the gesture

**js/components/organisms/ag-services-page.test.js**

  - [+] when the box counts no memory > says so once, and offers the way out
  - [+] when the box counts no memory > stays silent when the counter works
  - [+] when the box counts no memory > points at the Systemd tab when a service has its accounting off
  - [+] when the box counts no memory > says nothing at all when every figure is measured
  - [+] when the box counts no memory > stops saying it once the counter is turned on
  - [+] when the box counts no memory > reads a service with its accounting off from the event
  - [+] when the box counts no memory > says nothing when every service is measured
  - [+] when the box counts no memory > opens the manual at the chapter that explains it
  - [+] when the box counts no memory > survives a page without the manual modal in the DOM
  - [+] the two metrics subscriptions do not overlap > reads the envelope for what only it carries
  - [+] the two metrics subscriptions do not overlap > does not apply the figures a second time
  - [+] the two metrics subscriptions do not overlap > still applies them once, on the per-service event
  - [+] the chart history holds only what was measured > starts empty, not with a window of zeros
  - [+] the chart history holds only what was measured > keeps a measurement the service did not report as a gap, not a zero
  - [+] the chart history holds only what was measured > keeps rates the machine does not count as gaps too
  - [+] the chart history holds only what was measured > keeps only the series a card draws
  - [+] the chart history holds only what was measured > opens a gap after a pause in the stream
  - [+] the chart history holds only what was measured > opens no gap at the core slowest rate
  - [+] the chart history holds only what was measured > holds no more than the chart window
  - [+] the chart history holds only what was measured > hands the chart a new array at every measurement
  - [+] the chart history holds only what was measured > drops the history saved before this change, which starts with the invented zeros
  - [+] the chart history holds only what was measured > opens a gap between a restored history and the first new sample
  - [+] the chart history holds only what was measured > is written within 30 s even while samples keep arriving
  - [+] the detail window follows the live figures > hands the window the service as it stands after a new sample, not as clicked
  - [+] the detail window follows the live figures > closes on a service that is no longer listed
  - [+] service names in the confirm questions > puts the name raw when asking to restart, toggle and start/stop
  - [+] software this box cannot run has no tile > leaves out what the core names, and does not ask for its state
  - [+] software this box cannot run has no tile > shows every service when the core names none
  - [+] since when a service runs > counts back from now what the box counted, whatever the date it gives
  - [+] since when a service runs > knows nothing of a service that does not run, or that the box could not date
  - [+] the tile asked for from the library > shows it: the filter back on ALL, scrolled into view, marked a moment (0.02s)
  - [+] the tile asked for from the library > takes the request once: coming back to the tab later shows nothing again
  - [+] the tile asked for from the library > keeps the request while the list is not in: the tab may have been built for it (0.05s)
  - [+] the tile asked for from the library > moves the mark from a tile shown before
  - [+] the tile asked for from the library > drops a unit this box does not list, and leaves the page as it is
  - [+] the tile asked for from the library > shows it on the event when the page is already built, and no longer once it is gone (0.05s)

**js/components/organisms/ag-support-report.test.js**

  - [+] the this binding through ag-modal > closes itself when the handler is invoked by the modal
  - [+] the this binding through ag-modal > does not close the modal element instead of itself
  - [+] the this binding through ag-modal > copies its own text when the handler is invoked by the modal
  - [+] the this binding through ag-modal > binds the handlers to the instance, not merely to some function
  - [+] collecting the report > asks the core only when the window opens
  - [+] collecting the report > does not collect a second time on reopen
  - [+] collecting the report > shows the failure instead of an empty window
  - [+] collecting the report > clears the loading flag on success
  - [+] copy > does nothing when there is no report yet
  - [+] copy > tells the owner when the browser blocked the clipboard
  - [+] download > does nothing when there is no report yet
  - [+] download > names the file after the day it was taken
  - [+] the template itself > renders while collecting
  - [+] the template itself > says the licence key does not go out whole, beside the secrets that are removed
  - [+] the template itself > renders a loaded report
  - [+] the template itself > renders a failure
  - [+] the template itself > renders an untouched component
  - [+] the template itself > wires the footer buttons to its own bound handlers
  - [+] the template itself > refuses backdrop close, so selecting the text cannot dismiss the window
  - [+] reopening after a failure > does not show the previous error again
  - [+] collection state is unmistakable > shows a spinner and the warning tone while collecting
  - [+] collection state is unmistakable > switches to the success tone once the report is ready

**js/components/organisms/ag-system-dashboard.test.js**

  - [+] the memory line under the Memory tile > is the share in use of the total, so it says what the percentage says
  - [+] the memory line under the Memory tile > counts a small total in megabytes
  - [+] the memory line under the Memory tile > says nothing while the total is not known
  - [+] the memory line under the Memory tile > says nothing without a percentage
  - [+] the span of a chart > is zero below two measurements
  - [+] the span of a chart > runs from the oldest held measurement to the newest, whatever the rate
  - [+] the span of a chart > slides with the window once it is full
  - [+] the span of a chart > starts the network series with a gap, not a zero
  - [+] only what an update measured enters a chart > adds nothing for an update that carries no charted metric
  - [+] only what an update measured enters a chart > keeps a metric the update did not carry as a gap, not the last value
  - [+] only what an update measured enters a chart > draws no temperature on a machine without a sensor
  - [+] only what an update measured enters a chart > takes a reading of 0 as a reading
  - [+] a pause in the stream > opens a gap in every chart
  - [+] a pause in the stream > opens none at the core slowest rate
  - [+] a pause in the stream > gives no network rate across it, which would average the whole silence

**js/components/organisms/ag-systemd-override-editor.test.js**

  - [+] outranksSound — a priority on the whole service at or above its own sound threads > MPD at the old preset's FIFO 80 is flagged
  - [+] outranksSound — a priority on the whole service at or above its own sound threads > the same level is flagged: a running thread is not preempted by its equal
  - [+] outranksSound — a priority on the whole service at or above its own sound threads > below its sound threads is fine
  - [+] outranksSound — a priority on the whole service at or above its own sound threads > no real-time policy is fine, whatever the priority field holds
  - [+] outranksSound — a priority on the whole service at or above its own sound threads > a service that does not raise its own threads is left alone
  - [+] ag-systemd-override-editor — the Audio Optimized preset > leaves MPD's policy and priority empty, and fills the rest
  - [+] ag-systemd-override-editor — the Audio Optimized preset > says what the presets do in the forms' own help style, not a style of its own
  - [+] ag-systemd-override-editor — the Audio Optimized preset > keeps FIFO 80 for a service that does not raise its own threads
  - [+] ag-systemd-override-editor — the warning > shows on opening an MPD already set above its sound threads
  - [+] ag-systemd-override-editor — the warning > stays away from an MPD as installed
  - [+] ag-systemd-override-editor — the warning > is judged again only when the service changes
  - [+] ag-systemd-override-editor — the warning > follows the fields as they are edited
  - [+] ag-systemd-override-editor — the warning > is said in a region that is always there, so a screen reader announces it
  - [+] ag-systemd-override-editor — the warning > the fields' handlers update the editor even when another element runs them
  - [+] ag-systemd-override-editor — a new form on each opening > each opening draws the form under a new key, so a cancelled edit does not survive
  - [+] ag-systemd-override-editor — a new form on each opening > the key sits inside the body's template, where it acts
  - [+] ag-systemd-override-editor — a new form on each opening > a re-render while editing keeps the same form, so the typing stays
  - [+] ag-systemd-override-editor — drawn again over settings changed elsewhere > shows the settings in place, with what the form holds of the user's on top (0.01s)
  - [+] ag-systemd-override-editor — drawn again over settings changed elsewhere > keeps the user's changes when it is drawn again a second time
  - [+] ag-systemd-override-editor — drawn again over settings changed elsewhere > follows the box for a limit set to infinity, which its number field showed as nothing
  - [+] ag-systemd-override-editor — drawn again over settings changed elsewhere > keeps a field the user emptied empty, one that says infinity in words included
  - [+] ag-systemd-override-editor — drawn again over settings changed elsewhere > shows the settings in place at the next opening, applied at once by default
  - [+] ag-systemd-override-editor — drawn again over settings changed elsewhere > warns of a priority above the sound threads that only the user's changes hold
  - [+] ag-systemd-override-editor — drawn again over settings changed elsewhere > compares with the settings in place before saving, and saves over them
  - [+] ag-systemd-override-editor — closing > says so once cancelled
  - [+] ag-systemd-override-editor — closing > says so once saved
  - [+] ag-systemd-override-editor — closing > stays open during a save

**js/components/organisms/ag-systemd-page.test.js**

  - [+] ag-systemd-page — what the editor is handed > carries the priority a program gives its own sound threads, null for the others
  - [+] ag-systemd-page — what the editor is handed > has no card for software this box cannot run
  - [+] ag-systemd-page — saving a service's properties > reads the services again when the core refuses the save (0.02s)
  - [+] ag-systemd-page — saving a service's properties > reads them again after a save that went through, as before
  - [+] ag-systemd-page — saving a service's properties > closes its notice when a dialog answers instead
  - [+] ag-systemd-page — a refused validation > asks with a template: the field and the core's message are values, shown as text
  - [+] ag-systemd-page — a refused validation > does the same for a refusal that is not a field list
  - [+] ag-systemd-page — the settings another device may have changed > Edit > opens the window on the settings in place, not on those of the card
  - [+] ag-systemd-page — the settings another device may have changed > Edit > says when they cannot be read and opens nothing, then tries again
  - [+] ag-systemd-page — the settings another device may have changed > Edit > opens the last card tapped, whichever answers first
  - [+] ag-systemd-page — the settings another device may have changed > Edit > reads a card tapped twice only once
  - [+] ag-systemd-page — the settings another device may have changed > Edit > opens nothing over another tab, and says nothing there
  - [+] ag-systemd-page — the settings another device may have changed > a save over settings changed since the window opened > writes nothing, and draws the window again over the new settings
  - [+] ag-systemd-page — the settings another device may have changed > a save over settings changed since the window opened > sees a change made while the warnings waited for an answer
  - [+] ag-systemd-page — the settings another device may have changed > a save over settings changed since the window opened > writes when nothing changed, over the settings read last
  - [+] ag-systemd-page — the settings another device may have changed > a save over settings changed since the window opened > writes nothing when the settings in place cannot be read
  - [+] ag-systemd-page — the settings another device may have changed > a save over settings changed since the window opened > takes its notice off the screen with the window, which the notice speaks of
  - [+] ag-systemd-page — the settings another device may have changed > a refused save, corrected in the same window > is sent again, and closes the window once it goes through
  - [+] ag-systemd-page — the settings another device may have changed > a refused save, corrected in the same window > is sent once, however many windows were opened before
  - [+] ag-systemd-page — the settings another device may have changed > a refused save, corrected in the same window > takes its notice off the screen: refused by the core
  - [+] ag-systemd-page — the settings another device may have changed > a refused save, corrected in the same window > takes its notice off the screen: changed elsewhere
  - [+] ag-systemd-page — the settings another device may have changed > a refused save, corrected in the same window > starts from the settings the core kept
  - [+] ag-systemd-page — the settings another device may have changed > a refused save, corrected in the same window > is left alone when the core put the previous settings back: the user may be typing in it
  - [+] ag-systemd-page — the settings another device may have changed > a refused save, corrected in the same window > keeps the core's word on the screen once closed: it is still true
  - [+] ag-systemd-page — the settings another device may have changed > the cards > are read again each time the tab is shown, not on another change of the context
  - [+] ag-systemd-page — the settings another device may have changed > the cards > are read again when the app is shown again, on this tab only
  - [+] ag-systemd-page — the settings another device may have changed > the cards > stay as they are when one of them cannot be read
  - [+] ag-systemd-page — the settings another device may have changed > the cards > keep what a window read meanwhile, which is more recent
  - [+] ag-systemd-page — the settings another device may have changed > the cards > are all asked for when there is none yet, or when an error stands in their place
  - [+] ag-systemd-page — the settings another device may have changed > the cards > are read once when the app opens on this tab: the context has told the tab: it started the reading
  - [+] ag-systemd-page — the settings another device may have changed > the cards > are read once when the app opens on this tab: it has not

**js/components/organisms/ag-top-bar.test.js**

  - [+] ag-top-bar — machine metrics > shows the four figures of a reading (0.07s)
  - [+] ag-top-bar — machine metrics > does not show an unknown temperature as a hot one (0.01s)
  - [+] ag-top-bar — machine metrics > gives no colour to any figure it does not know (0.01s)
  - [+] ag-top-bar — machine metrics > colours each figure by its own bands (0.01s)
  - [+] ag-top-bar — machine metrics > names each figure, in words short enough for a phone (0.01s)
  - [+] ag-top-bar — how the figures read (layout.css) > gives a figure in its normal range no colour — it comes past a threshold
  - [+] ag-top-bar — how the figures read (layout.css) > lays each name on its figure's line, not centred against it
  - [+] ag-top-bar — how the figures read (layout.css) > puts the same space between every name and its figure, the uptime included (0.02s)
  - [+] ag-top-bar — how the figures read (layout.css) > keeps two pairs further apart than a name from its figure, at every inline width
  - [+] ag-top-bar — how the figures read (layout.css) > keeps the stacked phone layout's spacing
  - [+] ag-top-bar — how the figures read (layout.css) > reads each name inline on a computer: "CPU: 12%"
  - [+] ag-top-bar — how the figures read (layout.css) > puts each name over its figure where they do not fit inline, without the colon
  - [+] ag-top-bar — how the figures read (layout.css) > judges that by the room left between the ends of the bar, not by the screen
  - [+] ag-top-bar — how the figures read (layout.css) > has them share what the logo leaves on the narrowest phones
  - [+] ag-top-bar — how the figures read (layout.css) > reads them inline wherever there is room: a large phone, a tablet, a computer
  - [+] ag-top-bar — how the figures read (layout.css) > keeps the dot without its words on a phone layout, and neither under 481px
  - [+] ag-top-bar — how the figures read (layout.css) > leaves the connection dot to the column wherever the tabs are one, while the box answers
  - [+] ag-top-bar — how the figures read (layout.css) > never hides it in a column while the box does not answer: no other place says so
  - [+] ag-top-bar — how the figures read (layout.css) > keeps it on the horizontal bar, which has no other
  - [+] ag-top-bar — how the figures read (layout.css) > keeps on a phone the three figures that can call for attention
  - [+] ag-top-bar — HQPlayer's logo, while it is the output > stands right before the Library button (0.01s)
  - [+] ag-top-bar — HQPlayer's logo, while it is the output > is as large as the glyphs of the buttons, and as far from them as they are apart
  - [+] ag-top-bar — HQPlayer's logo, while it is the output > takes the finger over 44px while drawn at 24, without moving anything
  - [+] ag-top-bar — the connection state, as an attribute > carries the state on the indicator's attribute, and follows the stream (0.02s)
  - [+] ag-top-bar — the "Top Bar Metrics" setting > shows nothing on a device where it is off, and handles no reading
  - [+] ag-top-bar — the "Top Bar Metrics" setting > keeps the middle of the bar, so its buttons stay at the right-hand end
  - [+] ag-top-bar — the "Top Bar Metrics" setting > hides the figures and stops handling readings when switched off (0.01s)
  - [+] ag-top-bar — the "Top Bar Metrics" setting > shows the last reading of the stream at once when switched back on, and asks the core nothing (0.03s)
  - [+] ag-top-bar — the "Top Bar Metrics" setting > never shows a figure from before it was switched off (0.02s)
  - [+] ag-top-bar — the "Top Bar Metrics" setting > shows dashes, not old figures, when the stream closed in between (0.02s)
  - [+] ag-top-bar — the "Top Bar Metrics" setting > keeps nothing of the core's own answer, only the stream's readings (0.02s)
  - [+] ag-top-bar — the "Top Bar Metrics" setting > keeps the reading as sent, whatever a view does to the one it is handed
  - [+] ag-top-bar — the "Top Bar Metrics" setting > does the same when the property itself is switched, not only the setting
  - [+] ag-top-bar — the "Top Bar Metrics" setting > keeps the figures it is given before its first render
  - [+] ag-top-bar — the "Top Bar Metrics" setting > takes no order from an attribute: a Boolean attribute is true whatever it says
  - [+] ag-top-bar — the "Top Bar Metrics" setting > hands the other views nothing extra when switched back on
  - [+] ag-top-bar — the "Top Bar Metrics" setting > follows the readings again once switched back on
  - [+] ag-top-bar — the "Top Bar Metrics" setting > listens once, however often the same value is applied
  - [+] ag-top-bar — the "Top Bar Metrics" setting > leaves nothing listening once removed

**js/components/organisms/ag-user-modal.test.js**

  - [+] AgUserModal._handleSave — password trim (Fix P3) > whitespace-only password (6 spaces) is rejected (0.02s)
  - [+] AgUserModal._handleSave — password trim (Fix P3) > whitespace-only password (tabs) is rejected
  - [+] AgUserModal._handleSave — password trim (Fix P3) > valid password passes validation
  - [+] AgUserModal._handleSave — password trim (Fix P3) > password with surrounding spaces is trimmed before sending
  - [+] AgUserModal._handleSave — password trim (Fix P3) > short username is rejected regardless of password
  - [+] fields locked for the system account and your own > creating an account
  - [+] fields locked for the system account and your own > the system account
  - [+] fields locked for the system account and your own > your own account
  - [+] fields locked for the system account and your own > someone else
  - [+] fields locked for the system account and your own > says why, under each greyed-out field
  - [+] fields locked for the system account and your own > shows nothing when both fields can change

**js/components/organisms/ag-vu-showcase.test.js**

  - [+] ag-vu-showcase > shows nothing, and follows nothing, until it is opened (0.02s)
  - [+] ag-vu-showcase > opens on the source the player follows, with two dials side by side in landscape (0.07s)
  - [+] ag-vu-showcase > draws no dial before it knows what plays
  - [+] ag-vu-showcase > keeps the screen on and lifts the portrait lock while it is open
  - [+] ag-vu-showcase > gives back the screen and the portrait lock on exit, as the device says
  - [+] ag-vu-showcase > asks for the screen again when the page comes back: the browser dropped it
  - [+] ag-vu-showcase > shows what plays (0.02s)
  - [+] ag-vu-showcase > keeps the format's place from one track to the next (0.04s)
  - [+] ag-vu-showcase > says so when what plays is not the box's own player, and follows no level
  - [+] ag-vu-showcase > draws the dials once the box's player plays again (0.02s)
  - [+] ag-vu-showcase > says when it opens and closes, for the player under it to pause its own meter
  - [+] ag-vu-showcase > closes when the licence stops being Pro: its dials would be refused
  - [+] ag-vu-showcase > opens nothing while the licence is not read
  - [+] ag-vu-showcase > still opens where the browser cannot keep the screen on
  - [+] ag-vu-showcase — a phone on its side > gives the dials all the height the rest leaves
  - [+] ag-vu-showcase — a phone on its side > moves Exit to the end of the track's line
  - [+] ag-vu-showcase — a phone on its side > keeps clear of the notch
  - [+] ag-vu-showcase — Pro > leads a box without Pro to the licence panel instead of opening

**js/components/organisms/reload-cards.test.js**

  - [+] Manage — each card it asks to read again can be asked > names its 8 cards that read the core
  - [+] Manage — each card it asks to read again can be asked > ag-qobuz-connection has reload()
  - [+] Manage — each card it asks to read again can be asked > ag-tidal-connection has reload()
  - [+] Manage — each card it asks to read again can be asked > ag-highresaudio-connection has reload()
  - [+] Manage — each card it asks to read again can be asked > ag-upnp-servers-card has reload()
  - [+] Manage — each card it asks to read again can be asked > ag-hqplayer-connection has reload()
  - [+] Manage — each card it asks to read again can be asked > ag-upnp-renderer-card has reload()
  - [+] Manage — each card it asks to read again can be asked > ag-cast-renderer-card has reload()
  - [+] Manage — each card it asks to read again can be asked > ag-airplay-renderer-card has reload()
  - [+] the Outputs tab — each card it asks to read again can be asked > names its 5 cards that read the core
  - [+] the Outputs tab — each card it asks to read again can be asked > ag-hqplayer-output has reload()
  - [+] the Outputs tab — each card it asks to read again can be asked > ag-hqplayer-left-off has reload()
  - [+] the Outputs tab — each card it asks to read again can be asked > ag-upnp-renderer-card has reload()
  - [+] the Outputs tab — each card it asks to read again can be asked > ag-cast-renderer-card has reload()
  - [+] the Outputs tab — each card it asks to read again can be asked > ag-airplay-renderer-card has reload()
