# CTFd Challenge Filter Plugin

Adds a picoCTF-style category sidebar to the CTFd challenges page. Instead of
scrolling through every category stacked vertically, players can click a
category on the left to show only that category's challenges, or "All
Categories" to see everything (the default view). Each sidebar entry shows a
`solved/total` badge for that category.

## How it works

This plugin does not modify `CTFd/themes/core`. It overrides the
`challenges.html` template (via `override_template`) with a version that adds
a sidebar and a `selectedCategory` filter, while reusing the theme's existing
`ChallengeBoard` Alpine.js component and `assets/js/challenges.js` untouched —
so it keeps working across theme/JS updates as long as `ChallengeBoard`'s
public shape (`getCategories`, `getChallenges`, `loadChallenges`,
`loadChallenge`, `challenges`, `loaded`) stays the same.

On mobile (< 768px) the sidebar becomes a horizontally scrollable row of
pills instead of a vertical list.

## Install

Drop this folder in `CTFd/plugins/` (already done if you're reading this from
that location) and restart CTFd. No database migration or configuration is
required.
