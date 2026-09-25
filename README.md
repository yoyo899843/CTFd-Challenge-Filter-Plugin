# CTFd Challenge Filter Plugin

Adds a category filter bar to the CTFd challenges page, right under the
"Challenges" title and above the challenge grid. Instead of scrolling through
every category stacked vertically, players can click a category to show only
that category's challenges, or "All Categories" to see everything (the default
view). Each filter entry shows a `solved/total` badge for that category.

## How it works

This plugin does not modify `CTFd/themes/core`. It overrides the
`challenges.html` template (via `override_template`) with a version that adds
a filter bar and a `selectedCategory` filter, while reusing the theme's existing
`ChallengeBoard` Alpine.js component and `assets/js/challenges.js` untouched —
so it keeps working across theme/JS updates as long as `ChallengeBoard`'s
public shape (`getCategories`, `getChallenges`, `loadChallenges`,
`loadChallenge`, `challenges`, `loaded`) stays the same.

A second dropdown filters by status (All / Unsolved / Solved); categories with
no matching challenges are hidden. Both filters are native `<select>`
dropdowns on every screen size, so they stay tidy even with dozens of
categories.

## Install

Drop this folder in `CTFd/plugins/` (already done if you're reading this from
that location) and restart CTFd. No database migration or configuration is
required.
