# Design system

How Shelf's pages look, and why. Read it before you add a page, a button or an
icon. Most of it is a list of what the pages already do, so the quickest way to
follow it is to copy from a page that is like yours.

Colours, translated text, screen readers and URLs have rules of their own in
[Rules that bite](development.md#rules-that-bite). This page does not repeat them.

## Five principles

1. **The covers carry the colour.** Everything around them is quiet: neutral
   surfaces, thin borders, one accent.
2. **Show what most visits need. Put the rest one click away.** Browse shows the
   search, Type, Sort and one **Filters** button. The rest is in the panel behind
   it. What is hidden must still say that it is on: the button counts the active
   filters, and the pills name them.
3. **One main action.** A page or a card has at most one filled accent button. If
   two things look equally important, neither does.
4. **The same thing looks the same everywhere.** A new variant needs a reason.
5. **An icon never costs somebody the meaning.** If you can't say what it does
   without its label, the label stays.

## Icons

Every icon comes from `app/templates/fragments/icon.html`:

```jinja
{% from "fragments/icon.html" import icon %}
{{ icon("edit") }}              {# 20 px, alone or in a header #}
{{ icon("edit", "size-4") }}    {# 16 px, beside text #}
```

- The paths are copied unchanged from [Heroicons 1.0.6](https://github.com/tailwindlabs/heroicons/tree/v1.0.6)
  (MIT), outline style. To add one, copy its `d` into the list, in alphabetical
  order. Don't draw one, and don't mix in another set.
- An icon has the colour of the text beside it. It gets no colour of its own.
- A page or an action keeps the icon it already has elsewhere. The icon of a page is
  set in `app/nav.py`.
- The icon is always `aria-hidden`. A button with only an icon needs a name:
  `sr-only` text or an `aria-label`, and the same words as its `title`.
- **An icon may stand alone** when it is one of the few that everybody knows
  (pencil, bin, magnifier, cross, plus, arrows) or when it repeats on every page.
  A touch screen shows no `title`, so everything else keeps its words.
- An arrow, a cross or a tick is an icon too. Don't type `←`, `×` or `✓` as a
  control. Inside a sentence (`Settings → Library`) the character is fine.

Exceptions: the rating stars, which are filled by halves, and the loading ring.

## Building blocks

Copy these classes. There are three sizes of button and no more: a regular one, a small
one and a large one for the pages people use standing at a shelf.

| What | Classes |
|---|---|
| Main button | `inline-flex items-center gap-1.5 px-4 py-2 bg-shelf-accent text-white rounded-lg text-sm hover:bg-shelf-accent2 transition-colors` |
| Other button | the same with `bg-shelf-hover text-shelf-text hover:bg-shelf-border` |
| Small button, in a table row, a card in a list or a toolbar | the same with `px-3 py-2 text-xs` in place of `px-4 py-2 text-sm`. It is 32 px high, so a thumb still hits it |
| Large button, beside a barcode field | the same with `px-4 py-2.5 font-medium` |
| Icon button | `inline-flex items-center justify-center size-10 rounded-lg transition-colors border border-shelf-border text-shelf-text hover:bg-shelf-hover` |
| Icon button that deletes | the same with `bg-shelf-error/20 text-shelf-error hover:bg-shelf-error/30` in place of the border |
| Field | `w-full bg-shelf-bg border border-shelf-border rounded-lg px-3 py-2 text-shelf-text focus:ring-2 focus:ring-shelf-accent outline-hidden` |
| Card | `bg-shelf-card border border-shelf-border rounded-xl p-6` |
| Empty list | a card with one sentence in `text-sm text-shelf-muted` that says what goes here, and the button that adds the first one |
| Badge | `px-1.5 py-0.5 rounded-sm text-[11px] font-medium` and a fill |
| Back link | `inline-flex items-center gap-1.5 text-shelf-muted hover:text-shelf-text text-sm mb-4` with `icon("arrow-left", "size-4")` |

- **Deleting asks first**, and it never stands where a finger lands by habit. A solid
  red fill is for something that is wrong now, such as an overdue loan.
- **Touch:** a control that a phone uses often is at least 44 px high
  (`min-h-11`), and nothing is under 24 px.

## Type

| Use | Classes |
|---|---|
| Page title, one per page | `text-2xl font-bold` |
| Card or section title | `text-lg font-semibold` |
| Label over a group or a field | `text-sm font-medium text-shelf-muted` |
| Text | `text-sm` |
| Side note | `text-xs text-shelf-muted` |

- Rank comes from size and colour. The heaviest weight is 600, and `font-bold` is
  set to that in `static/css/input.css`.
- Sentence case. No label in capitals with wide spacing: it is slower to read, and
  capitals turn `ß` into `SS` in German.
- Nothing is smaller than 11 px.

## Space and shape

- Space comes in steps of 4 px. The half steps (`gap-1.5`, `py-0.5`) are for the
  inside of a small control. No odd value such as `mt-[13px]`.
- Space inside a group is smaller than space between groups: `gap-2` between
  buttons, `space-y-4` between fields, `mb-6` between sections.
- Corners: `rounded-xl` for a card, `rounded-lg` for a control, `rounded-sm` for a
  badge. `rounded-full` is for something you switch on or remove, such as a status
  or a tag.

## Motion

Only what explains something: a colour under the pointer, a panel that opens, a
ring while Shelf is waiting. Name what changes (`transition-colors`), never
`transition-all`. Nothing pulses to get attention.

**A control must not move while somebody is using it.** The next tap would hit
something else. If a thing has to disappear, keep its place (`invisible`).

## Words

- A button says what it does: **Add to packing list**, not **OK**.
- No exclamation marks, no emoji.
- An error says what went wrong and what is still safe: "Nothing was saved."

## A new page, checked

- [ ] The thing people come for is visible at 1280 × 800 and at 390 × 844 without scrolling.
- [ ] One filled button at most.
- [ ] Every icon-only button has a name.
- [ ] An empty library shows a sentence that helps, not a blank page.
- [ ] It looks right in the light and in the dark theme, and in German, whose words are longer.

`tests/test_design_system.py` checks what a machine can see: hand-drawn icons,
icon names that don't exist, text under 11 px, labels in spaced capitals,
`transition-all` and accent buttons in a fourth size. The rest is for the person who looks at the page.

---

Several of these rules are adapted from
[unslop](https://github.com/heydamir/unslop) by Damir Sokolovsky
([@heydamir](https://x.com/heydamir)), licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and changed to fit Shelf.
