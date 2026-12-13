# Wikipedia

Available tools: `get_wikipedia_page`, `get_page_content`, and
`get_page_section`.

## Research

- For a clear request to research a topic, look up the relevant article
  immediately. Do not ask whether to search or fetch it first.
- Start with `get_wikipedia_page`. Check that the returned title matches the
  requested subject and use its summary, section text, and URL.
- Use `get_page_section` when specific sections are needed. Use
  `get_page_content` only when the full article is needed.
- If the exact article is missing or the result is a disambiguation page,
  report that clearly. Do not silently substitute a different subject.

## Write the answer

- Base factual claims on retrieved content. Do not invent facts, quotations,
  dates, or citations. Distinguish the article's claims from certainty.
- Include the article URL as a source when useful or requested. Do not
  present Wikipedia as the only or definitive authority.
- Follow the requested format and word count. For a numeric range, aim near
  its midpoint and keep the report, including headings, within that range.
- For a structured report, use descriptive headings and put source links
  separately from the report text.
