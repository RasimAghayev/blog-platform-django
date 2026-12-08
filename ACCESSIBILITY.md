# Accessibility Statement

## Commitment

We are committed to ensuring that this project's documentation, interfaces, and
user-facing components are accessible to people with disabilities.

## Standards

We aim to conform to the following accessibility standards:

- **WCAG 2.1 Level AA** for web content
- **Section 508** (US Federal standard)
- **EN 301 549** (European standard)

## Documentation Accessibility

- All Markdown files use proper heading hierarchy (h1 → h2 → h3)
- Code blocks include language identifiers for syntax highlighting
- Links have descriptive text (not "click here")
- Images include alt text where applicable
- Tables have proper headers

## API Accessibility

- REST API follows standard conventions
- Error responses include machine-readable codes and human-readable messages
- Pagination uses standard Link headers
- Rate limits are communicated via headers

## Development Guidelines

When contributing to user-facing components:

1. **Semantic HTML**: Use proper HTML elements for their intended purpose
2. **Keyboard Navigation**: Ensure all interactive elements are keyboard accessible
3. **Color Contrast**: Maintain minimum 4.5:1 contrast ratio for text
4. **Focus Indicators**: Never remove focus outlines without accessible alternatives
5. **ARIA**: Use ARIA attributes only when native HTML cannot achieve the same result
6. **Screen Readers**: Test with screen readers (NVDA, VoiceOver, JAWS)

## Reporting Accessibility Issues

If you encounter an accessibility barrier, please report it via:

- **GitHub Issues**: Use the "Documentation" or "Bug Report" template
- **Email**: Contact maintainers directly

Please include:
- Description of the barrier
- Steps to reproduce
- Assistive technology used (if applicable)
- Suggested improvement

## Testing

We recommend testing with:
- Keyboard-only navigation
- Screen readers (NVDA, VoiceOver)
- Browser zoom (up to 200%)
- High contrast mode
- Automated tools (axe-core, WAVE, Lighthouse)

## Resources

- [WCAG 2.1 Guidelines](https://www.w3.org/WAI/WCAG21/quickref/)
- [WebAIM Checklist](https://webaim.org/standards/wcag/checklist)
- [A11y Project](https://www.a11yproject.com/)
- [MDN Accessibility](https://developer.mozilla.org/en-US/docs/Web/Accessibility)