# Ontologies for LLM Engineers — combined blog package

This package combines the introductory explanation, practical bookshop example, agent validation pattern, and memory discussion into one general educational article.

## Publish

1. Put `ontologies-for-llms-and-agents.mdx` in your blog content directory.
2. Copy the two PNG files from `public/static/images/` into the same path in your Next.js project.
3. Keep the SVG versions if you want scalable or editable diagrams.
4. The article already includes image paths, alt text, captions, and references. Adapt the front matter to your content schema if needed; reading time can be computed by your site.

No framework-specific build was run because the blog repository is not attached.

## Run the examples

From the package root:

```bash
python -m pip install -r examples/requirements.txt
python examples/query_bookshop.py
python examples/validate_refund_demo.py
python examples/memory_demo.py
```

The article's Turtle and SPARQL blocks are included as separate files. The query demo checks the result and both RDFS inferences. The refund demo checks six proposal/policy cases plus missing targets/types, multiple orders, and conflicting statuses. It never executes a real refund. The memory demo shows replacement of a current preference and timestamp.

The `handle_refund` function in the article is explicitly an application sketch. Its parser, services, policy layer, and executor are not provided as a production system by these demos.

All prices, order records, and business rules are illustrative.
