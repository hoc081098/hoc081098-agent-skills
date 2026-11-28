# User Interface

## Adaptive UI

- For layout or container changes, exercise the smallest affected width, a
  resized window or foldable posture where supported, and keyboard and system
  insets. Keep the primary action reachable when content scrolls or focus
  moves. Check density-dependent sizing when the diff changes pixel assets
  or raw dimension calculations.
- For lists or layout branches that reorder children, check stable identity,
  selection, and scroll position across resize or content refresh.

## Accessibility

- For changed controls or navigation, inspect the accessible name, role,
  state, focus order, and announcements in the project's accessibility tree.
  Use a screen reader for flows where focus moves or content updates.
- For changes to touch targets, motion, typography, or color, check large
  text, target size, contrast, and reduced motion where affected. Verify
  that error and selection cues stay understandable in those settings.

## Localization and Theming

- For changed text or formatting, trace resources, plural rules, and locale
  handling. Test long translations and right-to-left layout. Check dates,
  times, and numbers with representative locale and time zone inputs when
  the diff changes their meaning or display.
- For theme-dependent styles or images, exercise light, dark, and system
  appearance as supported. Verify that theme changes still propagate to
  visible state and that text, icons, and backgrounds stay legible.
